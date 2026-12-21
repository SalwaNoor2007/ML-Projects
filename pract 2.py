import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
df=pd.raed_csv("salary.csv")
#print(df)
feature=["YearsExperience"]
X=df[feature]  
Y=df["Salary"]
model=[LinearRegression]
model.fit(X,Y)
#prediction
predictions=model.predict()
#metrics
mean=mean_absolute_error(Y,predictions)
plt.scatter(X,Y)
plt.plot(X,predictions)
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.title("Salary vs Experience(Linear Regrassion)")
plt.show()
#new data-------years of experience
new_data=[[5]]
predicted_salary=model.predict(new_data)
print(predicted_salary)
