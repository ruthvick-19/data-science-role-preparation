import pandas as pd

def basics():
    date_string = "2026-10-01"
    date_value = pd.to_datetime(date_string)
    print(type(date_string))
    print(type(date_value))

    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103],
        "Order_Date": ["2026-10-01", "2026-10-03", "2026-10-05"],
        "Delivery_Date": ["2026-10-04", "2026-10-08", "2026-10-06"]
    })
    print(orders.dtypes)
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])
    print(orders.dtypes)
    print(type(orders.loc[0,"Order_Date"]))

def parsing_dates():
    dates = pd.Series([
        "05/06/2026",
        "16/10/2026",
        "25/12/2026"
    ])
    parsed_dates = pd.to_datetime(dates,format="%d/%m/%Y")
    print(parsed_dates)

    dates = pd.Series([
        "2026-10-01",
        "not available",
        "2026-10-03"
    ])
    parsed_dates = pd.to_datetime(dates,errors="coerce")
    print(parsed_dates)
    invalid_Dates = parsed_dates.isna()
    print(invalid_Dates)

    print("="*60)
    dates = pd.Series([
        "05/06/2026",
        "16/10/2026",
        "25/12/2026"
    ])
    parsed_dates = pd.to_datetime(dates,format="%d/%m/%Y")
    print(parsed_dates)

    dates = pd.Series([
        "2026-10-01",
        "not available",
        "2026-02-30",
        "2026-10-03"
    ])
    parsed_dates = pd.to_datetime(dates,errors="coerce")
    print(parsed_dates)
    print(parsed_dates[parsed_dates.isna()])

def date_extraction():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105],
        "Order_Date": [
            "2026-10-01 09:15:00",
            "2026-10-03 14:30:00",
            "2026-10-05 18:45:00",
            "2026-11-12 11:20:00",
            "2027-01-08 08:10:00"
        ],
        "Revenue": [100000, 40000, 20000, 50000, 30000]
    })
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Year"] = orders["Order_Date"].dt.year
    orders["Month"] = orders["Order_Date"].dt.month
    orders["Day"] = orders["Order_Date"].dt.day
    print(orders[["Order_ID","Order_Date","Year","Month","Day"]])
    orders["Weekday_Number"] = orders["Order_Date"].dt.dayofweek
    orders["Weekday_Name"] = orders["Order_Date"].dt.day_name()
    print(orders[["Order_Date","Weekday_Number","Weekday_Name"]])

    print("="*60)
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105],
        "Order_Date": [
            "2026-10-01 09:15:00",
            "2026-10-03 14:30:00",
            "2026-10-05 18:45:00",
            "2026-11-12 11:20:00",
            "2027-01-08 08:10:00"
        ],
        "Revenue": [100000, 40000, 20000, 50000, 30000]
    })
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Month_Name"] = orders["Order_Date"].dt.month_name()
    orders["Weekday_Name"] = orders["Order_Date"].dt.day_name()
    orders["Hour"] = orders["Order_Date"].dt.hour
    print(orders[["Order_ID","Order_Date","Month_Name","Weekday_Name","Hour"]])
    print("If dayofweek is 5 or 6, we can consider it as an order placed in the weekend")

def differences():   
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Order_Date": [
            "2026-10-01",
            "2026-10-03",
            "2026-10-05",
            "2026-10-10"
        ],
        "Delivery_Date": [
            "2026-10-04",
            "2026-10-08",
            "2026-10-06",
            "2026-10-15"
        ]
    })
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])

    orders["Delivery_Duration"] = orders["Delivery_Date"] - orders["Order_Date"]
    orders["Delivery_Days"] = orders["Delivery_Duration"].dt.days
    print(orders[["Order_ID","Delivery_Days"]])
    print(orders["Delivery_Duration"].dtype)

    start = pd.Timestamp("2026-10-01 09:00:00")
    end = pd.Timestamp("2026-10-01 14:30:00")
    duration = end - start
    print(duration)
    print(duration.total_seconds()/3600)

    print("="*60)
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104],
        "Order_Date": [
            "2026-10-01",
            "2026-10-03",
            "2026-10-05",
            "2026-10-10"
        ],
        "Delivery_Date": [
            "2026-10-04",
            "2026-10-08",
            "2026-10-06",
            "2026-10-15"
        ]
    })
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])
    orders["Delivery_Duration"] = orders["Delivery_Date"] - orders["Order_Date"]
    orders["Delivery_Days"] = orders["Delivery_Duration"].dt.days
    print(orders)
    print(orders["Delivery_Days"].mean())
    print(orders[orders["Delivery_Days"] == orders["Delivery_Days"].min()])


