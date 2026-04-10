import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

def get_age(born):
    return datetime.today().year - datetime.strptime(born, '%Y-%m-%d').year

try:
    df = pd.read_csv('employees.csv')
    df['Вік'] = df['Дата народження'].apply(get_age)
    print("Ok. Починаю аналіз...")

    # 1. Розподіл за статтю
    genders = df['Стать'].value_counts()
    print(f"\nСтатистика за статтю:\n{genders}")
    genders.plot(kind='pie', autopct='%1.1f%%', title='Розподіл за статтю')
    plt.show()

    # 2. Розподіл за віком
    bins = [0, 18, 45, 70, 100]
    labels = ['<18', '18-45', '45-70', '>70']
    df['Категорія'] = pd.cut(df['Вік'], bins=bins, labels=labels)
    ages = df['Категорія'].value_counts().sort_index()
    print(f"\nСтатистика за категоріями віку:\n{ages}")
    ages.plot(kind='bar', color='skyblue', title='Вікові категорії')
    plt.xlabel('Категорії'); plt.ylabel('Кількість')
    plt.show()

except Exception as e:
    print(f"Проблема при відкритті файлу: {e}")