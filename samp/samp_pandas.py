import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie", "Dell", "Elice", "Fence", "George", "Hatt", "Icey"],
    "Age": [25, 30, 35, 15, 45, 36, 78, 45, 65],
    "City": ["New York", "London", "Paris" ,"Germany", "Zurich", "India", "France", "Palo", "Canada"]
}
df = pd.DataFrame(data)
print(dir(df))
print(df)
print('----------------')
print(df.head(15))       
print('----------------')
print(df.tail(-15))       
print('----------------')
print(df.info())       
print('----------------')
print(df.describe())   
