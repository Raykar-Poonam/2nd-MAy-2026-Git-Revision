import openpyxl


def rownum(filename, sheet):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    return Sheet.max_row


def readData(filename, sheet, row_num, col_num):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    return Sheet.cell(row=row_num, column=col_num).value


def writeData(filename,sheet,row_num,col_num,data):
    Excel_File = openpyxl.load_workbook(filename)
    Sheet = Excel_File[sheet]
    Sheet.cell(row=row_num,column=col_num).value = data
    Excel_File.save(filename)
