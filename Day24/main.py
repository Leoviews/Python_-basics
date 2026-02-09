# file = open("my_file.txt")
# contents = file.read()
# print(contents)
# file.close()

# with open("my_file.txt")as file:
#     contents = file.read()
#     print(contents)         # no need to use file.close() here
#
# # with open("my_file.txt",mode ="w")as file:  # deletes the text before it had
# #     file.write("New TXT")
#
# with open("my_file.txt", mode="a")as file:
#      file.write("\nNEW TXT")
#
# with open("new_file.txt",mode="w")as file:
#      file.write("Newtxt")
with open("/Users/ASUS/Desktop/my_file.txt", )as file:
    contents = file.read()
    print(contents)

with open("../../Desktop/my_file.txt") as file:
    contents = file.read()
    print(contents)