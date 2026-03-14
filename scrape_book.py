import requests
from bs4 import BeautifulSoup

def scrape_books(num_page=1):
    book_data = []
    for i in range(1, num_page+1):
        # ini url template nya karena setiap ganti page berubah angkanya aja 
        url = f"https://books.toscrape.com/catalogue/page-{i}.html"

        # ini untuk mendapatkan data dari url
        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        # list berisi banyak buku. 
        product_pods = soup.find_all("article", class_="product_pod")

        # looping untuk mengambil semuanya  
        for product_pod in product_pods:
            book_data.append(
                {
                'book_title':product_pod.find("h3").a['title'],
                'book_price':product_pod.find("p", class_="price_color").text,
                # angka satu menunjukkan kita ambil elemen kedua 
                'book_rating':product_pod.find("p", class_="star-rating")["class"][1],
                # strip digunakan untuk menghilangkan spasi di awal dan akhir string
                'book_availability':product_pod.find("p", class_="instock").text.strip()
            }
            )
    return book_data

# ini untuk testing aja , tadi udah jalan sih 
# books = scrape_books()
# for i,item in enumerate(books, start=1):
#     print(f"{i}. {item}")