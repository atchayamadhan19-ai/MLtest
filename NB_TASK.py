# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.naive_bayes import BernoulliNB

# from sklearn.feature_extraction.text import CountVectorizer


# data=pd.read_csv("spam_not_spam_dataset.csv")

# # print(data)
# model=BernoulliNB()

# X=data[["message"]]
# y=data["label"]

# cv = CountVectorizer(binary=True)
# X = cv.fit_transform(X)

# # print(x)

# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
# model.fit(X_train,y_train)

# new=cv.transform({"message":["Double your money in seven days. Invest today."]})

# pred=model.predict(new)
# print(pred)
