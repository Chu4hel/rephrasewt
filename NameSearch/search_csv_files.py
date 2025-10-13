import os
import csv

def find_target_in_csv(directory, target) -> bool:
    # Перебираем все файлы в указанной директории
    for filename in os.listdir(directory):
        if filename.endswith(".csv"):
            file_path = os.path.join(directory, filename)
            with open(file_path, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file, delimiter=";", quotechar='"')
                # Перебираем строки в файле CSV
                for row in reader:
                    srow = " ".join(row)
                    # Если целевая строка найдена, печатаем информацию о файле и возвращаем True
                    if target in srow:
                        print(f"Целевая строка найдена в файле: {file_path}")
                        print(row)
    # Если целевая строка не найдена во всех файлах, возвращаем False
    print("Целевая строка не найдена в файлах CSV.")
    return False