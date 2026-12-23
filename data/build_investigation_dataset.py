
import pandas as pd
from pathlib import Path

# Locate the data folder
BASE_DIR = Path(__file__).resolve().parent

# Input files
RISK_FILE = BASE_DIR / "risk_features.csv"
CASES_FILE = BASE_DIR / "investigation_cases.csv"

# Output file
OUTPUT_FILE = BASE_DIR / "investigation_dataset.csv"

# Load datasets
risk_df = pd.read_csv(RISK_FILE)
cases_df = pd.read_csv(CASES_FILE)

# Remove case-related columns already present in risk_df
# We will get these columns directly from cases_df
duplicate_columns = [
    "case_id",
    "case_status",
    "alert_reason",
    "investigation_result"
]

risk_df = risk_df.drop(
    columns=duplicate_columns,
    errors="ignore"
)

# Keep only transactions selected for synthetic review
df = risk_df.merge(
    cases_df,
    on=["transaction_id", "customer_id"],
    how="inner",
    validate="one_to_one"
)

# Identify new devices only when customer history exists
df["new_device_after_history"] = (
    (df["customer_prior_transaction_count"] > 0)
    & (df["previous_device_uses"] == 0)
).astype(int)

# Identify new locations only when customer history exists
df["new_location_after_history"] = (
    (df["customer_prior_transaction_count"] > 0)
    & (df["previous_location_uses"] == 0)
).astype(int)

# Create a simple, explainable triage score
df["triage_score"] = 0

df.loc[df["high_value_transaction"] == 1, "triage_score"] += 2
df.loc[df["new_device_after_history"] == 1, "triage_score"] += 2
df.loc[df["new_location_after_history"] == 1, "triage_score"] += 1
df.loc[df["late_night_transaction"] == 1, "triage_score"] += 1

df.loc[
    (df["has_customer_history"] == 1)
    & (df["amount_vs_customer_avg"] >= 3),
    "triage_score"
] += 2

# Generate human-readable explanations
def generate_reasons(row):
    reasons = []

    if row["high_value_transaction"] == 1:
        reasons.append("High transaction amount")

    if row["new_device_after_history"] == 1:
        reasons.append("New device compared with customer history")

    if row["new_location_after_history"] == 1:
        reasons.append("New location compared with customer history")

    if row["late_night_transaction"] == 1:
        reasons.append("Late-night transaction")

    if (
        row["has_customer_history"] == 1
        and row["amount_vs_customer_avg"] >= 3
    ):
        reasons.append("Amount is at least 3 times the previous average")

    if not reasons:
        reasons.append("No configured risk indicators detected")

    return "; ".join(reasons)


df["triage_reasons"] = df.apply(generate_reasons, axis=1)

# Sort cases by triage score
df = df.sort_values(
    by="triage_score",
    ascending=False
)

# Save investigation dataset
df.to_csv(OUTPUT_FILE, index=False)

# Display results
print("Investigation dataset created successfully!")
print("Total investigation cases:", len(df))
print("Columns:", len(df.columns))
print("Saved at:", OUTPUT_FILE)

print("\nTop investigation cases:")
print(
    df[
        [
            "case_id",
            "transaction_id",
            "customer_id",
            "triage_score",
            "triage_reasons"
        ]
    ].head(10).to_string(index=False)
)
