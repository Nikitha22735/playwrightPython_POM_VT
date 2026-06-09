import csv
import json

from playwright.sync_api import sync_playwright, Page, expect
import pytest

from utils.jsonHandling import jsonData
from utils.csvhandling import csvData


def test_jsonHandling():
    with open("testdata/creds.json") as data:
        formattedData = json.load(data)

    print(formattedData)
    # print(formattedData["username"])
    print(formattedData["positiveLogin"]["username"])

def test_json2():
    data =  jsonData("testdata/creds.json")
    print(data)


@pytest.mark.datahandling
def test_csvhandling():
      values = []
      with open("testdata/credentails.csv") as data:
        formattedData = csv.DictReader(data)
        for i in formattedData:
            values.append(i)

        print(values)

@pytest.mark.datahandling
def test_csvhandling2():
      values = csvData("testdata/credentails.csv")
      print(values)