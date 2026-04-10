import csv
import random
from faker import Faker

fake = Faker('uk_UA')

middle_male = ["Олександрович", "Іванович", "Петрович", "Миколайович", "Дмитрович", "Сергійович", "Андрійович", "Юрійович", "Михайлович", "Васильович"]
middle_female = ["Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Дмитрівна", "Сергіївна", "Андріївна", "Юріївна", "Михайлівна", "Василівна"]

def generate_employees(total=500):
    data = []
    male_count = int(total * 0.6)
    female_count = total - male_count
    
    for _ in range(male_count):
        data.append([
            fake.last_name_male(), fake.first_name_male(), random.choice(middle_male),
            "Чоловік", fake.date_of_birth(minimum_age=15, maximum_age=80).strftime('%Y-%m-%d'),
            fake.job(), fake.city(), fake.address().replace('\n', ' '), fake.phone_number(), fake.email()
        ])
    
    for _ in range(female_count):
        data.append([
            fake.last_name_female(), fake.first_name_female(), random.choice(middle_female),
            "Жінка", fake.date_of_birth(minimum_age=15, maximum_age=80).strftime('%Y-%m-%d'),
            fake.job(), fake.city(), fake.address().replace('\n', ' '), fake.phone_number(), fake.email()
        ])
    
    random.shuffle(data)
    return data

header = ["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження", "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]

with open('employees.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(generate_employees())

print("CSV файл 'employees.csv' успішно створено (500 записів).")