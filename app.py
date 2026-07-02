import os
import json

data ={}
bootkamp_dicts={}
bootkamp_dict ={}
bootkamp_dict['title'] ='karvand python'
bootkamp_dict['year'] = '2026'

bootkamp_dicts['bootcamp'] = bootkamp_dict

base_path = os.getcwd()
report_path= f'{base_path}/data/report.json'
json_path =f'{base_path}/data/karvands.json'
karvands = []



if not os.path.exists(f'{base_path}/data'):
    os.makedirs(f'{base_path}/data')
    
if not os.path.exists(json_path) or  os.path.getsize(json_path) == 0:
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
        return max(k["id"] for k in karvands) + 1

    
    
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

def get_city_list(karvands):
    city_list = []
    if len (karvands) == 0 :
        return city_list
    
    for karvand in karvands:
        city  = karvand['city'].lower()

        city_list.append(city)
            
    if len(city_list) != 0:
        city_list = list(set(city_list))
        
    return city_list

def get_unique_skill_list(karvands):
    skill_list = []
    if len (karvands) == 0 :
        return skill_list
    
    for karvand in karvands:
        skills  = karvand['skills']
        unique_skills = []
        for skill in skills:
            skill_list.append((skill['name']).lower())
        for all_skill in skill_list :
            count = sum(
                1
                for s in skill_list
                if s == all_skill
            )
            if count == 1:
                unique_skills.append(all_skill)

        
    return unique_skills

def get_avg_score(karvands):

    if len (karvands) == 0 :
        return 0
    count = 0
    scores=0
    for karvand in karvands:
        skills  = karvand['skills']
        for skill in skills:
            count +=1
            scores = scores + int((skill['score']))
        
    if count != 0 :    
        return scores/count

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
        

def edit_karvand(karvands):   
    is_in_format = False
    while not is_in_format:
        try:
            user_input = int(input('Enter Id : '))
            is_in_format = True
            is_found = False
            for karvand in karvands:
                if karvand['id'] == user_input :
                    is_want_to_edit= True
                    while is_want_to_edit:
                        
                        is_feat_name_correct = False
                        while not is_feat_name_correct:
                            feat_name= input('Please Enter The Feature That You Want Edit (Enter Exit IF You Dont Want To Edit) : ').lower()
                            new_skills = karvand['skills']
                            education = karvand['education']
                            if feat_name == 'exit':
                                is_want_to_edit = False
                                is_feat_name_correct = True
                                break;
                            
                            elif feat_name == 'full_name' or feat_name == 'full name'or feat_name == 'fullname':
                                is_feat_name_correct = True
                                full_name = input('Please Enter full name: ')
                                karvand['full_name'] = full_name
                            
                            
                            elif feat_name == 'email' :
                                is_feat_name_correct = True
                                email = input('Please Enter email: ')
                                karvand['email'] = email
                            
                            elif feat_name == 'city' :
                                is_feat_name_correct = True
                                city = input('Please Enter Field: ')
                                karvand['city'] = city
                            
                            elif feat_name == 'education' :
                                is_feat_name_correct = True
                                d_or_f_choice = input('Please Enter Which Part Of Education That You Want To Edit (Degree or Field)').lower()
                                if d_or_f_choice != 'field' and d_or_f_choice != 'degree':
                                    print('Please Enter Feature in Correct Format')
                                    continue

                                if d_or_f_choice == 'field':
                                    is_feat_name_correct = True
                                    field = input('Please Enter Field: ')
                                    education['field'] = field

                                    
                                elif d_or_f_choice == 'degree':
                                    is_feat_name_correct = True
                                    degree = input('Please Enter Degree: ')
                                    education['degree'] = degree                                   
                                    
                            elif feat_name == 'degree' :
                                
                                is_feat_name_correct = True
                                education = karvand['education']
                                degree = input('Please Enter Degree: ')
                                education['degree'] = degree
                                
                                pass
                            elif feat_name == 'field' :
                                    is_feat_name_correct = True
                                    field = input('Please Enter Field: ')
                                    education['field'] = field
                                    
                                    
                            elif feat_name == 'skills':
                                is_feat_name_correct = True
                                is_want_to_edit_skills = True
                                while is_want_to_edit_skills:
                                    is_need_to_add_skills= True
                                    while is_need_to_add_skills :
                                        new_skills = karvand['skills']
                                        input_need_to_add_skill =input('Do You Want Add Skill?(yes/no)').lower()
                                        if input_need_to_add_skill == 'no':
                                            is_need_to_add_skills = False
                                            break
                                        elif input_need_to_add_skill == 'yes':
                                            skill= {}
                                            skill['name'] = input(f'Enter Karvand`s Skill Name :')
                                            skill['level']= input(f'Enter Karvand`s Skill Level :')
                                            is_in_format_skill = False
                                            while not is_in_format_skill:
                                                try:
                                                    score =int(input(f'Enter Karvand`s Score :')) 
                                                    if score< 0 or score>100:
                                                        
                                                        print('Score Number Must be Between 0 to 100')
                                                        
                                                    else:
                                                        skill['score']= score
                                                        is_in_format_skill = True
                                                except:
                                                    print('Please enter score in digit format')  
                                            karvand['skills'].append(skill)  
                                    skill_name =input('Enter The Name Of Skill That You Want Edit(Enter Exit IF You Dont Want To Edit Skills) : ').lower()
                                    if skill_name == 'exit':
                                        is_want_to_edit_skills = False
                                        break
                                    is_skill_found = False
                                    
                                    for skill in karvand['skills']:
                                        if skill['name'].lower() == skill_name:
                                            is_skill_found = True
                                            break
                                    
                                    if not is_skill_found:
                                        print(f'There is no skill named {skill_name} for this karvand')
                                        break
                                    is_in_format_e_d_choice = False
                                    while not is_in_format_e_d_choice:
                                    
                                        e_d_choice = input('Do You Want Delete Skill Or Edit Skill? (1-Edit / 2-Delete) : ')
                                        if(e_d_choice == '1' or e_d_choice == '2') :
                                            is_in_format_e_d_choice = True
                                            is_deleted = False                                        
                                            new_skills = []
                                            for skill in karvand['skills']:
                                                if skill['name'].lower() == skill_name:
                                                    if e_d_choice == '2' :
                                                        is_deleted = True
                                                    else:
                                                        skill_feat = input('Please Enter The Skill Feature Name That You Want Edit : ').lower()
                                                        if skill_feat ==  'name':
                                                            skill_new_name = input('Please Enter The Skill Name : ').lower()
                                                            skill['name'] = skill_new_name
                                                        if skill_feat ==  'level':
                                                            skill_new_level = input('Please Enter The Skill level : ')
                                                            skill['level'] = skill_new_level
                                                        if skill_feat ==  'score':
                                                            
                                                            is_skill_in_format = False
                                                            while not is_skill_in_format:
                                                                try:
                                                                    skill_new_score =int(input(f'Please Enter The Skill Score : ')) 
                                                                    if skill_new_score< 0 or skill_new_score>100:
                                                                        
                                                                        print('Score Number Must be Between 0 to 100')
                                                                        
                                                                    else:
                                                                        skill['score']= skill_new_score
                                                                        is_skill_in_format = True
                                                                except:
                                                                    print('Please enter score in digit format')
                                                    if is_deleted != True:
                                                        new_skills.append(skill)
                                                else:
                                                    new_skills.append(skill)
                                    karvand['skills'] = new_skills
                            
                            
                            if is_feat_name_correct ==False:
                                print('Please Enter a Correct Format Of Feature : ')
                                
                        is_found = True
                    save_file()
            if is_found == False:
                print(f'Thre is No Karvand With Id {user_input} in DataBase') 
                

            
                

        except:
            print('Please enter Id in digit format')
        

