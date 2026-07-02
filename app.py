import os
import json

data ={}
bootkamp_dicts={}
bootkamp_dict ={}
bootkamp_dict['title'] ='karvand python'
bootkamp_dict['year'] = '2026'

bootkamp_dicts['bootcamp'] = bootkamp_dict

base_path = os.getcwd()
json_path =f'{base_path}/data/karvands.json'
karvands = []



if not os.path.exists(f'{base_path}/data'):
    os.makedirs(f'{base_path}/data')
    
if not os.path.exists(json_path):
        with open(json_path , 'a')as file:
            data = {
            'bootkamp' : bootkamp_dicts,
            'karvand' :karvands
                }
            json.dump( data ,
            file,
            indent=4,
            ensure_ascii=False)
        
msg = """MENU
1-Add Karvand
2-Show Karvands
3-Search Karvand By ID
4-Search Karvands By Skills
5-Edit Karvand
6-Delete Karvand
7-Karvands Report"""



def read_file():
        with open(json_path , 'r')as file:
            try:
                file_data = json.load(file)  
            except:
                file_data = {}
            return file_data
def save_file():
        with open(json_path , 'w')as file:
            try:
                data = {
                    'bootkamp' : bootkamp_dicts,
                    'karvand' :karvands
                }
                
                json.dump( data,
                file,
                indent=4,
                ensure_ascii=False)

            except:
                file_data = {}

def get_ready_file():
    data = read_file()
    karvands =data['karvand']
    return karvands


def get_last_id(karvands):
    
    if len (karvands) == 0 :
        return 1
    else:
        karvands.sort(key=lambda x: x["id"],reverse= True)
        karvand = karvands[0]
        
        return karvand['id'] + 1

def add_karvand(karvands):
    karvand = {}
    karvand['id'] = get_last_id(karvands)
    karvand['full_name'] = input(f'Enter Karvand`s FullName :').lower()
    karvand['email'] = input(f'Enter Karvand`s Email :')
    karvand['city'] = input(f'Enter Karvand`s City :')
    education_dict ={}
    education_dict['degree'] = input(f'Enter Karvand`s Degree :')
    education_dict['field'] = input(f'Enter Karvand`s Field :')
    
    karvand['education'] = education_dict
    is_need_to_add_skill = int(input('Do you Want To Add Skill? (1- Yes/ 2-No)'))
    
    skills_dikts = []
    while is_need_to_add_skill  == 1:
        skill_dikts ={}
        skill_dikts['name'] = input(f'Enter Karvand`s Skill Name :')
        skill_dikts['level']= input(f'Enter Karvand`s Skill Level :')
        is_in_format = False
        while not is_in_format:
            try:
                score =int(input(f'Enter Karvand`s Score :')) 
                if score< 0 or score>100:
                    
                    print('Score Number Must be Between 0 to 100')
                    
                else:
                    skill_dikts['score']= score
                    is_in_format = True
            except:
                print('Please enter score in digit format')
        
        skills_dikts.append(skill_dikts)
        
        is_need_to_add_skill =int(input('Do you Want To Add More Skill? (1- Yes/ 2-No)'))
        
    karvand['skills'] = skills_dikts
    
    karvands.append(karvand)
    
    save_file()
    
def show_karvands(karvands):
    if len(karvands) == 0:
        print('Thera is nothing to show')
        return
    lines =[]
    no =0
    for i in karvands:

            skills = i['skills']
            skill_lines = []
            skill_no = 0
            if len(skills) != 0 :
                for skill in skills:
                    skill_line =f'skill {skill_no + 1} =  name : {skill["name"]} - level : {skill["level"]} - score : {skill["score"]}'
                    skill_lines.append(skill_line)
                    skill_no +=1

            education = i['education']
            degree = education['degree']
            field = education['field']
            details = ' | '.join(skill_lines)
            
            line = f'Karvand {no + 1 } \nid : {i["id"]} \nfull name : {i["full_name"]} \nemail : {i["email"]} \ncity : {i["city"]} \neducation : {field} - {degree}\nskills : {details}'
            lines.append(line)
            no +=1

    print('\n'.join(lines))
            
    



while True:
    is_in_format = False
    karvands = get_ready_file()
    while not is_in_format:
        try:
            user_input = int(input(msg) )
            is_in_format =True
        except:
            print ('Enter NUmber In Correct Format')
              
        if user_input  in range(1,7):
            is_in_format =True
            
    if user_input == 1 :
        add_karvand(karvands)
        
    if user_input == 2 :
        show_karvands(karvands)
            