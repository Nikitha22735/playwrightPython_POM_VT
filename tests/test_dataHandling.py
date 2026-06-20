import csv
import json
import os

from dotenv import load_dotenv
from openpyxl import load_workbook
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


# @pytest.mark.datahandling
def test_csvhandling():
      values = []
      with open("testdata/credentails.csv") as data:
        formattedData = csv.DictReader(data)
        for i in formattedData:
            values.append(i)

        print(values)

# @pytest.mark.datahandling
def test_csvhandling2():
      values = csvData("testdata/credentails.csv")
      print(values)


#   pip install openpyxl
# @pytest.mark.datahandling
def test_excelhandling():
    workbook = load_workbook("testdata/sample_creds.xlsx")
    print(workbook)
    sheets = []
    for i in workbook:
        sheets.append(i)
    print(len(sheets))
    sheet = workbook["Sheet2"]
    values = []
    for i in sheet.iter_rows(min_row=2,values_only=True):
        values.append(i)

    print(values[0][0])


# @pytest.mark.datahandling
def test_excelhandling_writing():
    workbook = load_workbook("testdata/sample_creds.xlsx")
    sheet = workbook["Sheet2"]
    sheet.append(["tst66","pw22"])
    sheet["A3"] ="New data"
    sheet.delete_rows(2, sheet.max_row)
    workbook.save("testdata/sample_creds.xlsx")

# pip install pytest-dotenv
@pytest.mark.datahandling
def test_cli():
    load_dotenv(dotenv_path=os.getenv("envpathvalue"))
    print(os.getenv("usname123"))
    print(os.getenv("url1"))
    print(os.getenv("pw1"))