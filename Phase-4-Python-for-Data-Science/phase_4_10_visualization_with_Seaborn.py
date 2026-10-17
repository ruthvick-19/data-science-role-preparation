import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt


def basics():
    sales = pd.DataFrame({
        "Month": ["January", "February", "March", "April", "May"],
        "Bengaluru": [100000, 120000, 110000, 140000, 160000],
        "Mumbai": [80000, 90000, 95000, 100000, 115000]
    })
    sales_long = sales.melt(id_vars="Month",var_name="City",value_name="Revenue")
    print(sales_long.shape)
    sns.lineplot(data=sales_long,x="Month",y="Revenue",hue="City")
    plt.title("Monthly Revenue by City")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.show()

def distribution_plots():
    delivery_times = [
        15, 18, 20, 22, 25,
        28, 30, 32, 35, 35,
        38, 40, 42, 45, 50,
        52, 55, 60, 65, 70
    ]
    sns.histplot(data=delivery_times,bins=5,kde=False)
    plt.title("Distribution of Delivery Times")
    plt.xlabel("Delivery Time (minutes)")
    plt.ylabel("Number of Orders")
    plt.show()

    delivery = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Delivery_Time": [20, 25, 30, 35, 40, 25, 30, 35, 45, 55]
    })
    sns.histplot(data=delivery,x="Delivery_Time",hue="City",bins=5,kde=True)
    plt.title("Delivery Time Distributions by city")
    plt.xlabel("Delivery Time (minutes)")
    plt.ylabel("Count")
    plt.show()

def categorical_plots():
    delivery = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Delivery_Time": [20, 25, 30, 35, 40, 25, 30, 35, 45, 100]
    })
    sns.boxplot(data=delivery,x="City",y="Delivery_Time")
    plt.title("Delivery time by city")
    plt.xlabel("City")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

    sns.violinplot(data=delivery,x="City",y="Delivery_Time")
    plt.title("Delivery Time Distribution by City")
    plt.xlabel("City")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

def relationship_plots():
    delivery = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Distance": [2, 4, 5, 7, 9, 3, 5, 8, 10, 12],
        "Delivery_Time": [12, 18, 20, 27, 35, 15, 22, 30, 38, 45]
    })
    sns.scatterplot(data=delivery,x="Distance",y="Delivery_Time",hue="City")
    plt.title("Delivery Distance vs Delivery Time")
    plt.xlabel("Delivery Distance (km)")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

    sns.regplot(data=delivery,x="Distance",y="Delivery_Time")
    plt.title("Delivery Distance vs Delivery Time")
    plt.xlabel("Delivery Distance (km)")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

def statistical_estimation(): 
    sales = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Month": [
            "January", "February", "March", "April", "May",
            "January", "February", "March", "April", "May"
        ],
        "Revenue": [
            100000, 120000, 110000, 140000, 160000,
            80000, 90000, 95000, 100000, 115000
        ]
    })
    sns.barplot(data=sales,x="City",y="Revenue",hue="City",estimator="sum")
    plt.title("Average Monthly Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Average Revenue")
    plt.show()


def customization_styling():
    sales = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Month": [
            "January", "February", "March", "April", "May",
            "January", "February", "March", "April", "May"
        ],
        "Revenue": [
            100000, 120000, 110000, 140000, 160000,
            80000, 90000, 95000, 100000, 115000
        ]
    })
    sns.set_theme(style="whitegrid",palette="pastel")
    sns.barplot(data=sales,x="City",y="Revenue",hue="City")
    plt.title("Average Monthly Revenue by City")
    plt.xlabel("City")
    plt.ylabel("Average Revenue")
    plt.show()

def practical_visualization():
    delivery = pd.DataFrame({
        "City": [
            "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru", "Bengaluru",
            "Mumbai", "Mumbai", "Mumbai", "Mumbai", "Mumbai"
        ],
        "Distance": [2, 4, 5, 7, 9, 3, 5, 8, 10, 12],
        "Delivery_Time": [12, 18, 20, 27, 35, 15, 22, 30, 38, 45]
    })
    sns.set_theme(style="whitegrid")

    sns.boxplot(data=delivery,x="City",y="Delivery_Time")
    plt.title("Delivery Time by City")
    plt.xlabel("City")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

    sns.scatterplot(data=delivery,x="Distance",y="Delivery_Time",hue="City")
    plt.title("Delivery Distance vs Delivery Time")
    plt.xlabel("Distance (km)")
    plt.ylabel("Delivery Time (minutes)")
    plt.show()

def test1():
    print("Which Seaborn function is designed to show a numerical distribution using bins?")
    print("sns.histplot()")
    print("In sns.scatterplot(data=df, x='Distance', y='Time', hue='City'), what does hue='City' do?")
    print("Uses different colors to distinguish cities")
    print("What does the box in a standard box plot represent?")
    print("The interquartile range (Q1 to Q3)")
    print("What does sns.barplot() calculate by default?")
    print("Mean")
    print("Which plot is most suitable for exploring the relationship between delivery distance and delivery time?")
    print("Scatter plot")
    
test1()