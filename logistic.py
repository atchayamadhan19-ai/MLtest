# import pandas as pd
# from sklearn.linear_model import LogisticRegression
# from sklearn.model_selection import train_test_split

# model=LogisticRegression()

# data=pd.DataFrame({
#         "hours":[1,2,3,4,5,6,7,8],
#         "status":["fail","fail","fail","pass","pass","pass","pass","pass"]

# })

# X=data[["hours"]]
# Y=data["status"]

# X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)

# model.fit(X_train,Y_train)

# test=pd.DataFrame({"hours":[16]})
# pred=model.predict(test)
# print(pred)