def delete_karvand(karvands):
    is_in_format = False
    while not is_in_format:
        try:
            user_input = int(input('Enter The User Id To Delete User : '))
            is_in_format =True
            

            is_found =False
            for karvand in karvands:
                if user_input == karvand['id']:
                    
                    karvands.remove(karvand)
            
                    is_found = True


            if not is_found:
                print(f'There is No Karvand With {user_input}')
            else:
                save_file()
                print('Delete Succesfully')

        except:
            print ('Enter NUmber In Correct Format')

def generate_report(karvands):
    karvand_count = len(karvands)
    skills = get_skill_list(karvands)
    skill_count = len(skills)
    cities = get_city_list(karvands)
    cities_line = ' - '.join(cities)
    avg = get_avg_score(karvands)
    unique_skills = get_unique_skill_list(karvands)
    unique_skills_line = ' - '.join(unique_skills)
    data = {
            'total_karvands' : karvand_count,
            'total_skills' :skill_count,
            'average_skill_score' : avg,
            'cities' :cities,
            'unique_skills' : unique_skills,

            
                }

    with open(report_path , 'w')as file:

        json.dump( data ,
        file,
        indent=4,
        ensure_ascii=False)
    print (f'total_karvands : {karvand_count}\ntotal_skills : {skill_count}\naverage_skill_score : {avg}\ncities : {cities_line}\nunique_skills : {unique_skills_line}')


while True:
    is_in_format = False
    karvands = get_ready_file()
    while not is_in_format:
        try:
            user_input = int(input(msg) )

            if user_input  in range(1,8):
                is_in_format =True
            else:
                print ('Enter NUmber Between 1 To 7 ')
        except:
            print ('Enter NUmber In Correct Format')

            
    if user_input == 1 :
        add_karvand(karvands)
        
    elif user_input == 2 :
        show_karvands(karvands)
    elif user_input == 3:
        search_karvand_by_id(karvands)
    elif user_input == 4:
        search_karvand_by_skill(karvands)
            
    elif user_input == 5:
        edit_karvand(karvands)
    elif user_input == 6:
        delete_karvand(karvands)
    elif user_input == 7:
        generate_report(karvands)