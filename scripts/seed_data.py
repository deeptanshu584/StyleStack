"""
Run this once to seed 100 mock products into the database.
    python scripts/seed_data.py
"""
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.models.database import SessionLocal, engine
from app.models.models import Base, Product

Base.metadata.create_all(bind=engine)

PRODUCTS = [
    # T-Shirts
    {"name": "Classic Cotton Crew Tee", "brand": "H&M", "category": "tshirt", "sub_category": "Men", "price": 599, "discount_percent": 10, "sizes": ["S","M","L","XL"], "colors": ["white","black","navy"], "tags": ["casual","cotton","everyday"], "rating": 4.2},
    {"name": "Graphic Print Oversized Tee", "brand": "Bewakoof", "category": "tshirt", "sub_category": "Men", "price": 499, "discount_percent": 20, "sizes": ["S","M","L","XL","XXL"], "colors": ["grey","black"], "tags": ["casual","graphic","oversized"], "rating": 4.0},
    {"name": "Polo Collar Slim Fit Tee", "brand": "US Polo", "category": "tshirt", "sub_category": "Men", "price": 899, "discount_percent": 15, "sizes": ["S","M","L","XL"], "colors": ["blue","green","white"], "tags": ["smart casual","polo","slim"], "rating": 4.5},
    {"name": "Striped Round Neck Tee", "brand": "Roadster", "category": "tshirt", "sub_category": "Men", "price": 449, "discount_percent": 5, "sizes": ["M","L","XL"], "colors": ["red","blue"], "tags": ["casual","striped","cotton"], "rating": 3.9},
    {"name": "V-Neck Drop Shoulder Tee", "brand": "HRX", "category": "tshirt", "sub_category": "Women", "price": 549, "discount_percent": 0, "sizes": ["XS","S","M","L"], "colors": ["pink","lilac","white"], "tags": ["casual","drop shoulder","soft"], "rating": 4.3},

    # Kurtas
    {"name": "Floral Anarkali Kurta", "brand": "Biba", "category": "kurta", "sub_category": "Women", "price": 1299, "discount_percent": 20, "sizes": ["XS","S","M","L","XL"], "colors": ["pink","yellow"], "tags": ["ethnic","floral","festive"], "rating": 4.6},
    {"name": "Men's Mandarin Collar Kurta", "brand": "Manyavar", "category": "kurta", "sub_category": "Men", "price": 1799, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["white","cream","blue"], "tags": ["ethnic","formal","wedding"], "rating": 4.7},
    {"name": "Cotton A-Line Printed Kurta", "brand": "Global Desi", "category": "kurta", "sub_category": "Women", "price": 999, "discount_percent": 30, "sizes": ["S","M","L","XL"], "colors": ["teal","orange"], "tags": ["ethnic","cotton","casual","printed"], "rating": 4.1},
    {"name": "Straight Cut Plain Kurta", "brand": "W", "category": "kurta", "sub_category": "Women", "price": 849, "discount_percent": 0, "sizes": ["XS","S","M","L"], "colors": ["navy","maroon","black"], "tags": ["ethnic","office","daily"], "rating": 4.4},
    {"name": "Embroidered Festive Kurta", "brand": "Libas", "category": "kurta", "sub_category": "Women", "price": 1599, "discount_percent": 25, "sizes": ["S","M","L","XL"], "colors": ["red","green"], "tags": ["ethnic","festive","embroidered"], "rating": 4.8},

    # Jeans
    {"name": "Slim Fit Dark Wash Jeans", "brand": "Levis", "category": "jeans", "sub_category": "Men", "price": 2499, "discount_percent": 20, "sizes": ["28","30","32","34","36"], "colors": ["dark blue","black"], "tags": ["casual","slim","denim"], "rating": 4.5},
    {"name": "High Waist Boyfriend Jeans", "brand": "Zara", "category": "jeans", "sub_category": "Women", "price": 2799, "discount_percent": 15, "sizes": ["26","28","30","32"], "colors": ["light blue","white"], "tags": ["casual","boyfriend","trendy"], "rating": 4.4},
    {"name": "Ripped Skinny Jeans", "brand": "Spykar", "category": "jeans", "sub_category": "Men", "price": 1599, "discount_percent": 30, "sizes": ["28","30","32","34"], "colors": ["blue","grey"], "tags": ["casual","ripped","skinny","trendy"], "rating": 3.8},
    {"name": "Straight Fit Mid-Rise Jeans", "brand": "Pepe Jeans", "category": "jeans", "sub_category": "Men", "price": 1999, "discount_percent": 10, "sizes": ["30","32","34","36","38"], "colors": ["navy","dark blue"], "tags": ["casual","straight","classic"], "rating": 4.2},
    {"name": "Flared Denim Jeans", "brand": "Forever 21", "category": "jeans", "sub_category": "Women", "price": 1299, "discount_percent": 20, "sizes": ["26","28","30"], "colors": ["light blue","black"], "tags": ["trendy","flared","retro"], "rating": 4.0},

    # Dresses
    {"name": "Floral Wrap Midi Dress", "brand": "Zara", "category": "dress", "sub_category": "Women", "price": 2499, "discount_percent": 10, "sizes": ["XS","S","M","L"], "colors": ["floral","pink"], "tags": ["western","party","midi","floral"], "rating": 4.6},
    {"name": "Bodycon Mini Dress", "brand": "Forever 21", "category": "dress", "sub_category": "Women", "price": 1299, "discount_percent": 20, "sizes": ["XS","S","M"], "colors": ["black","red","white"], "tags": ["western","party","mini","bodycon"], "rating": 4.1},
    {"name": "Casual Shirt Dress", "brand": "H&M", "category": "dress", "sub_category": "Women", "price": 1799, "discount_percent": 15, "sizes": ["S","M","L","XL"], "colors": ["white","blue","beige"], "tags": ["casual","shirt dress","everyday"], "rating": 4.3},
    {"name": "Maxi Boho Dress", "brand": "Global Desi", "category": "dress", "sub_category": "Women", "price": 1599, "discount_percent": 25, "sizes": ["S","M","L"], "colors": ["orange","yellow","teal"], "tags": ["boho","ethnic fusion","maxi","casual"], "rating": 4.5},
    {"name": "Office Sheath Dress", "brand": "Van Heusen", "category": "dress", "sub_category": "Women", "price": 2199, "discount_percent": 0, "sizes": ["XS","S","M","L","XL"], "colors": ["navy","black","grey"], "tags": ["formal","office","sheath"], "rating": 4.4},

    # Trousers
    {"name": "Slim Fit Chinos", "brand": "Van Heusen", "category": "trouser", "sub_category": "Men", "price": 1499, "discount_percent": 20, "sizes": ["28","30","32","34","36"], "colors": ["khaki","navy","olive"], "tags": ["smart casual","chinos","slim"], "rating": 4.3},
    {"name": "High Waist Wide Leg Trousers", "brand": "Zara", "category": "trouser", "sub_category": "Women", "price": 1999, "discount_percent": 15, "sizes": ["26","28","30","32"], "colors": ["beige","black","white"], "tags": ["trendy","wide leg","office"], "rating": 4.5},
    {"name": "Formal Flat Front Trousers", "brand": "Arrow", "category": "trouser", "sub_category": "Men", "price": 1799, "discount_percent": 10, "sizes": ["30","32","34","36","38"], "colors": ["black","grey","navy"], "tags": ["formal","office","flat front"], "rating": 4.2},
    {"name": "Jogger Track Pants", "brand": "HRX", "category": "trouser", "sub_category": "Men", "price": 799, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["black","grey","navy"], "tags": ["sporty","casual","jogger","cotton"], "rating": 4.0},
    {"name": "Palazzos", "brand": "Biba", "category": "trouser", "sub_category": "Women", "price": 699, "discount_percent": 30, "sizes": ["S","M","L","XL"], "colors": ["maroon","green","yellow"], "tags": ["ethnic","palazzo","casual"], "rating": 4.1},

    # Jackets
    {"name": "Quilted Puffer Jacket", "brand": "H&M", "category": "jacket", "sub_category": "Men", "price": 2999, "discount_percent": 20, "sizes": ["S","M","L","XL"], "colors": ["black","navy","olive"], "tags": ["winter","casual","puffer"], "rating": 4.4},
    {"name": "Denim Jacket", "brand": "Levis", "category": "jacket", "sub_category": "Unisex", "price": 3499, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["light blue","dark blue","black"], "tags": ["casual","denim","classic"], "rating": 4.7},
    {"name": "Bomber Jacket", "brand": "Roadster", "category": "jacket", "sub_category": "Men", "price": 1999, "discount_percent": 25, "sizes": ["S","M","L","XL"], "colors": ["olive","black","maroon"], "tags": ["casual","bomber","trendy"], "rating": 4.2},
    {"name": "Blazer Slim Fit", "brand": "Peter England", "category": "jacket", "sub_category": "Men", "price": 3999, "discount_percent": 15, "sizes": ["38","40","42","44","46"], "colors": ["navy","black","grey"], "tags": ["formal","office","slim","blazer"], "rating": 4.5},
    {"name": "Windbreaker Jacket", "brand": "Decathlon", "category": "jacket", "sub_category": "Unisex", "price": 1599, "discount_percent": 5, "sizes": ["S","M","L","XL","XXL"], "colors": ["yellow","blue","orange"], "tags": ["sporty","outdoor","waterproof"], "rating": 4.3},

    # Footwear
    {"name": "White Canvas Sneakers", "brand": "Puma", "category": "footwear", "sub_category": "Unisex", "price": 2499, "discount_percent": 15, "sizes": ["6","7","8","9","10","11"], "colors": ["white"], "tags": ["casual","sneakers","everyday"], "rating": 4.5},
    {"name": "Running Shoes", "brand": "Adidas", "category": "footwear", "sub_category": "Men", "price": 4999, "discount_percent": 20, "sizes": ["7","8","9","10","11"], "colors": ["black","blue","grey"], "tags": ["sporty","running","gym"], "rating": 4.6},
    {"name": "Kitten Heel Sandals", "brand": "Catwalk", "category": "footwear", "sub_category": "Women", "price": 1299, "discount_percent": 30, "sizes": ["4","5","6","7","8"], "colors": ["nude","black","gold"], "tags": ["formal","party","heels"], "rating": 4.1},
    {"name": "Kolhapuri Flats", "brand": "Jaypore", "category": "footwear", "sub_category": "Women", "price": 899, "discount_percent": 0, "sizes": ["4","5","6","7","8","9"], "colors": ["brown","tan"], "tags": ["ethnic","casual","flats"], "rating": 4.4},
    {"name": "Oxford Derby Shoes", "brand": "Red Chief", "category": "footwear", "sub_category": "Men", "price": 3499, "discount_percent": 10, "sizes": ["7","8","9","10","11"], "colors": ["brown","black"], "tags": ["formal","leather","office"], "rating": 4.3},

    # Bags
    {"name": "Canvas Tote Bag", "brand": "DailyObjects", "category": "bag", "sub_category": "Unisex", "price": 799, "discount_percent": 0, "sizes": ["One Size"], "colors": ["beige","black","olive"], "tags": ["casual","tote","canvas","everyday"], "rating": 4.2},
    {"name": "Leather Crossbody Bag", "brand": "Hidesign", "category": "bag", "sub_category": "Women", "price": 3999, "discount_percent": 15, "sizes": ["One Size"], "colors": ["brown","black","tan"], "tags": ["leather","crossbody","classic"], "rating": 4.7},
    {"name": "Laptop Backpack", "brand": "Skybags", "category": "bag", "sub_category": "Unisex", "price": 1799, "discount_percent": 20, "sizes": ["One Size"], "colors": ["black","grey","navy"], "tags": ["casual","laptop","backpack","college"], "rating": 4.3},
    {"name": "Mini Sling Bag", "brand": "Zara", "category": "bag", "sub_category": "Women", "price": 1499, "discount_percent": 10, "sizes": ["One Size"], "colors": ["black","red","pink"], "tags": ["trendy","sling","party","mini"], "rating": 4.0},
    {"name": "Gym Duffle Bag", "brand": "Puma", "category": "bag", "sub_category": "Unisex", "price": 1299, "discount_percent": 25, "sizes": ["One Size"], "colors": ["black","grey"], "tags": ["sporty","gym","duffle"], "rating": 4.4},

    # Accessories
    {"name": "Aviator Sunglasses", "brand": "Ray-Ban", "category": "accessories", "sub_category": "Unisex", "price": 5999, "discount_percent": 10, "sizes": ["One Size"], "colors": ["gold","silver","black"], "tags": ["casual","sunglasses","classic"], "rating": 4.8},
    {"name": "Analog Watch", "brand": "Fastrack", "category": "accessories", "sub_category": "Men", "price": 2499, "discount_percent": 20, "sizes": ["One Size"], "colors": ["black","blue"], "tags": ["casual","watch","everyday"], "rating": 4.4},
    {"name": "Ethnic Jhumka Earrings", "brand": "Zaveri Pearls", "category": "accessories", "sub_category": "Women", "price": 499, "discount_percent": 10, "sizes": ["One Size"], "colors": ["gold","silver"], "tags": ["ethnic","earrings","festive"], "rating": 4.3},
    {"name": "Leather Wallet", "brand": "Wildcraft", "category": "accessories", "sub_category": "Men", "price": 899, "discount_percent": 5, "sizes": ["One Size"], "colors": ["brown","black"], "tags": ["casual","wallet","leather"], "rating": 4.2},
    {"name": "Silk Scarf", "brand": "Hermes Inspired", "category": "accessories", "sub_category": "Women", "price": 1199, "discount_percent": 15, "sizes": ["One Size"], "colors": ["multicolor","blue","pink"], "tags": ["casual","scarf","silk","trendy"], "rating": 4.1},

    # Tops
    {"name": "Ruched Puff Sleeve Top", "brand": "Zara", "category": "top", "sub_category": "Women", "price": 1499, "discount_percent": 20, "sizes": ["XS","S","M","L"], "colors": ["white","pink","sage green"], "tags": ["western","trendy","party","puff sleeve"], "rating": 4.5},
    {"name": "Off-Shoulder Crop Top", "brand": "Forever 21", "category": "top", "sub_category": "Women", "price": 799, "discount_percent": 10, "sizes": ["XS","S","M"], "colors": ["black","white","yellow"], "tags": ["western","trendy","crop","party"], "rating": 4.0},
    {"name": "Linen Button-Down Shirt", "brand": "H&M", "category": "top", "sub_category": "Men", "price": 1299, "discount_percent": 0, "sizes": ["S","M","L","XL","XXL"], "colors": ["white","beige","light blue"], "tags": ["casual","linen","shirt","summer"], "rating": 4.4},
    {"name": "Boxy Oversized Sweatshirt", "brand": "Bewakoof", "category": "top", "sub_category": "Unisex", "price": 699, "discount_percent": 15, "sizes": ["S","M","L","XL"], "colors": ["grey","navy","black"], "tags": ["casual","oversized","sweatshirt","winter"], "rating": 4.1},
    {"name": "Floral Chiffon Blouse", "brand": "W", "category": "top", "sub_category": "Women", "price": 999, "discount_percent": 25, "sizes": ["XS","S","M","L","XL"], "colors": ["pink","teal","yellow"], "tags": ["ethnic fusion","floral","office","casual"], "rating": 4.3},

    # Shorts
    {"name": "Denim Cut-Off Shorts", "brand": "Levis", "category": "shorts", "sub_category": "Women", "price": 1299, "discount_percent": 10, "sizes": ["26","28","30"], "colors": ["light blue","dark blue"], "tags": ["casual","denim","summer"], "rating": 4.2},
    {"name": "Cargo Shorts", "brand": "Roadster", "category": "shorts", "sub_category": "Men", "price": 999, "discount_percent": 20, "sizes": ["28","30","32","34","36"], "colors": ["olive","khaki","black"], "tags": ["casual","cargo","summer","outdoor"], "rating": 4.0},
    {"name": "Gym Running Shorts", "brand": "Nike", "category": "shorts", "sub_category": "Men", "price": 1499, "discount_percent": 0, "sizes": ["S","M","L","XL"], "colors": ["black","grey","blue"], "tags": ["sporty","gym","running","dry-fit"], "rating": 4.6},
    {"name": "Floral Printed Shorts", "brand": "H&M", "category": "shorts", "sub_category": "Women", "price": 799, "discount_percent": 15, "sizes": ["XS","S","M","L"], "colors": ["pink","white","yellow"], "tags": ["casual","floral","summer","beach"], "rating": 4.1},
    {"name": "Chino Shorts", "brand": "Jack & Jones", "category": "shorts", "sub_category": "Men", "price": 1199, "discount_percent": 10, "sizes": ["28","30","32","34"], "colors": ["beige","navy","khaki"], "tags": ["smart casual","chino","summer"], "rating": 4.3},

    # Sarees
    {"name": "Banarasi Silk Saree", "brand": "Taneira", "category": "saree", "sub_category": "Women", "price": 8999, "discount_percent": 5, "sizes": ["Free Size"], "colors": ["red","gold","maroon"], "tags": ["ethnic","wedding","silk","traditional"], "rating": 4.9},
    {"name": "Cotton Linen Casual Saree", "brand": "Fabindia", "category": "saree", "sub_category": "Women", "price": 2499, "discount_percent": 10, "sizes": ["Free Size"], "colors": ["beige","white","light blue"], "tags": ["ethnic","casual","cotton","daily"], "rating": 4.5},
    {"name": "Chiffon Printed Saree", "brand": "Satya Paul", "category": "saree", "sub_category": "Women", "price": 4999, "discount_percent": 15, "sizes": ["Free Size"], "colors": ["teal","pink","purple"], "tags": ["ethnic","party","printed","chiffon"], "rating": 4.6},
    {"name": "Georgette Embroidered Saree", "brand": "Biba", "category": "saree", "sub_category": "Women", "price": 3799, "discount_percent": 20, "sizes": ["Free Size"], "colors": ["navy","maroon","green"], "tags": ["ethnic","embroidered","festive","georgette"], "rating": 4.7},

    # Sportswear
    {"name": "Compression Leggings", "brand": "Nike", "category": "sportswear", "sub_category": "Women", "price": 2499, "discount_percent": 10, "sizes": ["XS","S","M","L","XL"], "colors": ["black","navy","grey"], "tags": ["sporty","gym","yoga","leggings"], "rating": 4.7},
    {"name": "Sports Bra Medium Support", "brand": "Adidas", "category": "sportswear", "sub_category": "Women", "price": 1799, "discount_percent": 15, "sizes": ["XS","S","M","L","XL"], "colors": ["black","pink","teal"], "tags": ["sporty","gym","sports bra"], "rating": 4.5},
    {"name": "Track Suit Set", "brand": "Puma", "category": "sportswear", "sub_category": "Men", "price": 3499, "discount_percent": 20, "sizes": ["S","M","L","XL","XXL"], "colors": ["black","navy","grey"], "tags": ["sporty","tracksuit","winter","gym"], "rating": 4.4},
    {"name": "Yoga Pants", "brand": "Decathlon", "category": "sportswear", "sub_category": "Women", "price": 999, "discount_percent": 0, "sizes": ["XS","S","M","L","XL"], "colors": ["black","grey","purple"], "tags": ["sporty","yoga","casual","comfortable"], "rating": 4.6},
    {"name": "Cricket Jersey", "brand": "Nike", "category": "sportswear", "sub_category": "Men", "price": 1299, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["blue","white"], "tags": ["sporty","cricket","jersey"], "rating": 4.3},

    # Ethnic Men
    {"name": "Bandhgala Suit Set", "brand": "Manyavar", "category": "ethnic_men", "sub_category": "Men", "price": 6999, "discount_percent": 10, "sizes": ["38","40","42","44","46"], "colors": ["navy","maroon","black"], "tags": ["ethnic","wedding","formal","bandhgala"], "rating": 4.8},
    {"name": "Nehru Jacket", "brand": "Fabindia", "category": "ethnic_men", "sub_category": "Men", "price": 2499, "discount_percent": 15, "sizes": ["S","M","L","XL","XXL"], "colors": ["teal","maroon","olive"], "tags": ["ethnic","casual","nehru jacket","festive"], "rating": 4.5},
    {"name": "Dhoti Kurta Set", "brand": "Manyavar", "category": "ethnic_men", "sub_category": "Men", "price": 3999, "discount_percent": 5, "sizes": ["S","M","L","XL"], "colors": ["white","cream","off-white"], "tags": ["ethnic","wedding","dhoti","traditional"], "rating": 4.6},

    # Lingerie/Innerwear
    {"name": "Cotton Comfort Briefs Pack of 3", "brand": "Jockey", "category": "innerwear", "sub_category": "Men", "price": 599, "discount_percent": 0, "sizes": ["S","M","L","XL","XXL"], "colors": ["black","white","grey"], "tags": ["innerwear","cotton","everyday"], "rating": 4.5},
    {"name": "T-shirt Bra Padded", "brand": "Zivame", "category": "innerwear", "sub_category": "Women", "price": 699, "discount_percent": 20, "sizes": ["32B","34B","36B","34C","36C"], "colors": ["nude","black","white"], "tags": ["innerwear","padded","everyday"], "rating": 4.4},
    {"name": "Thermal Inner Wear Set", "brand": "Lux Cottswool", "category": "innerwear", "sub_category": "Unisex", "price": 499, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["white","grey"], "tags": ["innerwear","thermal","winter"], "rating": 4.2},

    # Kids
    {"name": "Dino Print Kids Tee", "brand": "H&M Kids", "category": "kids", "sub_category": "Boys", "price": 399, "discount_percent": 20, "sizes": ["2-3Y","4-5Y","6-7Y","8-9Y","10-11Y"], "colors": ["blue","green","orange"], "tags": ["kids","casual","printed","boys"], "rating": 4.3},
    {"name": "Frock Dress with Bow", "brand": "H&M Kids", "category": "kids", "sub_category": "Girls", "price": 599, "discount_percent": 15, "sizes": ["2-3Y","4-5Y","6-7Y","8-9Y"], "colors": ["pink","yellow","white"], "tags": ["kids","casual","girls","frock"], "rating": 4.5},
    {"name": "Kids Jogger Pants", "brand": "Puma Kids", "category": "kids", "sub_category": "Unisex", "price": 699, "discount_percent": 10, "sizes": ["4-5Y","6-7Y","8-9Y","10-11Y","12-13Y"], "colors": ["black","grey","navy"], "tags": ["kids","sporty","jogger"], "rating": 4.2},

    # Formal Shirts
    {"name": "Slim Fit Check Formal Shirt", "brand": "Van Heusen", "category": "formalshirt", "sub_category": "Men", "price": 1299, "discount_percent": 20, "sizes": ["38","40","42","44"], "colors": ["blue","grey"], "tags": ["formal","office","slim","check"], "rating": 4.3},
    {"name": "Plain Solid Formal Shirt", "brand": "Arrow", "category": "formalshirt", "sub_category": "Men", "price": 1099, "discount_percent": 10, "sizes": ["38","40","42","44","46"], "colors": ["white","light blue","pink"], "tags": ["formal","office","solid","classic"], "rating": 4.4},
    {"name": "Printed Casual Shirt", "brand": "Jack & Jones", "category": "formalshirt", "sub_category": "Men", "price": 999, "discount_percent": 15, "sizes": ["S","M","L","XL"], "colors": ["multicolor","blue","green"], "tags": ["casual","printed","shirt","summer"], "rating": 4.1},
    {"name": "Women's Formal Shirt Tie-Up", "brand": "Zara", "category": "formalshirt", "sub_category": "Women", "price": 1599, "discount_percent": 10, "sizes": ["XS","S","M","L"], "colors": ["white","black","red"], "tags": ["formal","office","trendy","tie-up"], "rating": 4.5},

    # Swimwear
    {"name": "Bikini Set Floral", "brand": "H&M", "category": "swimwear", "sub_category": "Women", "price": 1999, "discount_percent": 0, "sizes": ["XS","S","M","L"], "colors": ["floral","blue","yellow"], "tags": ["swimwear","beach","holiday","floral"], "rating": 4.3},
    {"name": "Men's Swim Shorts", "brand": "Puma", "category": "swimwear", "sub_category": "Men", "price": 1299, "discount_percent": 15, "sizes": ["S","M","L","XL"], "colors": ["blue","orange","black"], "tags": ["swimwear","beach","sporty"], "rating": 4.2},

    # Loungewear
    {"name": "Satin Pyjama Set", "brand": "Clovia", "category": "loungewear", "sub_category": "Women", "price": 1299, "discount_percent": 20, "sizes": ["XS","S","M","L","XL"], "colors": ["pink","purple","navy"], "tags": ["loungewear","sleepwear","comfortable","satin"], "rating": 4.6},
    {"name": "Cotton Pajama Set Men", "brand": "Jockey", "category": "loungewear", "sub_category": "Men", "price": 899, "discount_percent": 10, "sizes": ["S","M","L","XL","XXL"], "colors": ["grey","navy","checks"], "tags": ["loungewear","sleepwear","cotton","comfortable"], "rating": 4.5},
    {"name": "Hoodie Lounge Set", "brand": "H&M", "category": "loungewear", "sub_category": "Unisex", "price": 1799, "discount_percent": 25, "sizes": ["S","M","L","XL"], "colors": ["grey","black","green"], "tags": ["loungewear","hoodie","casual","winter"], "rating": 4.4},
]

# Pad to 100 by duplicating with minor variations
import copy, random
random.seed(42)
while len(PRODUCTS) < 100:
    base = copy.deepcopy(random.choice(PRODUCTS))
    base["name"] = base["name"] + " (Variant)"
    base["price"] = round(base["price"] * random.uniform(0.8, 1.3))
    base["discount_percent"] = random.choice([0, 5, 10, 15, 20, 25, 30])
    base["rating"] = round(random.uniform(3.5, 5.0), 1)
    PRODUCTS.append(base)


def seed():
    db = SessionLocal()
    if db.query(Product).count() > 0:
        print("Database already seeded. Skipping.")
        db.close()
        return

    for p in PRODUCTS:
        product = Product(**p)
        db.add(product)
    db.commit()
    db.close()
    print(f"✅ Seeded {len(PRODUCTS)} products successfully.")


if __name__ == "__main__":
    seed()
