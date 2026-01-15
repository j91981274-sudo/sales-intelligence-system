class DataCleaner:
    def __init__(self, df):
        self.df = df

    def validate_columns(self):
        required_columns = {
            "Date",
            "Region",
            "Product",
            "UnitsSold",
            "UnitPrice"
        }

        missing = required_columns - set(self.df.columns)
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

    def clean(self):
        # 1. validate structure
        self.validate_columns()

        # 2. handle missing values
        self.df["UnitsSold"] = self.df["UnitsSold"].fillna(
            self.df["UnitsSold"].mean()
        )

        self.df["UnitPrice"] = self.df["UnitPrice"].fillna(
            self.df["UnitPrice"].median()
        )

        return self.df
