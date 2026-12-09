f = open("data.txt", "w")
f.write("Hello Python\nWelcome to File Handling")
f.close()
f = open("data.txt", "r")
print(f.read())
f.close()


f = open("data.txt", "w")
f.write("Hello Python")
f.close()


f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

f = open("data.txt", "a")
f.write("\nWelcome to Python")
f.close()

# f = open("image.jpg", "rb")
# data = f.read()
# print(data)
# f.close()

f = open("data.txt", "r+")
print(f.read())
f.write("\nHello")
f.close()