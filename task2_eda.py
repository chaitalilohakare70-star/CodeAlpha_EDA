import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("cleaned_books_data.csv")

df["Book Name"] = df["Book Name"].str.strip()
df["Price"] = df["Price"].astype(str).str.replace(r"[^0-9.]", "", regex=True)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df["Availability"] = df["Availability"].str.strip()

df = df.drop_duplicates()
df = df.dropna(subset=["Price", "Rating", "Availability"])
df.to_csv("cleaned_books_data.csv", index=False)

print("Cleaned dataset saved successfully!")

sns.set_style("whitegrid")

plt.figure(figsize=(8, 5))
plt.hist(df["Price"], bins=20, edgecolor="black")
plt.title("Book Price Distribution")
plt.xlabel("Price")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("book_price_distribution.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Rating")
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("book_rating_distribution.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(x=df["Price"])
plt.title("Book Price Box Plot")
plt.xlabel("Price")
plt.tight_layout()
plt.savefig("book_price_boxplot.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Availability")
plt.title("Book Availability Distribution")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("book_availability.png")
plt.close()

print("All four graphs generated successfully!")

print("Total records analyzed:", len(df))

print("Saved graph files:")

print(os.path.abspath("book_price_distribution.png"))
print(os.path.abspath("book_rating_distribution.png"))
print(os.path.abspath("book_price_boxplot.png"))
print(os.path.abspath("book_availability.png"))