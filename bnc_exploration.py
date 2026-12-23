# loading and inspecting the data
import pandas as pd

my_file = "concordance_preloaded_bnc2_tt31_20261002072841.csv"
df = pd.read_csv(my_file, skiprows=6)
print("rows and columns:",df.shape)
print(df.head())

# selecting a column and counting categories
kwic_col = df["KWIC"]
cleaning = kwic_col.str.strip().str.lower()
counts = cleaning.value_counts()
print(counts)
total_cats = cleaning.nunique()
print("total_categories:",total_cats)
# filtering
df["KWIC"] = cleaning 
question = df["KWIC"].str.startswith("the/dt  said")
the_said = df[question]
print("total_the_said:",the_said.shape)
print(the_said.head(5))
# Register analysis and percentages
ref_counts = the_said["Reference"].value_counts()
print(ref_counts)
ref_percent = the_said["Reference"].value_counts(normalize=True)*100 # bnc register distribution(%)
print(ref_percent.round(1))