# Loading and inspecting the data
import pandas as pd

ent_file = "concordance_preloaded_ententen21_tt31_20261002073304.csv"
df = pd.read_csv(ent_file,skiprows=6)  #skip sketch engine metadata header rows
print("rows and columns:",df.shape)
print(df.head())

# cleaning and counting kwic categories
kwic_col = df["KWIC"]
cleaning = kwic_col.str.strip().str.lower()  # normalize kwic text(whitespace & case)
counts = cleaning.value_counts()
print(counts)
total_cats = cleaning.nunique()
print(total_cats)

# filtering

df["KWIC"] = cleaning
question = df["KWIC"].str.startswith("the/dt  said")  # prefix filter to capture POS-tag variants of "the said"
the_said = df[question]
print("total_the_said:",the_said.shape)
print(the_said.head(5))

# register analysis and percentages
ref_col = the_said["Reference"].value_counts()
print(ref_col.head(10))
register_cats = the_said["Reference"].nunique()
print("total_register_categories:",register_cats)
ref_percent = the_said["Reference"].value_counts(normalize=True) *100  # web domain distribution and relative frequency(%)
print(ref_percent.round(1))