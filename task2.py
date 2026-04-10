import pandas as pd
from datetime import datetime

def calculate_age(born_str):
    born = datetime.strptime(born_str, '%Y-%m-%d')
    today = datetime.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

try:
    df = pd.read_csv('employees.csv')
    df['Вік'] = df['Дата народження'].apply(calculate_age)
    
    columns = ["Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]
    
    with pd.ExcelWriter('employees.xlsx', engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='all', index=False)
        df[df['Вік'] < 18][columns].to_excel(writer, sheet_name='younger_18', index=True)
        df[(df['Вік'] >= 18) & (df['Вік'] <= 45)][columns].to_excel(writer, sheet_name='18-45', index=True)
        df[(df['Вік'] > 45) & (df['Вік'] <= 70)][columns].to_excel(writer, sheet_name='45-70', index=True)
        df[df['Вік'] > 70][columns].to_excel(writer, sheet_name='older_70', index=True)
        
    print("Ok, програма завершила свою роботу успішно.")
except FileNotFoundError:
    print("Помилка: файл CSV не знайдено.")
except Exception as e:
    print(f"Помилка при створенні XLSX: {e}")