def time_features():
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105, 106],
        "Order_Date": [
            "2026-10-01 09:15:00",
            "2026-10-03 14:30:00",
            "2026-10-05 18:45:00",
            "2026-11-12 11:20:00",
            "2027-01-08 08:10:00",
            "2027-01-11 16:00:00"
        ],
        "Delivery_Date": [
            "2026-10-04",
            "2026-10-08",
            "2026-10-06",
            "2026-11-15",
            "2027-01-10",
            "2027-01-15"
        ],
        "Revenue": [100000, 40000, 20000, 50000, 30000, 60000]
    })
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])
    orders["Order_Year"] = orders["Order_Date"].dt.year
    orders["Order_Month"] = orders["Order_Date"].dt.month
    orders["Order_Month_Name"] = orders["Order_Date"].dt.month_name()
    orders["Order_Weekday"] = orders["Order_Date"].dt.day_name()
    orders["Hour"] = orders["Order_Date"].dt.hour
    orders["Is_Weekend"] = (orders["Order_Date"].dt.weekday >= 5)
    orders["Delivery_Days"] = (orders["Delivery_Date"] - orders["Order_Date"].dt.normalize()).dt.days
    print(orders)
    print("="*60)
    orders = pd.DataFrame({
        "Order_ID": [101, 102, 103, 104, 105, 106],
        "Order_Date": [
            "2026-10-01 09:15:00",
            "2026-10-03 14:30:00",
            "2026-10-05 18:45:00",
            "2026-11-12 11:20:00",
            "2027-01-08 08:10:00",
            "2027-01-11 16:00:00"
        ],
        "Delivery_Date": [
            "2026-10-04",
            "2026-10-08",
            "2026-10-06",
            "2026-11-15",
            "2027-01-10",
            "2027-01-15"
        ],
        "Revenue": [100000, 40000, 20000, 50000, 30000, 60000]
    })    
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])
    orders["Order_Year"] = orders["Order_Date"].dt.year
    orders["Orders_Month"] = orders["Order_Date"].dt.month_name()
    orders["Order_Weekday"] = orders["Order_Date"].dt.day_name()
    orders["Is_Weekend"] = (orders["Order_Date"].dt.dayofweek >= 5)
    orders["Delivery_Days"] = (orders["Delivery_Date"] - orders["Order_Date"].dt.normalize()).dt.days
    print(orders[["Order_ID","Order_Year","Orders_Month","Order_Weekday","Is_Weekend","Delivery_Days"]])

def test1(): 
    orders = pd.DataFrame({
        "Order_ID": [201, 202, 203, 204, 205, 206, 207],
        "Order_Date": [
            "2026-09-28 10:30:00",
            "2026-10-03 14:15:00",
            "2026-10-05 18:45:00",
            "2026-10-10 09:00:00",
            "2026-11-12 11:20:00",
            "2026-11-14 16:30:00",
            "2026-12-01 08:10:00"
        ],
        "Delivery_Date": [
            "2026-09-30",
            "2026-10-08",
            "2026-10-06",
            "2026-10-15",
            "2026-11-15",
            "2026-11-18",
            "2026-12-05"
        ],
        "Revenue": [45000, 80000, 25000, 60000, 95000, 35000, 70000]
    })    
    orders["Order_Date"] = pd.to_datetime(orders["Order_Date"])
    orders["Delivery_Date"] = pd.to_datetime(orders["Delivery_Date"])
    print(orders.dtypes)

    orders["Order_Month"] = orders["Order_Date"].dt.month_name()
    orders["Order_Weekday"] = orders["Order_Date"].dt.day_name()
    orders["Order_Hour"] = orders["Order_Date"].dt.hour
    orders["Is_Weekend"] = (orders["Order_Date"].dt.dayofweek >=5)
    orders["Delivery_Days"] = (orders["Delivery_Date"] - orders["Order_Date"].dt.normalize()).dt.days
    orders["Orders_year_month"] = orders["Order_Date"].dt.to_period("M")
    print(orders)
    print("Average delivery duration:",orders["Delivery_Days"].mean())
    print("Slowest delivery:", orders[(orders["Delivery_Days"] == orders["Delivery_Days"].max())])
    print(orders.groupby("Order_Month")["Revenue"].sum())

test1()