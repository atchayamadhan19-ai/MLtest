# #open the file through file handling

# file=open("task_data.csv","r")
# data=file.read()
# print(data)
# file.close()

# inserting values to file
# file=open("task_data.csv","w")
# file.write("Hours,status\n")
# file.write("1,fail\n")
# file.write("2,fail\n")
# file.write("3,fail\n")
# file.write("4,fail\n")
# file.write("5,pass\n")
# file.write("6,pass\n")
# file.write("7,pass\n")
# file.write("8,pass\n")
# file.close()

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

model=LogisticRegression()

data=pd.read_csv("task_data.csv")

x=data[["Hours"]]
y=data["status"]
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)

test=pd.DataFrame({"Hours":[13]})
pred=model.predict(test)
print(pred)
