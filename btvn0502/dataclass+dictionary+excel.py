from dataclasses import dataclass
from openpyxl import load_workbook
import os 
import sys
FILE_DIR  = os.path.abspath(os.path.dirname(__file__))
sys.path.append(os.path.dirname(FILE_DIR))
@dataclass
class SV:
    ma: str
    hodem: str
    ten: str
    ngaysinh: str

def load_students(file_path):
    wb = load_workbook(os.path.join(FILE_DIR, file_path))
    ws = wb.active

    students = {}

    for row in ws.iter_rows(min_row=2, values_only=True):
        ma, hodem, ten, ngaysinh = row

        sv = SV(ma, hodem, ten, ngaysinh)
        students[ma] = sv

    return students

students = load_students("students.xlsx")

sv = students.get("SV001")
print(sv)