import pandas as pd

def basic():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Customer_ID": ["C01", "C02", "C01", "C03"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop"],
        "Revenue": [100000, 40000, 20000, 50000]
    })

    customers = pd.DataFrame({
        "Customer_ID": ["C01", "C02", "C03"],
        "Customer_Name": ["Asha", "Rahul", "Priya"],
        "City": ["Bengaluru", "Mumbai", "Delhi"]
    })

    print(orders)
    print(customers)

    combined = pd.merge(orders,customers,on="Customer_ID",how="inner")
    print(combined)

    customers_renamed = customers.rename(columns={"Customer_ID":"ID"})
    combined = pd.merge(orders,customers_renamed,left_on="Customer_ID",right_on="ID",how="inner")
    print(combined)

    print("="*60)
    combined = pd.merge(left=orders,right=customers,on="Customer_ID",how="inner")
    print(combined.loc[:,["Order_ID","Customer_Name","City","Revenue"]])
    print(combined.groupby("City")["Revenue"].sum())


def different_merges():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Customer_ID": ["C01", "C02", "C04", "C03"],
        "Revenue": [100000, 40000, 30000, 50000]
    })
    customers = pd.DataFrame({
        "Customer_ID": ["C01", "C02", "C03", "C05"],
        "Customer_Name": ["Asha", "Rahul", "Priya", "Vikram"]
    })
    # inner merge - keys that exist in both tables
    inner_merge = pd.merge(orders,customers,on="Customer_ID",how="inner")
    print(inner_merge)

    # left merge - all entries from left, matching entries from right, replace missing data from right with Nan
    left_merge = pd.merge(orders,customers,on="Customer_ID",how="left")
    print(left_merge)

    # right merge - all entried from right, matching entries from left, replace missing data from left with Nan
    right_merge = pd.merge(orders,customers,on="Customer_ID",how="right")
    print(right_merge)

    # outer merge - keep all keys from both data
    outer_merge = pd.merge(orders,customers,on="Customer_ID",how="outer")
    print(outer_merge)

    print(left_merge.shape)

def relational_data():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Customer_ID": ["C01", "C02", "C01", "C03"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop"],
        "Revenue": [100000, 40000, 20000, 50000]
    })
    customers = pd.DataFrame({
        "Customer_ID": ["C01", "C02", "C03"],
        "Customer_Name": ["Asha", "Rahul", "Priya"],
        "City": ["Bengaluru", "Mumbai", "Delhi"]
    })
    base_merge = pd.merge(orders,customers,on="Customer_ID",how="inner",validate="many_to_one",)
    print(base_merge)

def combine_df_using_index():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Customer_ID": ["C01", "C02", "C01", "C03"],
        "Revenue": [100000, 40000, 20000, 50000]
    })
    customers = pd.DataFrame({
        "Customer_Name": ["Asha", "Rahul", "Priya"],
        "City": ["Bengaluru", "Mumbai", "Delhi"]
    }, index=["C01", "C02", "C03"])
    print(customers)

    combined = orders.join(customers,on="Customer_ID",how="left")
    print(combined)

    print("="*60)
    joined = orders.join(customers,on="Customer_ID",how="left")
    print(joined)
    print(joined["Revenue"].sum())
    print(joined.groupby("City")["Revenue"].sum())

def combine_df_by_stacking_or_aligning():
    jan_sales = pd.DataFrame({
        "Order_ID": [101, 102],
        "Product": ["Laptop", "Phone"],
        "Revenue": [100000, 40000]
    })
    feb_sales = pd.DataFrame({
        "Order_ID": [103, 104],
        "Product": ["Phone", "Laptop"],
        "Revenue": [20000, 50000]
    })

    all_sales = pd.concat([jan_sales,feb_sales],axis=0,ignore_index=True)
    print(all_sales)

    order_details = pd.DataFrame({
        "Order_ID": [101, 102, 103]
    })
    order_status = pd.DataFrame({
        "Status": ["Delivered", "Pending", "Shipped"]
    })
    combined = pd.concat([order_details,order_status],axis=1)
    print(combined)

    print("="*60)
    jan_sales = pd.DataFrame({
        "Order_ID": [101, 102],
        "Product": ["Laptop", "Phone"],
        "Revenue": [100000, 40000]
    })
    feb_sales = pd.DataFrame({
        "Order_ID": [103, 104],
        "Product": ["Phone", "Laptop"],
        "Revenue": [20000, 50000]
    })
    all_sales = pd.concat([jan_sales,feb_sales],axis=0,ignore_index=True)
    print(all_sales)

    products = pd.DataFrame({
        "Product": ["Laptop", "Phone", "Tablet"]
    })
    prices = pd.DataFrame({
        "Unit_Price": [50000, 20000, 30000]
    })
    product_prices = pd.concat([products,prices],axis=1)
    print(product_prices)

def test1():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105],
        "Customer_ID": ["C01", "C02", "C01", "C03", "C04"],
        "Product": ["Laptop", "Phone", "Phone", "Laptop", "Tablet"],
        "Revenue": [100000, 40000, 20000, 50000, 30000]
    })
    customers = pd.DataFrame({
        "Customer_ID": ["C01", "C02", "C03", "C05"],
        "Customer_Name": ["Asha", "Rahul", "Priya", "Vikram"],
        "City": ["Bengaluru", "Mumbai", "Delhi", "Chennai"]
    })
    online_orders = pd.DataFrame({
        "Order_ID": [106, 107],
        "Customer_ID": ["C02", "C05"],
        "Product": ["Tablet", "Phone"],
        "Revenue": [25000, 15000]
    })
    left_merge_orders = pd.merge(left=orders,right=customers,on="Customer_ID",how="left")
    print(left_merge_orders)

    outer_merge_orders = pd.merge(left=orders,right=customers,on="Customer_ID",how="outer")
    print(outer_merge_orders)
    print(pd.merge(left=orders,right=customers,on="Customer_ID",how="right_anti"))
    print(pd.merge(left=orders,right=customers,on="Customer_ID",how="left_anti"))
    outer_merge_orders_validate = pd.merge(left=orders,right=customers,on="Customer_ID",how="outer",validate="m:1")
    print(outer_merge_orders_validate)
    print("Each customer can place different number of orders, so orders can be many, but customer will be one. So we use many_to_one relation")

    all_orders = pd.concat([orders,online_orders],axis=0,ignore_index=True)
    print(all_orders)
    print(all_orders.groupby("Product")["Revenue"].sum())
    print(all_orders["Revenue"].sum())
    print("Many to many can create duplicate data if the relation of the 2 data using the common column has multiple entries of same value. Using aggregation function on the merged dataframe results in counting the duplicate values as well, which will skew the results. So we need to verify for duplicates when merging data.")
    
test1()