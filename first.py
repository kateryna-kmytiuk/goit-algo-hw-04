from pathlib import Path

def total_salary(path):
    if not Path(path).exists():
        print('Файл не існує!')
        return None, None
    with open(path, "r", encoding='utf-8') as f:
        salary = [int(el.strip().split(',')[1]) for el in f.readlines()]
    print(salary)
    return sum(salary), sum(salary)/len(salary)



total, average = total_salary("salary_fil.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")