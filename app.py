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
7-Karvands Report
Enter Your Input : """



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
    
    
def get_skill_list(karvands):
    skill_list = []
    if len (karvands) == 0 :
        return skill_list
    
    for karvand in karvands:
        skills  = karvand['skills']
        for skill in skills:
            skill_list.append((skill['name']).lower())
            
    if len(skill_list) != 0:
        skill_list = list(set(skill_list))
        
    return skill_list
        

def get_karvand_by_skills(input_skill,karvands):
    karvand_list = []
    if len (karvands) == 0 :
        return karvand_list
    
    for karvand in karvands:
        skills  = karvand['skills']
        for skill in skills:
            karvand_skill =(skill['name']).lower()
            if input_skill == karvand_skill:
                karvand_list.append(karvand['full_name'])
            
    if len(karvand_list) != 0:
        karvand_list = list(set(karvand_list))
        
    return karvand_list
    
    
def print_data(karvand):
    
    skills = karvand['skills']
    skill_lines = []
    skill_no = 0
    if len(skills) != 0 :
        for skill in skills:
            skill_line =f'skill {skill_no + 1} =  name : {skill["name"]} - level : {skill["level"]} - score : {skill["score"]}'
            skill_lines.append(skill_line)
            skill_no += 1   
    education = karvand['education']
    degree = education['degree']
    field = education['field']
    details = ' | '.join(skill_lines)
    
    line = f'nid : {karvand["id"]} \nfull name : {karvand["full_name"]} \nemail : {karvand["email"]} \ncity : {karvand["city"]} \neducation : {field} - {degree}\nskills : {details}'
    return line

def add_karvand(karvands):
    karvand = {}
    karvand['id'] = get_last_id(karvands)
    karvand['full_name'] = input(f'Enter Karvand`s FullName :')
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
            
def search_karvand_by_id(karvands):   
    is_in_format = False
    while not is_in_format:
        try:
            user_input = int(input('Enter Id : '))
            is_in_format = True
            is_found = False
            for karvand in karvands:
                if karvand['id'] == user_input :
                    is_found = True
                    line =print_data(karvand)
                    print(line)
            if is_found == False:
                print(f'Thre is No Karvand With Id {user_input} in DataBase')    
            
                

        except:
            print('Please enter Id in digit format')

def search_karvand_by_skill(karvands):   

    user_input = input('Enter Skill : ').lower()
    skill_list = get_skill_list(karvands)
    if user_input not in skill_list:
        print(f'There is No Karvand With {user_input} Skill in Data')
        
    karvand_list = get_karvand_by_skills(user_input,karvands)
    if len(karvand_list) != 0:
            print('\n'.join(karvand_list))
        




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
        
    elif user_input == 2 :
        show_karvands(karvands)
    elif user_input == 3:
        search_karvand_by_id(karvands)
    elif user_input == 4:
        search_karvand_by_skill(karvands)
            