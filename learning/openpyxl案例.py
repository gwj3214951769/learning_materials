import re
import os

import requests
from bs4 import BeautifulSoup
from openpyxl import workbook, load_workbook
from openpyxl.utils.cell import get_column_letter
from openpyxl.styles import Alignment, Border, Side, Font, PatternFill

DB_FILE_PATH = "db.xlsx"
BORDER = Border(
    top=Side(style="thin", color="292421"),
    right=Side(style="thin", color="292421"),
    bottom=Side(style="thin", color="292421"),
    left=Side(style="thin", color="292421"),
)


def check_exists(name):
    """
    监测用户名是否在Excel文件中存在
    :param name: 用户名
    :return: True，存在； False，表示不存在
    """

    # 1.文件不存在，则直接返回False
    if not os.path.exists(DB_FILE_PATH):
        return False

    # 2.文件存在，读文件 + 比较
    wb = load_workbook(DB_FILE_PATH)
    sheet = wb.worksheets[0]
    for row in sheet.iter_rows(min_row=2):
        # 元组 (cell,cell,cell,cell,cell,)
        text = row[0].value
        if text == name:
            return True
    return False


def do_register(name, pwd):
    """
    用户注册，并写入到Excel文件
    :param name: 名字
    :param pwd: 密码
    """

    if os.path.exists(DB_FILE_PATH):
        wb = load_workbook(DB_FILE_PATH)
        sheet = wb.worksheets[0]

        for cell in sheet[1]:
            cell.border = BORDER
            cell.fill = PatternFill("solid", fgColor="FFD700")

        next_row_index = sheet.max_row + 1
    else:
        wb = workbook.Workbook()
        sheet = wb.worksheets[0]

        header_list = ["用户名", "密码"]
        for col_index, text in enumerate(header_list, 1):
            cell = sheet.cell(1, col_index)
            cell.value = text
            cell.border = BORDER
            cell.fill = PatternFill("solid", fgColor="FFD700")

        next_row_index = 2

    # 2.写入
    row_list = [name, pwd]
    for col_index, text in enumerate(row_list, 1):
        cell = sheet.cell(next_row_index, col_index)
        cell.value = text
        cell.border = BORDER

    # 3.保存
    wb.save(DB_FILE_PATH)


def run():
    user = input("用户名：")
    password = input("密码：")

    if check_exists(user):
        print("用户名已存在")
        return

    do_register(user, password)


if __name__ == '__main__':
    run()