import pandas as pd


def clean_data():

    df = pd.read_csv(
        "data/raw/data.csv",
        encoding="latin1"
    )

    print(df.head())

    print(df.shape)

    df.dropna(inplace=True)

    df = df[
        ~df['InvoiceNo']
        .astype(str)
        .str.contains('C')
    ]

    df = df[df['Quantity'] > 0]

    df = df[df['UnitPrice'] > 0]

    df['InvoiceDate'] = pd.to_datetime(
        df['InvoiceDate']
    )

    df['Revenue'] = (
        df['Quantity'] *
        df['UnitPrice']
    )

    df.to_csv(
        "data/processed/cleaned_data.csv",
        index=False
    )

    print("Cleaning Done")

    return df