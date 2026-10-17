import pandas as pd

def reshaping():
    sales_wide = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi"],
        "Laptop": [100000, 50000, 70000],
        "Phone": [80000, 60000, 40000]
    })
    print(sales_wide)

    sales_long = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai",
            "Delhi", "Delhi"
        ],
        "Product": [
            "Laptop", "Phone",
            "Laptop", "Phone",
            "Laptop", "Phone"
        ],
        "Revenue": [100000, 80000, 50000, 60000, 70000, 40000]
    })
    print(sales_long)
    sales_wide = sales_long.pivot(index="City",columns="Product",values="Revenue")
    print(sales_wide)
    print("="*30)
    sales_a = sales_long.pivot(index="City",columns="Product",values="Revenue")
    print(sales_a)
    print(sales_a.shape)
    print("It will throw error if multiple entries exist with same column and row.")

def reshaping_with_aggregation():
    sales_long = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai",
            "Delhi", "Delhi"
        ],
        "Product": [
            "Laptop", "Phone", "Laptop",
            "Laptop", "Phone",
            "Laptop", "Phone"
        ],
        "Revenue": [
            100000, 80000, 20000,
            50000, 60000,
            70000, 40000
        ]
    })
    print(sales_long)
    sales_pivot_total = sales_long.pivot_table(index="City",columns="Product",values="Revenue",aggfunc="sum")
    print(sales_pivot_total)
    sales_pivot_avg = sales_long.pivot_table(index="City",columns="Product",values="Revenue",aggfunc="mean")
    print(sales_pivot_avg)
    print("The first table calculates the sum of all entries with city as Bengaluru and product as laptop. The second table takes the average of the entries that have common chosen features")
    print("Instead of getting nan, it will be filled with 0")

def change_column_to_row():
    # changes wide format to long format using melt
    sales_wide = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi"],
        "Laptop": [100000, 50000, 70000],
        "Phone": [80000, 60000, 40000]
    })
    print(sales_wide)
    sales_long = sales_wide.melt(id_vars="City",var_name="Product",value_name="Revenue")
    print(sales_long)
    print(sales_long.shape)
    print("Because there are 3 cities and 2 products, and both of these have 6 possible combinations available in the sales_wide table.")

def stack_and_unstack():
    # stack moves column labels into an index level, making result longer
    # unstack moves an indec into columns making result wider
    sales_wide = pd.DataFrame({
        "Laptop": [100000, 50000, 70000],
        "Phone": [80000, 60000, 40000]
    }, index=["Bengaluru", "Mumbai", "Delhi"])
    sales_wide.index.name = "City"
    # sales_wide.columns.name = "Product"
    print(sales_wide)
    sales_stacked = sales_wide.stack()
    print(sales_stacked)
    print(sales_stacked.shape)
    sales_unstacked = sales_stacked.unstack()
    print(sales_unstacked)
    print("Stacked converts every column name into a index and groups them with the index to result a single column or series which contains all the values available in the table.")
    print("unstack moves all the inner indexes into column level and keeps the first index into the row index and creates a data-frame.")

def practical_restructuring():
    sales_wide = pd.DataFrame({
        "City": ["Bengaluru", "Mumbai", "Delhi"],
        "January": [100000, 50000, 70000],
        "February": [120000, 65000, 75000],
        "March": [110000, 60000, 80000]
    })
    print(sales_wide)
    sales_a = sales_wide.melt(id_vars="City",var_name="Month",value_name="Revenue")
    print(sales_a)
    print(sales_a.shape)
    print("Since there are 3 cities and each city has entries for 3 months, it gives us 9 combinations")

def test1():
    sales = pd.DataFrame({
        "City": ["Bengaluru", "Bengaluru", "Mumbai", "Mumbai", "Delhi", "Delhi"],
        "Product": ["Laptop", "Phone", "Laptop", "Phone", "Laptop", "Phone"],
        "Revenue": [100000, 80000, 50000, 60000, 70000, 40000]
    })
    
    print(sales.pivot(index = "City",columns="Product",values="Revenue"))
test1()