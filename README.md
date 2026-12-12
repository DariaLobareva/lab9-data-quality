# Лабораторная работа №9 — Data Quality Framework

## Как запустить
```
pip install -r requirements.txt
python data_quality_framework.py   # отчет и графики в static/
python dashboard.py                # дашборд http://localhost:5000
python notifications.py            # уведомления в консоли
python -m pytest test_data_quality.py -v
python check_bad_data.py           # пример с испорченными данными
```

## Проверки
Полнота (>= 95%), точность (возраст 18–70, зарплата > 0, департамент из списка), консистентность (стаж >= 0, категория зарплаты), дрифт (средний возраст, средняя зарплата, распределение департаментов).

## Пример обнаруженных проблем
На испорченных данных (`check_bad_data.py`) показатель 56.2%, 7 алертов: пустые name/department, возраст 150 и 17, отрицательная зарплата, департамент Sales, отрицательный стаж.

## Email уведомления
В `config.json` поставить `"enabled": true`, указать smtp_server, smtp_port, sender_email, пароль приложения и список получателей.
