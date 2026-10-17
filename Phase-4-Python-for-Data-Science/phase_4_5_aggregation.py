import pandas as pd
import numpy as np

def basic():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Units"] * sales["Unit_Price"]
    print(sales)
    print(sales.loc[sales["City"]=="Mumbai","Units"].sum())
    print(sales.groupby("City")["Units"].sum())
    print("Total units:",sales["Units"].sum())
    print("Average units:",sales["Units"].mean())
    print("Median units:",sales["Units"].median())
    print("Minimum units:",sales["Units"].min())
    print("Maximum units:",sales["Units"].max())
    print("Recorded unit values:",sales["Units"].count())
    print("Distinct products:",sales["Product"].nunique())

    print("="*60)
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Unit_Price"]*sales["Units"]
    print("Total revenue:",sales["Revenue"].sum())
    print("Average unit price:",sales["Unit_Price"].mean())
    print("Maximum value in Units:",sales["Units"].max())
    print("Unique cities count:",sales["City"].nunique())
    print("Non missing value count:", sales["Unit_Price"].count())

def aggregation_in_pandas():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Unit_Price"] * sales["Units"]

    quantities = pd.Series([2, 5, np.nan, 3, np.nan])
    print("Count:",quantities.count())
    print("Size:",quantities.size)

    cities = pd.Series([
        "Bengaluru", "Mumbai", "Delhi",
        "Mumbai", np.nan, np.nan, np.nan
    ])
    print("Unique count:",cities.nunique())
    print("Unique count including missing:", cities.nunique(dropna=False))
    print(sales[["Units","Revenue"]].sum())
    print(sales["Revenue"].agg(["sum","mean","median","min","max"]))
    print(sales.agg({
        "Units":["sum","mean","max"],
        "Revenue":["sum","mean","min"]
    }))
    print("="*60)
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Unit_Price"] * sales["Units"]
    print(sales["Revenue"].agg(["sum","mean","median","min","max"]))
    hahaha = pd.Series([10, 20, np.nan, 40, np.nan])
    print(hahaha.count())
    print(hahaha.size)
    print(hahaha.nunique())
    print(hahaha.nunique(dropna=False))
    print(sales.agg({
        "Units":["sum","mean"],
        "Revenue":["sum","max"]
    }))

def grouping():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })

    sales["Revenue"] = sales["Unit_Price"] * sales["Units"]
    print(sales.groupby("City")["Revenue"].sum())
    print(sales.groupby(["City","Product"])["Units"].sum()) # Returns multi index series
    print(sales.groupby(["City","Product"],as_index=False)["Revenue"].sum()) # Returns dataFrame

    print("="*60)
    print(sales.groupby("Product")["Revenue"].sum())
    print(sales.groupby("City")["Units"].mean())
    print(sales.groupby(["City","Product"])["Units"].sum())
    print(sales.groupby("City",as_index=False)["Revenue"].sum())

def multiple_and_named_aggregations():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Unit_Price"] * sales["Units"]
    city_summary = sales.groupby("City").agg({
        "Revenue":["sum","mean"],
        "Units":["sum"]
    })
    print(city_summary)
    city_summary = sales.groupby("City").agg(
        total_revenue = ("Revenue","sum"),
        average_revenue = ("Revenue","mean"),
        total_units = ("Units","sum")
    )
    print(city_summary)
    city_product_summary = sales.groupby(
        ["City", "Product"]
    ).agg(
        total_revenue=("Revenue", "sum"),
        total_units=("Units", "sum")
    )
    print(city_product_summary)
    print("="*60)
    city_summary = sales.groupby("City").agg(
        total_revenue = ("Revenue","sum"),
        average_revenue = ("Revenue","mean"),
        total_units = ("Units","sum")
    )
    print(city_summary)
    product_summary = sales.groupby("Product").agg(
        total_units = ("Units","sum"),
        total_revenue = ("Revenue","sum"),
        minimum_price = ("Unit_Price","min"),
        maximum_price = ("Unit_Price","max")
    )
    print(product_summary)
    city_product_summary = sales.groupby(["City","Product"],as_index=False).agg(
        total_revenue = ("Revenue","sum"),
        average_units = ("Units","mean")
    )
    print(city_product_summary)

