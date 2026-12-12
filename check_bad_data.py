"""Проверка фреймворка на специально испорченных данных"""
import shutil
import sqlite3

import pandas as pd

from data_quality_framework import DataQualityFramework
from notifications import NotificationSystem

# делаем копию базы и портим в ней данные
shutil.copy('employees.db', 'employees_bad.db')
conn = sqlite3.connect('employees_bad.db')
df = pd.read_sql('SELECT * FROM employees', conn)

bad_rows = pd.DataFrame([
    {'id': 8, 'name': None, 'age': 150, 'salary': -1000, 'department': 'Sales',
     'join_date': '2026-01-10', 'experience_years': -2, 'salary_category': 'Высокая'},
    {'id': 9, 'name': 'Павел Орлов', 'age': 17, 'salary': 45000, 'department': None,
     'join_date': '2023-04-01', 'experience_years': 1, 'salary_category': 'Средняя'},
])
df = pd.concat([df, bad_rows], ignore_index=True)
df.to_sql('employees', conn, if_exists='replace', index=False)
conn.close()

print("Проверяем испорченную базу employees_bad.db")
dq = DataQualityFramework('employees_bad.db')
report = dq.generate_report()
NotificationSystem().send_console_alert(report)
