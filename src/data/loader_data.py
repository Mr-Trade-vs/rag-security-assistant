from pathlib import Path
import json

def loadData():
    file_path = Path(__file__).parent/"categories.json"

    with open(file_path, "r", encoding="utf-8") as file:
        content = json.load(file)
        return content["owasp"]
        