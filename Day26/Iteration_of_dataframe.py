student_dict = {
    "student": ["Angela","James","Lily"],
    "score":[56,76,98]
}
#looping through dictionary
for (key,value) in student_dict.items():
    # print(key)
    pass
    # print(value)

import pandas
student_data_frame = pandas.DataFrame(student_dict)
# print(student_data_frame)


#looping through data frame
# for(key,value) in student_data_frame.items():
#     print(key)
#     print(value)


for (index,row) in student_data_frame.iterrows():
    print(index)
    print(row)
    print(row.student)
    print(row.score)
    if row.student == "Angela":
        print(row.score)
