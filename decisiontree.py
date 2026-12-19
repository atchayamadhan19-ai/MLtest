# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.tree import DecisionTreeClassifier

# model=DecisionTreeClassifier(max_depth=3)

# data=pd.DataFrame({  
#     "Hours":[1,2,3,4,5,6,7,8,9],
#     "Attendance":[50,55,60,65,70,75,80,85,90],
#     "Results":["fail","fail","fail","fail","pass","pass","pass","pass","pass"]
# })

# x=data[["Hours","Attendance"]]
# y=data["Results"]

# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

# model.fit(x_train,y_train)

# test=pd.DataFrame({"Hours":[2],"Attendance":[50]})
# pred=model.predict(test)
# print(pred)