def pivot_operations():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Phone"],
        "Units": [2, 5, 1, 3, 4],
        "Unit_Price": [50000, 20000, 20000, 50000, 20000]
    })
    sales["Revenue"] = sales["Unit_Price"] * sales["Units"]
    revenue_pivot = sales.pivot_table(values="Revenue",index="City",columns="Product",aggfunc="sum",margins=True)
    print(revenue_pivot)
    print("="*60)
    revenue_pivot = sales.pivot_table(values="Revenue",index="City",columns="Product",aggfunc="sum")
    print(revenue_pivot)
    units_pivot_total = sales.pivot_table(values="Units",index="City",columns="Product",aggfunc="sum",fill_value=0)
    print(units_pivot_total)
    revenue_pivot_total = sales.pivot_table(values="Revenue",index="City",columns="Product",aggfunc="sum",margins=True)
    print(revenue_pivot_total)
    print(revenue_pivot_total.loc["All","All"] == sales["Revenue"].sum() )


def test1():
    sales = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
        "City": [
            "Bengaluru", "Mumbai", "Delhi", "Mumbai", "Bengaluru",
            "Delhi", "Mumbai", "Bengaluru", "Delhi", "Mumbai"
        ],
        "Product": [
            "Laptop", "Phone", "Phone", "Laptop", "Phone",
            "Laptop", "Phone", "Laptop", "Phone", "Laptop"
        ],
        "Units": [2, 5, 3, 1, 4, 2, 6, 3, 2, 1],
        "Unit_Price": [
            50000, 20000, 20000, 50000, 20000,
            50000, 20000, 50000, 20000, 50000
        ],
        "Rating": [5, 4, 3, 5, np.nan, 4, 5, 3, np.nan, 4]
    })
    sales["Revenue"] = sales["Units"] * sales["Unit_Price"]
    print("="*30 + "Task A" + "="*30)
    print(sales.agg({
        "Revenue":["sum","mean","median","max"],
        "Units":["sum"],
        "City":["nunique"],
        "Product":["nunique"]
    }))
    
    print("="*30 + "Task B" + "="*30)
    print(sales["Rating"].count())
    print(sales["Rating"].size)
    print(sales["Rating"].nunique())
    print(sales["Rating"].nunique(dropna=False))

    print("="*30 + "Task C" + "="*30)
    print(sales.groupby("City").agg(
        total_revenue = ("Revenue","sum"),
        average_order_revenue = ("Revenue","mean"),
        total_units = ("Units","sum"),
        number_of_orders = ("Order_ID","count")
    ))

    print("="*30 + "Task D" + "="*30)
    city_product_df = sales.groupby(["City","Product"],as_index=False).agg(
        total_revenue = ("Revenue","sum"),
        total_units_sold = ("Units","sum")
    )
    print(city_product_df)

    print("="*30 + "Task E" + "="*30)
    revenue_pivot = sales.pivot_table(values="Revenue",index="City",columns="Product",aggfunc="sum",margins=True)
    print(revenue_pivot)

    print("="*30 + "Task F" + "="*30)
    print(sales.groupby("City")["Revenue"].agg("sum").sum() == sales["Revenue"].sum())
    print(sales.groupby("Product")["Revenue"].agg("sum").sum() == sales["Revenue"].sum())
    print(revenue_pivot.loc["All","All"] == sales["Revenue"].sum())

    print("="*30 + "Task G" + "="*30)
    city_grouped_stats = sales.groupby("City").agg(
            total_revenue = ("Revenue","sum")
        )
    print(city_grouped_stats[(city_grouped_stats["total_revenue"] == city_grouped_stats["total_revenue"].max())])
    
    product_grouped_stats = sales.groupby("Product").agg(
            total_revenue = ("Revenue","sum"),
            total_units = ("Units","sum")
        )
    print(product_grouped_stats[(product_grouped_stats["total_revenue"] == product_grouped_stats["total_revenue"].max())])
    print(product_grouped_stats[(product_grouped_stats["total_units"] == product_grouped_stats["total_units"].max())])
    

    
test1()