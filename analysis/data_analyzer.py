class DataAnalyzer:
    def __init__(self, df):
        self.df = df

    def add_revenue(self):
        """
        Revenue = UnitsSold * UnitPrice
        """
        self.df["Revenue"] = self.df["UnitsSold"] * self.df["UnitPrice"]
        return self.df

    def revenue_by_region(self):
        return (
            self.df
            .groupby("Region")["Revenue"]
            .sum()
            .reset_index()
        )

    def revenue_by_product(self):
        return (
            self.df
            .groupby("Product")["Revenue"]
            .sum()
            .reset_index()
        )

    def save_to_csv(self, df, path):
        df.to_csv(path, index=False)
