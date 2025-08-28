from pprint import pprint

import re

import csv
with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

for i in contacts_list[1::]:
    name = i[0:3:]
    name = ' '.join(name)
    name = name.strip().split()
    for id, j in enumerate(name):
        i[id] = j

del_list = []
for id, p_1 in enumerate(range(1, len(contacts_list))):
    for p_2 in (range(id + 2, len(contacts_list))):
        
        if (contacts_list[p_1][0] == contacts_list[p_2][0] and 
            contacts_list[p_1][1] == contacts_list[p_2][1] and 
            (contacts_list[p_1][2] == contacts_list[p_2][2] or 
            contacts_list[p_1][2] == '' or contacts_list[p_2][2] == '')):

            for id_data, data in enumerate(contacts_list[p_1]):
                if (str(data) != str(contacts_list[p_2][id_data]) and 
                    str(contacts_list[p_2][id_data]) != ''.strip()):
                    
                    contacts_list[p_1][id_data] = str(contacts_list[p_1][id_data] + contacts_list[p_2][id_data]).strip()
            del_list.append(p_2)
            
for i in del_list[::-1]:
    del contacts_list[i]
    
pattern_1 = r'(\+7|8)\s*?\(?(\d{3})\)?[\s*|-]?(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})'

pattern_sub_1 = r'+7(\2)\3-\4-\5'

pattern_2 = r'\s*\(?доб.\s*?(\d{4})\)?'

pattern_sub_2 = r' доб.\1'

for i in contacts_list:
    i[5] = re.sub(pattern_1, pattern_sub_1, i[5])
    i[5] = re.sub(pattern_2, pattern_sub_2, i[5])

with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(contacts_list)