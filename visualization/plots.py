import os
import matplotlib.pyplot as plt
import seaborn as sns

class Plotter:
    def __init__(self, df, output_dir):
        self.df = df
        self.output_dir = output_dir

        # make sure output directory exists
        os.makedirs(self.output_dir, exist_ok=True)

    def revenue_by_region(self):
        data = (
            self.df
            .groupby("Region")["Revenue"]
            .sum()
            .reset_index()
        )

        plt.figure()
        sns.barplot(data=data, x="Region", y="Revenue")
        plt.title("Revenue by Region")
        plt.tight_layout()

        path = os.path.join(self.output_dir, "revenue_by_region.png")
        plt.savefig(path)
        plt.close()

    def revenue_distribution(self):
        plt.figure()
        sns.histplot(self.df["Revenue"], kde=True)
        plt.title("Revenue Distribution")
        plt.tight_layout()

        path = os.path.join(self.output_dir, "revenue_distribution.png")
        plt.savefig(path)
        plt.close()
