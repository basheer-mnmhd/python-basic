#1,write a program to create a file named data.txt and write the text "hello file handling" into it.
file=open("data.txt","w")
file.write("hello file handling.\n")
file.close()

#2.write a program to read the contents of the file data.txt and display it on the screen.
file=open("data.txt","r")
content= file.read()
print(content)
file.close()

#3.write a program to append the text "python is awesome" to an existing file.
file=open("data.txt","a")
file.write("python is awesome.\n")
file.close()

