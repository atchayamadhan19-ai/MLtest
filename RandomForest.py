# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.ensemble import RandomForestClassifier

# data=pd.DataFrame({  
#     "Hours":[1,2,3,4,5,6,7,8,9],
#     "Attendance":[50,55,60,65,70,75,80,85,90],
#     "Results":["fail","fail","fail","fail","pass","pass","pass","pass","pass"]
# })

# x=data[["Hours","Attendance"]]
# y=data["Results"]

# model=RandomForestClassifier(n_estimators=3,random_state=42)

# model.fit(x,y)

# new_student=pd.DataFrame({
#     "Hours" :[6],
#     "Attendance" :[78]
# })

# Result=model.predict(new_student)

# print(Result)

