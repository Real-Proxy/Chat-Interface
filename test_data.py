import json
from json.decoder import JSONDecodeError
# DATASET_FILE = "SLM_Next_Question_Dataset 1.json"

# with open(DATASET_FILE, "r", encoding="utf-8") as file:
#     TEST_DATA = json.load(file)

# json
def read_json(json_path):
    print("json path :",json_path)
    
    try:
        with open(json_path, 'r', encoding="utf-8") as file:
            data = json.load(file)
        # print(data)
        return data
    except FileNotFoundError:
        print("File not found!")
    except JSONDecodeError:
        print("Invalid JSON format!")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

# read_json("saved_transcript\SLM_Next_Question_Dataset 1.json")
#csv/Excel