import openpyxl

# 1.打开Excel文件
work_book = openpyxl.load_workbook(r'qiandao18.xlsx')
# print(work_book, type(work_book)) # <openpyxl.workbook.workbook.Workbook object at 0x000002AB7F0F3250> <class 'openpyxl.workbook.workbook.Workbook'>

# 2.读取Excel文件中的sheet
# print(work_book.worksheets)  # [<Worksheet "签到数据">, <Worksheet "活动信息">]
# sheet = work_book.worksheets[0]
# print(sheet)
# for sheet in work_book.worksheets:
#     print(sheet)
#     print(sheet.title)

sheet = work_book.worksheets[0]

# 3.获取单元格（对象）
# cell = sheet.cell(row=1, column=1)
# print(cell.value)

# 4.获取某一行的单元格
# row = sheet[1]
# # print(row)  # (<Cell '签到数据'.A1>, <Cell '签到数据'.B1>, <Cell '签到数据'.C1>, <Cell '签到数据'.D1>, <Cell '签到数据'.E1>, <Cell '签到数据'.F1>)
# for cell in row:
#     print(cell.value)

# 5.获取所有行的单元格 rows
# for row in sheet.rows:
#     # print(row)
#     row_data = []
#     for cell in row:
#         # print(cell.value)
#         row_data.append(cell.value)
#     print(row_data)


# # 获取某些行 iter_rows
# data_dict = {}
# for row in sheet.iter_rows(min_row=2, max_row=10):
#     # print(row, type(row))
#     # print(row[1].value, row[5].value)
#     key = row[1].value
#     value = row[5].value
#     data_dict[key] = value
# print(data_dict)

# ---------------------------------------------------------------

# 获取表头
# head_list = []
# head_cell_list = sheet[1]  # 第一行
# for cell in head_cell_list:
#     head_list.append(cell.value)
# print(head_list)
#
# # 获取每一行数据
# for cell_list in sheet.iter_rows(min_row=2):
#     row_list = []
#     for cell in cell_list:
#         row_list.append(cell.value)
#     # print(row_list)
#     temp_list = []
#     for idx, title in enumerate(head_list):
#         # print(title, row_list[idx])
#         temp_list.append(f"{title}:{row_list[idx]}")
#
#     row_string = ",".join(temp_list)
#     print(row_string)

# ----------------------------------------------
# 新建
# from openpyxl import workbook, load_workbook
#
# wb = workbook.Workbook()
# sheet = wb.worksheets[0]
#
# cell = sheet.cell(1, 1)
# cell.value = "中国联通"
#
# wb.save("xxxx.xlsx")

# 原 Excel修改
# from openpyxl import workbook, load_workbook
# wb = load_workbook("qiandao18.xlsx")
# sheet = wb.worksheets[0]
# cell = sheet.cell(1, 1)
# cell.value = "中国联通"
# wb.save("xxxx.xlsx")