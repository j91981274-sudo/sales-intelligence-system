import logging

from analysis.data_loader import DataLoader
from analysis.data_cleaner import DataCleaner
from analysis.data_analyzer import DataAnalyzer
from visualization.plots import Plotter
from config.config import DATA_PATH, OUTPUTS_DIR, LOG_FILE

# -------------------------
# Logging configuration
# -------------------------
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_full_analysis():
    logging.info("Running full analysis")

    loader = DataLoader(DATA_PATH)
    df = loader.load()

    cleaner = DataCleaner(df)
    df = cleaner.clean()

    analyzer = DataAnalyzer(df)
    df = analyzer.add_revenue()

    region_df = analyzer.revenue_by_region()
    product_df = analyzer.revenue_by_product()

    analyzer.save_to_csv(region_df, f"{OUTPUTS_DIR}/revenue_by_region.csv")
    analyzer.save_to_csv(product_df, f"{OUTPUTS_DIR}/revenue_by_product.csv")

    plotter = Plotter(df, OUTPUTS_DIR)
    plotter.revenue_by_region()
    plotter.revenue_distribution()

    print("\n✅ Full analysis completed.")
    print("📁 CSV and plots saved in outputs/")
    logging.info("Full analysis completed")

def generate_plots_only():
    logging.info("Generating plots only")

    loader = DataLoader(DATA_PATH)
    df = loader.load()

    cleaner = DataCleaner(df)
    df = cleaner.clean()

    analyzer = DataAnalyzer(df)
    df = analyzer.add_revenue()

    plotter = Plotter(df, OUTPUTS_DIR)
    plotter.revenue_by_region()
    plotter.revenue_distribution()

    print("\n📊 Plots generated in outputs/")
    logging.info("Plots generated")

def main_menu():
    while True:
        print("\n=== SALES INTELLIGENCE SYSTEM ===")
        print("1. Run full analysis")
        print("2. Generate plots only")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            run_full_analysis()
        elif choice == "2":
            generate_plots_only()
        elif choice == "3":
            print("👋 Exiting application.")
            logging.info("Application exited by user")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    logging.info("Application started")
    main_menu()
