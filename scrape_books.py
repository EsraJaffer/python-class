from bs4 import BeautifulSoup   
with open("book.html") as html_file:
    content = html_file.read()
    #print(content)

soup = BeautifulSoup(content, 'html.parser')
book_cards = soup.find_all("div", class_="card")


for card in book_cards:
 title_tag = card.find("h5", class_="book-title")
 title = title_tag.text.strip() 
 author_tag = card.find("p", class_="book-author")
 author = author_tag.text.strip()
 price_tag = card.find("a")
 price_text = price_tag.text.strip() 

    
print(f"Book Title: {title}")
print(f"Author Name: {author}")
print(f"Price: {price_text}")
print("-" * 40)



 
