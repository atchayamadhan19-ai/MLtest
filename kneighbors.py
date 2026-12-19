# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.neighbors import KNeighborsClassifier

# model=KNeighborsClassifier(n_neighbors=3)

# data=pd.DataFrame({
#     "Hours":[1,2,3,4,5,6,7,8],
#     "Attendance":[15,25,35,45,55,65,75,85],
#     "Results":[0,0,0,0,0,1,1,1]
# })
# # print(data)
# x=data[["Hours","Attendance"]]
# y=data["Results"]

# # print(x)
# # print(y)

# x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
# model.fit(x_train,y_train)

# test=pd.DataFrame({"Hours":[15],"Attendance":[40]})
# pred=model.predict(test)
# print(pred)


