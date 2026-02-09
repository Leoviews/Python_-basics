name = "Angela"
new_list = [letter for letter in name]

numbers = [1,2,3]
new_numbers = [n+1 for n in numbers]

name ="Angela"
letters_list = [letter for letter in name]

range(1,5)
new_range = [n*2 for n in range(1,5)]
names= ["Alex","Beth","Caroline","Dave","Eleanor","Freddie"]
short_names =[name for name in names if len(name) <5]
uppercase = [name.upper() for name in names if len(name)>5]

import random
student_scores = { student:random.randint(1,100) for student in names}
passed_students ={student:score for (student,score) in student_scores.items() if score >=60 }
