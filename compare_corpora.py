import pandas as pd

bnc_file = pd.read_csv("concordance_preloaded_bnc2_tt31_20261002072841.csv",skiprows=6)
web_file = pd.read_csv("concordance_preloaded_ententen21_tt31_20261002073304.csv",skiprows=6)
print("bnc rows:", len(bnc_file))
print("web rows:", len(web_file))

# clean kwic column in both
bnc_kwic = bnc_file["KWIC"]
web_kwic = web_file["KWIC"]
clean_bnc = bnc_kwic.str.strip().str.lower()
clean_web = web_kwic.str.strip().str.lower()
bnc_file["KWIC"] = clean_bnc
web_file["KWIC"] = clean_web

# filtering
bnc_question = bnc_file["KWIC"].str.startswith("the/dt  said")
web_question = web_file["KWIC"].str.startswith("the/dt  said")
bnc_said = bnc_file[bnc_question]
web_said = web_file[web_question]
print("the said in bnc:", len(bnc_said))
print("the said in web:", len(web_said))

# percentage
bnc_total = len(bnc_file)
bnc_count = len(bnc_said)
bnc_percent = (bnc_count / bnc_total) *100
print("BNC percent:", round(bnc_percent, 1))

web_total = len(web_file)
web_count = len(web_said)
web_percent = (web_count / web_total) * 100
print("WEB percent:", round(web_percent, 1))

# top 5 registers and websites
bnc_ref = bnc_said["Reference"]
bnc_ref_counts = bnc_ref.value_counts()
print("top 5 registers:",bnc_ref_counts)

web_ref = web_said["Reference"]
web_ref_counts = web_ref.value_counts()
print("top 5 websites:",web_ref_counts.head(5))