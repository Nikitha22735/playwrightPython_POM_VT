
import json


def jsonData(filepath):
     with open(filepath) as data:
        formattedData = json.load(data)
     return formattedData