import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv("customer_data.csv")
print(data)
print("First 5 rows")
print(data.head())

print(" data inforamtion")
data.info()

print(" Total customer")
print(data["CustomerID"].count())

print("Total purchase:")
print(data["PurchaseAmount"].sum())

print("Average purchase")
print(data["PurchaseAmount"].mean())

citywise_customer=data.groupby("City")["CustomerID"].count()
print("city wise count")
print(citywise_customer)

citywise_purchase=data.groupby("City")["PurchaseAmount"].sum()
print("city wise purchase")
print(citywise_purchase)

gender_wise_count=data.groupby("Gender")["CustomerID"].count()
print("Gender wise count")
print(gender_wise_count)

gender_wise_average_purchase=data.groupby("Gender")["PurchaseAmount"].mean()
print("gender wise average purchase")
print(gender_wise_average_purchase)

hightest_purchase_customer=data["PurchaseAmount"].idxmax()
person_name=data.loc[hightest_purchase_customer,"Name"]
print("hightest purchase customer name",person_name)

lowest_purchase_customer=data["PurchaseAmount"].idxmin()
person_name=data.loc[lowest_purchase_customer,"Name"]
person_city=data.loc[lowest_purchase_customer,"City"]
print("lowest purchase customer name",person_name)
print("lowest purchase customer city",person_city)

city_wise_average_purchase=data.groupby("City")["PurchaseAmount"].mean()
print("City wise average purchase")
print(city_wise_average_purchase)

city_wise_hightest_purchase=data.groupby("City")["PurchaseAmount"].max()
print("city wise hightest purchase value")
print(city_wise_hightest_purchase)

purchase_customer=data[data["PurchaseAmount"]<4000]
print("less than 4000 customer")
print(purchase_customer)

age_wise=data[data["Age"]>25]
print("Age greter than 25")
print(age_wise)

pune_customer=data[data["City"]=="Pune"]
print("pune customer")
print(pune_customer)

max_age=data["Age"].idxmax()
max_age_name=data.loc[max_age,"Name"]
print("Max age customer")
print(max_age_name)

city_customer=data.groupby("City")["CustomerID"].count()
city_customer.plot(kind="bar")
plt.title("City wise customer count")
plt.xlabel("City")
plt.ylabel("Number of customer")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

gender_wise_count=data.groupby("Gender")["CustomerID"].count()
gender_wise_count.plot(
kind="pie",
autopct="%1.1f%%",
startangle=90
)
plt.title("Gender wise customer Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()

city_wise_hightest_purchase_customername=data.groupby("City")["PurchaseAmount"].idxmax()
print("City wise hightest purchase customer name ")
print(data.loc[city_wise_hightest_purchase_customername,["City","Name","PurchaseAmount"]])

gender_wise_hightest_purchase=data.groupby("Gender")["PurchaseAmount"].max()
gender_wise_hightest_purchase_index=data.groupby("Gender")["PurchaseAmount"].idxmax()
print("Gender wise max purchase Amount")
gender_wise_hightest_name=data.loc[gender_wise_hightest_purchase_index,"Name"]
print(gender_wise_hightest_name)
print(gender_wise_hightest_purchase)

print("Count of null value:")
print(data.isnull().sum())
print("Count of duplicate value:")
print(data.duplicated().sum())

