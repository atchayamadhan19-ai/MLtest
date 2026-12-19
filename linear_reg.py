import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

model=LinearRegression()

df=pd.DataFrame({
    "hours":[1,2,3,4,5,6,7],
    "marks":[20,33,50,58,65,72,80]
})

x=df[["hours"]]
y=df["marks"]

x_train,x_test,y_train,y_test = train_test_split (x,y, test_size=0.2, random_state=42)

model.fit(x_train, y_train)

pred=model.predict(pd.DataFrame({"hours":[15]}))

print(pred)