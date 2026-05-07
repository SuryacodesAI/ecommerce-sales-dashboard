from datetime import timedelta


def perform_rfm_analysis(df):

    snapshot_date = (
        df['InvoiceDate'].max()
        + timedelta(days=1)
    )

    rfm = df.groupby('CustomerID').agg({

        'InvoiceDate': lambda x:
        (snapshot_date - x.max()).days,

        'InvoiceNo': 'count',

        'Revenue': 'sum'

    })

    rfm.columns = [
        'Recency',
        'Frequency',
        'Monetary'
    ]

    print(rfm.head())

    rfm.to_csv(
        "data/processed/rfm_analysis.csv"
    )

    print("RFM Analysis Done")