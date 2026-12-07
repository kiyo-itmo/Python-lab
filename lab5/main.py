# varial 4
import re 
import csv

# task 1
#Найдите слово, написанное через дефис
with open("task1-en.txt", "r", encoding="utf-8") as file:
    text = file.read()


result = re.findall(r"\b[A-Za-z]+(?:-[A-Za-z]+)+\b", text)

for word in result:
    print(word)

print("Всего найдено:", len(result))

# Всю информацию в круглых скобках.

contents = re.findall(r"\(([^()]*\))", text)

for content in contents:
    print(content)

print("Всего:", len(contents))

#task 2 Все ссылки в домене .com.
with open("task2.html", "r",encoding ="utf-8") as file:
    html_content = file.read()
    pattern = r'''https?://[A-Za-z0-9.-]+\.com(?=[:/?#"'\s<>]|$)[^\s"'<>)]*'''
    links = re.findall(pattern, html_content)
    for link in links:
        print(link)

    print("Всего найдено:", len(links))

#task3  Восстановите таблицу данных и сохраните её в формате CSV
with open("task3.txt", "r", encoding="utf-8") as file:
    text = file.read()

data = text.split()


def row(group):
    user_id = None
    surname = None
    email = None
    date = None
    website = None
    for value in group:
        if re.fullmatch(r"\d+", value):
            user_id = value

        elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            date = value

        elif re.fullmatch(r"https?://\S+", value):
            website = value

        elif re.fullmatch(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", value):
            email = value

        elif re.fullmatch(r"[A-Z][a-z]+", value):
            surname = value
        
    return [user_id, surname, email, date, website]

rows = []
for i in range(0, len(data), 5):
    group = data[i:i+5]
    row_data = row(group)

    if None in row_data:
        print("Incomplete record:", group)
        continue

    rows.append(row_data)

with open("task3_result.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    
    writer.writerow(["ID", "Фамилия", "Email", "Дата регистрации", "Сайт"])
    writer.writerows(rows)
print("Всего записей:", len(rows))