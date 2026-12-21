import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
#load data
df=pd.read_csv("melb_clean.csv")
#select features and target
x=df[["Rooms","Bathroom","Landsize","BuildingArea","YearBuilt"]]
y=df["Price"]
#split data(88% train,20% test)
x_train, x_test, y_train, y_test=train_test_split(x,y, test_size=0.2,random_state=42)
#scale features
scaler=StandardScaler()
x_train=scaler.fit_transform(x_train)
x_test=scaler.transform(x_test)
#train model
model=LinearRegression()
model.fit(x_train,y_train)
#make predictions
predictions=model.predict(x_test)
#evaluate
mae=mean_absolute_error(y_test,predictions)
r2=r2_score(y_test,predictions)
print(f"mean absolute error:${mae:.2f}")
print(f"R^2 score:{r2:.3f}")
#show feature importance(coefficients)
#print("\nfeature importance") 
#for feature, coef in zip(x.columns,model.coef_):
#print(f"{feature}:{coef:,2f}")
#plot
plt.scatter(y_test,predictions,alpha=0.5)
plt.xlabel("actual price($)")
plt.ylabel("predictions price($)")
plt.title("actual vs predicted house prices")
#add perfect prediction line
min_price=min(y_test.min(),predictions.min())
max_price=max(y_test.max(),predictions.max())
plt.plot([min_price,max_price],[min_price,max_price],"r--",label="perfect prediction")
plt.legend()
plt.show()
