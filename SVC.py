import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

Data = pd.DataFrame({
    "Suspicious_Words":[8, 7, 9, 6, 1, 2, 0, 3, 8, 1,
                        7, 2, 9, 0, 6, 1, 8, 3, 2, 7],

    "Links":[5, 4, 6, 4, 0, 1, 0, 1, 5, 0,
             6, 1, 5, 0, 4, 0, 6, 1, 0, 5],

    "Spam":[1, 1, 1, 1, 0, 0, 0, 0, 1, 0,
            1, 0, 1, 0, 1, 0, 1, 0, 0, 1]
})

X=[["Suspicious_Words","Links"]]
y=["Spam"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)

Boundary=StandardScaler()

X_train_scaled = Boundary.fit_transform(X_train)
X_test_scaled=Boundary.transform(X_test)

# Model = SVC(kernel="linear")
Model = SVC(kernel="rbf")

Model.fit(X_train_scaled,y_train)

y_pred=Model.predict(X_test_scaled)

Accuracy=accuracy_score(y_test,y_pred)

print("Accuracy:",Accuracy)

New_email=pd.DataFrame({
    "Suspicious_Words":[8],
    "Links":[5]
})

new_email_scaled=Boundary.transform(New_email)
prediction=Model.predict(new_email_scaled)

print("New email prediction :",prediction)
