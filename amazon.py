from bs4 import BeautifulSoup

# Hum ne internet ke bajaye khud hi code ke andar ek dummy HTML page bana diya
fake_website_html = """
<html>
    <body>
        <h1 id="welcome-heading">Welcome to Salwa's AI Automation World!</h1>
        <p class="description">Yeh e-commerce automation ki pehli kamyabi hai.</p>
    </body>
</html>
"""

# BeautifulSoup ko apna banaya hua page dena
soup = BeautifulSoup(fake_website_html, "html.parser")

# Heading text dhoondna (id="welcome-heading")
heading = soup.find(class_="description").text

print("\n--- SALWA! BINA INTERNET KE SUCCESSFUL SCRAPING ---")
print(f"Python Se Nikla Text: {heading}")
print("---------------------------------------------------\n") 