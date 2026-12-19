# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.naive_bayes import BernoulliNB

# model=BernoulliNB()

# Data=pd.DataFrame({
#     "Free":[1,1,1,1,0,0,0,1,0,0],
#     "Win":[1,1,0,1,1,0,0,0,0,1],
#     "Category":["Spam","Spam","Spam","Spam","Spam",
#                 "Not Spam","Not Spam","Not Spam","Not Spam","Not Spam"]
# })

# X=Data[["Free","Win"]]
# Y=Data["Category"]

# X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.2,random_state=42)
# model.fit(X_train,Y_train)

# new_email=pd.DataFrame({"Free":[1],"Win":[0]})

# print(model.predict(new_email))