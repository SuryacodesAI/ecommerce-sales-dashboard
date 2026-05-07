from src.data_cleaning import clean_data
from src.eda import perform_eda
from src.rfm_analysis import perform_rfm_analysis

print("Starting Project...")

df = clean_data()

perform_eda(df)

perform_rfm_analysis(df)

print("Project Completed")