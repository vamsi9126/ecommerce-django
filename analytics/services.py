"""
Analytics service — Pandas pipeline running on top of Django ORM.
"""
import pandas as pd
from orders.models import Order, OrderItem, Customer
from products.models import Product


def _active_orders_df():
    qs = Order.objects.exclude(status__in=["cancelled","refunded"]).select_related("customer").values(
        "id","status","total","ordered_at","customer__region"
    )
    if not qs.exists():
        return pd.DataFrame(columns=["id","status","total","ordered_at","region"])
    df = pd.DataFrame(list(qs))
    df.rename(columns={"customer__region":"region"}, inplace=True)
    df["ordered_at"] = pd.to_datetime(df["ordered_at"], utc=True)
    df["total"]      = pd.to_numeric(df["total"], errors="coerce").fillna(0)
    return df


def _all_orders_df():
    qs = Order.objects.values("id","status","total","ordered_at")
    if not qs.exists():
        return pd.DataFrame(columns=["id","status","total","ordered_at"])
    df = pd.DataFrame(list(qs))
    df["ordered_at"] = pd.to_datetime(df["ordered_at"], utc=True)
    df["total"]      = pd.to_numeric(df["total"], errors="coerce").fillna(0)
    return df


def _items_df():
    qs = OrderItem.objects.exclude(
        order__status__in=["cancelled","refunded"]
    ).select_related("product","order").values(
        "order_id","product_id","product__name","product__sku","quantity","unit_price"
    )
    if not qs.exists():
        return pd.DataFrame(columns=["order_id","product_id","name","sku","quantity","unit_price","revenue"])
    df = pd.DataFrame(list(qs))
    df.rename(columns={"product__name":"name","product__sku":"sku"}, inplace=True)
    df["revenue"] = df["quantity"] * df["unit_price"].astype(float)
    return df


def get_kpi():
    df             = _active_orders_df()
    total_customers = Customer.objects.count()
    total_products  = Product.objects.filter(is_active=True).count()
    if df.empty:
        return dict(total_revenue=0, total_orders=0, total_customers=total_customers,
                    total_products=total_products, avg_order_value=0,
                    revenue_growth_pct=0, orders_growth_pct=0)
    total_revenue = round(float(df["total"].sum()), 2)
    total_orders  = len(df)
    avg_order     = round(total_revenue / total_orders, 2) if total_orders else 0
    now    = pd.Timestamp.now(tz="UTC")
    this_m = df[df["ordered_at"].dt.month == now.month]
    last_m = df[df["ordered_at"].dt.month == ((now.month - 1) or 12)]
    rt, rl = float(this_m["total"].sum()), float(last_m["total"].sum())
    ot, ol = len(this_m), len(last_m)
    return dict(
        total_revenue       = total_revenue,
        total_orders        = total_orders,
        total_customers     = total_customers,
        total_products      = total_products,
        avg_order_value     = avg_order,
        revenue_growth_pct  = round((rt - rl) / rl * 100, 1) if rl else 0,
        orders_growth_pct   = round((ot - ol) / ol * 100, 1) if ol else 0,
    )


def get_revenue_over_time(period="monthly"):
    df = _active_orders_df()
    if df.empty:
        return []
    if period == "daily":
        df["period"] = df["ordered_at"].dt.strftime("%Y-%m-%d")
    elif period == "weekly":
        df["period"] = df["ordered_at"].dt.to_period("W").dt.strftime("%Y-W%V")
    else:
        df["period"] = df["ordered_at"].dt.strftime("%Y-%m")
    grouped = (df.groupby("period")
               .agg(revenue=("total","sum"), orders=("id","count"))
               .reset_index()
               .sort_values("period"))
    return [{"period": r["period"], "revenue": round(float(r["revenue"]), 2), "orders": int(r["orders"])}
            for _, r in grouped.iterrows()]


def get_top_products(limit=10):
    df = _items_df()
    if df.empty:
        return []
    g = (df.groupby(["product_id","name","sku"])
           .agg(total_revenue=("revenue","sum"), units_sold=("quantity","sum"))
           .reset_index()
           .sort_values("total_revenue", ascending=False)
           .head(limit))
    return [{"product_id": int(r["product_id"]), "name": r["name"], "sku": r["sku"],
             "total_revenue": round(float(r["total_revenue"]), 2), "units_sold": int(r["units_sold"])}
            for _, r in g.iterrows()]


def get_regional_sales():
    df = _active_orders_df()
    if df.empty:
        return []
    df["region"] = df["region"].fillna("Unknown")
    g = (df.groupby("region")
           .agg(revenue=("total","sum"), orders=("id","count"))
           .reset_index()
           .sort_values("revenue", ascending=False))
    return [{"region": r["region"], "revenue": round(float(r["revenue"]), 2), "orders": int(r["orders"])}
            for _, r in g.iterrows()]


def get_status_breakdown():
    df = _all_orders_df()
    if df.empty:
        return []
    g = df.groupby("status").agg(count=("id","count"), revenue=("total","sum")).reset_index()
    return [{"status": r["status"], "count": int(r["count"]), "revenue": round(float(r["revenue"]), 2)}
            for _, r in g.iterrows()]
