import matplotlib.pyplot as plt
import pandas as pd


def line_plots():
    months = ["January", "February", "March", "April", "May"]
    revenue = [100000, 120000, 110000, 140000, 160000]
    plt.plot(months,revenue,color="purple",marker="o",linestyle="--")
    plt.title("Monthly revenue trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue (₹)")
    plt.show()
    print("Highest revenue:",max(revenue))
    print("Lowest revenue",min(revenue))

def multi_line_plot():  
    months = ["January", "February", "March", "April", "May"]
    bengaluru = [100000, 120000, 110000, 140000, 160000]
    mumbai = [80000, 90000, 95000, 100000, 115000]
    plt.plot(months,bengaluru,label="Bengaluru",marker="o",color="red")
    plt.plot(months,mumbai,label="Mumbai",marker="s",color="green")
    plt.title("Monthly Revenue by City")
    plt.xlabel("Month")
    plt.ylabel("Revenue (₹)")
    plt.legend()
    plt.show()

def bar_charts():
    cities = ["Bengaluru", "Mumbai", "Delhi"]
    revenue = [160000, 115000, 90000]
    plt.bar(cities,revenue,color="orange")
    plt.title("City Revenue Comparision")
    plt.xlabel("City")
    plt.ylabel("Revenue (₹)")
    plt.show()
    print(max(revenue) - min(revenue))
    plt.barh(cities,revenue)
    plt.title("Revenue by City")
    plt.xlabel("Revenue (₹)")
    plt.ylabel("City")
    plt.show()

def histograms():
    delivery_times = [
        15, 18, 20, 22, 25,
        28, 30, 32, 35, 35,
        38, 40, 42, 45, 50,
        52, 55, 60, 65, 70
    ]
    plt.hist(delivery_times,bins=5,edgecolor="black")
    plt.title("Distribution of Delivery bins")
    plt.xlabel("Delivery Time(minutes)")
    plt.ylabel("Number of Orders")
    plt.show()

def scatterplots():
    delivery_distance = [2, 4, 5, 7, 8, 10, 12, 15]
    delivery_time = [12, 18, 20, 27, 30, 35, 42, 50]
    plt.scatter(delivery_distance,delivery_time,color="red",s=100)
    plt.title("Delivery Distance vs Delivery Time")
    plt.xlabel("Delivery Distance (km)")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

def plot_decorations():
    months = ["January", "February", "March", "April", "May"]
    revenue = [100000, 120000, 110000, 140000, 160000]
    plt.figure(figsize=(10,5)) # sets figure size to 10 inches by 5 inches
    plt.plot(months,revenue,marker="o")
    plt.ylim(0,180000) # sets the visible y-axis range from 0 to 180,000.
    plt.xticks(rotation=45) # rotates the values along x axis
    plt.title("Monthly revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.show()

    months = ["January", "February", "March", "April", "May"]
    bengaluru = [100000, 120000, 110000, 140000, 160000]
    mumbai = [80000, 90000, 95000, 100000, 115000]
    plt.figure(figsize=(10,5))
    plt.plot(months,bengaluru,label="Bengaluru",marker="o")
    plt.plot(months,mumbai,label="Mumbai",marker="s")
    plt.title("Monthly revenue by City")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.legend(title="Sales Location",loc="upper right")
    plt.show()

def annotations():
    months = ["January", "February", "March", "April", "May"]
    bengaluru = [100000, 120000, 110000, 140000, 160000]
    plt.figure(figsize=(10,5))
    plt.plot(months,bengaluru,marker="o",label="Bengaluru")
    plt.annotate(
        "Peak: ₹160,000",
        xy=("May",160000),
        xytext=("February",170000),
        arrowprops=dict(arrowstyle="->")
    )
    plt.title("Monthly revenue - Bengaluru")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.legend()
    plt.show()

def practical():
    sales = pd.DataFrame({
        "Month": ["January", "February", "March", "April", "May"],
        "Bengaluru": [100000, 120000, 110000, 140000, 160000],
        "Mumbai": [80000, 90000, 95000, 100000, 115000]
    })
    plt.figure(figsize=(10,5))
    plt.plot(sales["Month"],sales["Bengaluru"],label="Bengaluru",marker="o")
    plt.plot(sales["Month"],sales["Mumbai"],label="Mumbai",marker="s")
    plt.title("Monthly revenue by city")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.legend(title="City")
    plt.xticks(rotation=45)
    plt.ylim(50000,180000)
    plt.annotate(
        "Bengaluru peak",
        xy=("May",160000),
        xytext=("March",170000),
        arrowprops=dict(arrowstyle="->")
    )
    plt.annotate(
        "Mumbai: ₹115,000",
        xy=("May",115000),
        xytext=("May",60000),
        arrowprops=dict(arrowstyle="->")
    )
    plt.show()

def test1():
    sales = pd.DataFrame({
        "Month": ["January", "February", "March", "April", "May"],
        "Bengaluru": [100000, 120000, 110000, 140000, 160000],
        "Mumbai": [80000, 90000, 95000, 100000, 115000]
    })
    plt.figure(figsize=(10,5))
    plt.plot(sales["Month"],sales["Bengaluru"],label="Bengaluru",marker="o")
    plt.plot(sales["Month"],sales["Mumbai"],label="Mumbai",marker="s")
    plt.xlabel("Month")
    plt.ylabel("Revenue (₹)")
    plt.title("Monthly revenue by city")
    plt.legend(title="City")
    plt.show()

test1()