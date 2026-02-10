#cretae a file and write a list of hobbies to it
hobbies = open('hobbies.txt','w')
print ('Mode',hobbies.mode)

#writing to the file
hobbies.write('Reading\n')
hobbies.write('Traveling\n')
hobbies.write('Cooking\n')
hobbies.write('Hiking\n')
hobbies.write('Gardening\n')

hobbies=open('hobbies.txt','r')
content=hobbies.read()
print('Hobbies List:\n',content)
hobbies.close()