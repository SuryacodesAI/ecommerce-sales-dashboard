import matplotlib.pyplot as plt


def perform_eda(df):

    country_sales = (
        df.groupby('Country')['Revenue']
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print(country_sales)

    plt.figure(figsize=(12, 6))

    country_sales.plot(kind='bar')

    plt.title("Top Countries Revenue")

    plt.savefig(
        "visuals/top_countries.png"
    )

    df['Month'] = (
        df['InvoiceDate']
        .dt.to_period('M')
    )

    monthly_sales = (
        df.groupby('Month')['Revenue']
        .sum()
    )

    plt.figure(figsize=(12, 6))

    monthly_sales.plot()

    plt.title("Monthly Revenue")

    plt.savefig(
        "visuals/monthly_sales.png"
    )