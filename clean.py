import pandas as pd

df = pd.read_excel("seminar-project.xlsx")
df.columns = ["S/No", "Name", "Study Centre", "Matric Number", "Programme", "Seminar Title"]
df = df.dropna(subset=["Seminar Title"])
df["S/No"] = df["S/No"].astype(int)
df["Matric Number"] = df["Matric Number"].str.upper().str.rstrip(".")
df["Year"] = "20" + df["Matric Number"].str[3:5]
df["Study Centre"] = df["Study Centre"].fillna("Unknown")
df.to_excel("seminar_cleaned.xlsx", index=False)
import matplotlib.pyplot as plt
counts = df["Study Centre"].value_counts()
counts.plot(kind="bar", title="Students per Study Centre")
plt.tight_layout()
plt.show()
print(df.shape)