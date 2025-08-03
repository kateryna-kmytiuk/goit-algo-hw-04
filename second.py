from pathlib import Path

def get_cats_info(path):
    if not Path(path).exists():
        print('Файл не існує!')
        return 
    
    with open(path, "r", encoding='utf-8') as f:
        cats = [{'id': cat[0], 'name': cat[1], 'age': cat[2]} 
                for cat in (el.strip().split(',') 
                for el in f.readlines())]
    return cats


cats_info = get_cats_info("cats_file.txt")
print(cats_info)