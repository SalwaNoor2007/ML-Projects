from bs4 import BeautifulSoup
import pandas as pd  # Excel/CSV mein convert karne ke liye

# 1. Humne HTML ke andar 3 e-commerce products add kar diye hain
fake_website_html = """
<html>
    <body>
        <h1 id="welcome-heading">Salwa's AI Automation Shop</h1>
        
        <!-- Product 1 -->
        <div class="product-card">
            <h2 class="product-title">HP Core i5 Laptop</h2>
            <p class="product-price">Rs. 85,000</p>
        </div>

        <!-- Product 2 -->
        <div class="product-card">
            <h2 class="product-title">Samsung Galaxy S23</h2>
            <p class="product-price">Rs. 195,000</p>
        </div>

        <!-- Product 3 -->
        <div class="product-card">
            <h2 class="product-title">Wireless Bluetooth Earbuds</h2>
            <p class="product-price">Rs. 4,500</p>
        </div>
    </body> 
</html>
"""

soup = BeautifulSoup(fake_website_html, "html.parser")

# Data store karne ke liye khali lists
all_titles = []
all_prices = []

# 2. Saare products ke main boxes ('product-card') ko ek sath dhoondna
products = soup.find_all("div", class_="product-card")

print("\n--- SCRAPING E-COMMERCE PRODUCTS ---")

# 3. For Loop ke zariye har product ka data bari bari nikalna
for product in products:
    title = product.find("h2", class_="product-title").text
    price = product.find("p", class_="product-price").text
    
    print(f"Product: {title} | Price: {price}")
    
    # Lists mein save karna
    all_titles.append(title)
    all_prices.append(price)

print("------------------------------------\n")

# 4. Pandas ka use kar ke Excel/CSV banana (Next Step)
# df = pd.DataFrame({"Name": all_titles, "Price": all_prices})
# df.to_csv("my_shop_products.csv", index=False) 