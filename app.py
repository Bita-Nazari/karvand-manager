import os

base_path = os.getcwd()

if not os.path.exists(f'{base_path}/data'):
    os.makedirs(f'{base_path}/data')
    
if not os.path.exists(f'{base_path}/data/karvands.json'):
    with open(f'{base_path}/data/karvands.json' , 'a')as file:
        file.close()
        