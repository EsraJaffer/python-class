myfile = open('myfile.txt','w')

#create a file
print('Name:',myfile.name)

#printing file name
print('it is clossed',myfile.closed)

#checking mode
print('mode',myfile.mode)

# writeing to file
myfile.write('monday its going to be hectic\n')
myfile.write('monday motivation : dont stress')

#closing file
myfile.close()
print('is closed',myfile.close)

myfile=open('myfile.txt','a')
myfile.write('\nkeep going my child')
myfile.close()

#read from file
myfile=open('myfile.txt','r+')
text=myfile.read(100)
print('files content\n', text)