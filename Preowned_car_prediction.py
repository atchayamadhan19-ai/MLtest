import pandas as pd

# print(pd.__version__)

DATA = pd.read_csv("Pre-owned cars.csv")
# print(DATA)
# print(DATA.to_string())

# # print first 5 rows
# D1=DATA.head()
# print(D1)

# last 5 rows
# D2=DATA.tail()
# print(D2)

# no. of rows and columns
# D3=DATA.shape
# print(D3)

# info abt column
# D4=DATA.info()
# print(D4)

# Summary
# D5=DATA.describe()
# print(D5)

# missing values
print(DATA.isnull().sum())

# Duplicate values
# print(DATA.duplicated().sum())
# print(DATA[DATA.duplicated()])
DATA.drop_duplicates()
# print(DATA.shape)

# remove null rows
# DATA.dropna(inplace=True)

# # filling missing value(engine_capacity)
print(DATA['engine_capacity(CC)'].isnull().sum())

# relation bt mk_yr,reg_yr
# print(DATA[['make_year','reg_year']].head())

# remove null column
# to lowercase
DATA['brand']=DATA['brand'].str.lower()
DATA['brand']=DATA['brand'].fillna('unknown')
# print("BRANDS AVAILABLE")
# print(DATA['brand'])
# print(DATA['brand'].unique())

# DATA['model']=DATA['model'].str.lower()
# DATA['model']=DATA['model'].fillna('unknown')
# # print("MODELS")
# # print(DATA['model'])
# # print(DATA['model'].unique())

# DATA['fuel_type']=DATA['fuel_type'].str.lower()
# DATA['fuel_type']=DATA['fuel_type'].fillna('unknown')
# # print(DATA['fuel_type'])
# # print(DATA['fuel_type'].unique())

# # print(DATA['has_insurance'])
# # print(DATA['has_insurance'].unique())
# DATA['has_insurance']=(DATA['has_insurance'].fillna('unknown'))

# # (price)
# DATA['price']=DATA['price'].fillna(DATA['price']).mean()
# # print(DATA['price'].to_string())

# # (transmission)
# DATA['transmission']=DATA['transmission'].fillna('unknown')
# # print(DATA['transmission'].to_string())

# # (spare_key)
# DATA['spare_key']=DATA['spare_key'].fillna('unknown')
# # print(DATA['spare_key'].to_string())

# # (title)
# DATA['title']=DATA['title'].fillna('unknown')
# # print(DATA['title'].to_string())

# # (overall cost)
# DATA['overall_cost']=DATA['overall_cost'].fillna(DATA['overall_cost'].mean())

# # (ownership)
# DATA['ownership']=DATA['ownership'].fillna('unknown')

# # km_driven
# DATA['km_driven']=DATA['km_driven'].fillna(DATA['km_driven'].median())

# # MAKE_YEAR
# DATA['make_year']=DATA['make_year'].fillna('UNKNOWN')

# # reg_no
# DATA['reg_number'].fillna('unknown')
# print(DATA)

# # print(DATA.isnull().sum())


# from sklearn.model_selection import train_test_split
# from sklearn.tree import DecisionTreeRegressor


# X = DATA[['km_driven', 'engine_capacity(CC)', 'overall_cost']]

# y = DATA['price']

# X_train, X_test, y_train, y_test = train_test_split(
#     X, y, test_size=0.2, random_state=42
# )


# model = DecisionTreeRegressor()


# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)

# print("Actual Price:")
# print(y_test)

# print("Predicted Price:")
# print(y_pred)



