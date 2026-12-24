"""Shared paths and constants for the pilot data scripts."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = os.path.join(ROOT, "upstream")
ACME = os.path.join(UPSTREAM, "ACME_Insurance")
DATA = os.path.join(ROOT, "data")
CSV_DIR = os.path.join(DATA, "csv")
DB_PATH = os.path.join(DATA, "pilot.duckdb")
QUESTIONS = os.path.join(ROOT, "questions")
KEY = os.path.join(ROOT, "answer_key")

REPO_ZIP = "https://codeload.github.com/datadotworld/cwd-benchmark-data/zip/"
COMMIT = "0b75eb62eaf7ea315a863cd7611ebc908149f7e0"

SEED = 20261223
AS_OF = "2024-12-31"          # the data stops here: no claim happens, opens or closes later
QUESTION_YEAR = 2022          # the year used in question 6

# Parent tables first, so a load in this order never breaks a foreign key.
TABLES = [
    "Party_Role", "Party", "Person", "Location_Address", "Physical_Location",
    "Geographic_Location", "Catastrophe",
    "Insurable_Object", "Occurrence", "Agreement", "Policy",
    "Policy_Coverage_Detail", "Policy_Amount", "Premium",
    "Agreement_Party_Role", "Claim", "Claim_Coverage", "Claim_Amount",
    "Loss_Payment", "Loss_Reserve", "Expense_Payment", "Expense_Reserve",
]
