import pandas as pd

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 40, 28],
    'City': ['New York', 'Edinburgh', 'Dublin', 'London', 'Paris'],
    'Country': ['USA', 'Scotland', 'Ireland', 'UK', 'France']
}

if __name__ == "__main__":
    df = pd.DataFrame(data)
    if df['Age'].max() > 30:
        print("Employees older than 30:")
        print(df[df['Age'] > 30])
    if df['Age'].min() < 30:
        print("Employees younger than 30:")
        print(df[df['Age'] < 30])

    print("we have employee from: ")
    print("Cities:")
    print(df['City'])
    print("Countries:")
    print(df['Country'])

