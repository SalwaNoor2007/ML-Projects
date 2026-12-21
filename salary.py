import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("salary.csv")
#print(df)
#print(df.columns)
x=df["YearsExperience"]
y=df["Salary"]
plt.scatter(x,y,color="green")
plt.xlabel("years experience")
plt.ylabel("salary")
plt.show()