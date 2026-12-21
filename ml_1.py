import pandas as pd

import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("salary.csv", sep="\t")


print(df.head())
print(df.columns.tolist())
#print(df)
feature=['YearsExperience']
x=df[feature]
y=df["Salary"]
model=LinearRegression() 
model.fit(x,y)
predictions=model.predict(x)
mean=mean_absolute_error(y,predictions)
plt.scatter(x,y)
plt.plot(x,predictions)
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.title("Salary vs Experience(linear regression)")
plt.show()
new_data=[[12]]
predicted_salary=model.predict(new_data)
print(predicted_salary)
  

 