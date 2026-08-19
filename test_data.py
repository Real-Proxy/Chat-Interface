import json

DATASET_FILE = "SLM_Next_Question_Dataset 1.json"

with open(DATASET_FILE, "r", encoding="utf-8") as file:
    TEST_DATA = json.load(file)