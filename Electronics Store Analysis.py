import pandas as pd 
import matplotlib.pyplot as plt 
data=pd.read_csv("Electronics Store Analysis.csv")
print(data.head())
print(data.tail())
plt.figure()
plt.plot(data["Day"],data["Revenue"],color=("Red"),marker="o")
plt.title("Total Revenue over time")
plt.xlabel("Days")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()
plt.figure()
products=["iPhone","Samsung Galaxy","MacBook","Dell Laptop","iPad","AirPods"]
total=[data[data["Product"]=="iPhone"]["Revenue"].sum(),
data[data["Product"]=="Samsung Galaxy"]["Revenue"].sum(),
data[data["Product"]=="MacBook"]["Revenue"].sum(),
data[data["Product"]=="Dell Laptop"]["Revenue"].sum(),
data[data["Product"]=="iPad"]["Revenue"].sum(),
data[data["Product"]=="AirPods"]["Revenue"].sum()]
plt.bar(products,total,color=["black","green","yellow","brown","blue","skyblue"])
plt.title("Total Product by Revenue")
plt.xlabel("products")
plt.ylabel("Revenue")
plt.show()
plt.figure()
products=["iPhone","Samsung Galaxy","MacBook","Dell Laptop","iPad","AirPods"]
total=[data[data["Product"]=="iPhone"]["Quantity_Sold"].sum(),
data[data["Product"]=="Samsung Galaxy"]["Quantity_Sold"].sum(),
data[data["Product"]=="MacBook"]["Quantity_Sold"].sum(),
data[data["Product"]=="Dell Laptop"]["Quantity_Sold"].sum(),
data[data["Product"]=="iPad"]["Quantity_Sold"].sum(),
data[data["Product"]=="AirPods"]["Quantity_Sold"].sum()]
plt.bar(products,total,color=["black","green","yellow","brown","blue","skyblue"])
plt.title("Total Quantity sold  by product")
plt.xlabel("products")
plt.ylabel("Quantity Sold")
plt.show()
print(data[data["Product"]=="iPhone"]["Quantity_Sold"].sum()) #30 
print(data[data["Product"]=="Samsung Galaxy"]["Quantity_Sold"].sum()) #30
plt.figure()
CATEGORIES=["Phone","Laptop","Tablet","Accessories"]
total=[data[data["Category"]=="Phone"]["Revenue"].sum(),
data[data["Category"]=="Laptop"]["Revenue"].sum(),
data[data["Category"]=="Tablet"]["Revenue"].sum(),
data[data["Category"]=="Accessories"]["Revenue"].sum(),
]
plt.bar(CATEGORIES,total,color=["yellow","brown","blue","skyblue"])
plt.title("Total Category by Revenue")
plt.xlabel("Categories")
plt.ylabel("Revenue")
plt.show()
plt.figure()
plt.scatter(data["Price"],data["Quantity_Sold"],color="purple")
plt.title("Price vs Quantity Sold Analysis")
plt.xlabel("Price")
plt.ylabel("Quantity Sold")
plt.show()

