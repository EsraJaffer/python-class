from bs4 import BeautifulSoup

with open("home.html") as html_file:
    content = html_file.read()

#print (content)

spoup = BeautifulSoup(content, 'html.parser')   
#print (spoup.prettify())

tags = spoup.find_all('h1')
heading = spoup.find_all('h5')
h5_content = spoup.find('h5').content
#print (tags)
#print(heading)
#print(h5_text)

#for hading in heading:
    #print(heading.text) 

course_card = spoup.find_all('div', class_='card')
for course in course_card:
    course_name = course.h5.text
    course_price = course.a.text.split()[-1]
    print(f'{course_name} costs:   {course_price}')
    