import csv


def csvData(filePath):
     values = []
     with open(filePath) as data:
        formattedData = csv.DictReader(data)
        for i in formattedData:
            values.append(i)

        return values