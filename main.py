import heapq

# -------------------------
# Product Class
# -------------------------
class Product:
    def __init__(self, pid, name, category, rating):
        self.pid = pid
        self.name = name
        self.category = category
        self.rating = rating

# -------------------------
# User Class
# -------------------------
class User:
    def __init__(self, uid):
        self.uid = uid
        self.purchase_history = []
        self.search_history = []
        self.cart_items = []

# -------------------------
# Sample Products
# -------------------------
products = {
    1: Product(1, "Gaming Laptop", "Electronics", 4.8),
    2: Product(2, "Wireless Mouse", "Electronics", 4.5),
    3: Product(3, "Mechanical Keyboard", "Electronics", 4.7),
    4: Product(4, "Running Shoes", "Fashion", 4.4),
    5: Product(5, "Sports T-Shirt", "Fashion", 4.2),
    6: Product(6, "Smartphone", "Electronics", 4.9),
    7: Product(7, "Headphones", "Electronics", 4.6),
    8: Product(8, "Backpack", "Fashion", 4.3),
    9: Product(9, "Coffee Maker", "Home", 4.5),
    10: Product(10, "Office Chair", "Home", 4.7)
}

# -------------------------
# User Data
# -------------------------
user = User(101)

user.purchase_history = [1, 2]
user.search_history = ["Keyboard", "Laptop"]
user.cart_items = [3]

# -------------------------
# Recommendation Logic
# -------------------------
def recommend_products(user, products, top_n=5):

    category_scores = {}

    purchased_categories = set()

    for pid in user.purchase_history:
        purchased_categories.add(products[pid].category)

    recommendations = []

    for pid, product in products.items():

        if pid in user.purchase_history:
            continue

        score = 0

        if product.category in purchased_categories:
            score += 5

        score += product.rating

        for keyword in user.search_history:
            if keyword.lower() in product.name.lower():
                score += 3

        if pid in user.cart_items:
            score += 5

        recommendations.append((score, product))

    top_products = heapq.nlargest(
        top_n,
        recommendations,
        key=lambda x: x[0]
    )

    return top_products

# -------------------------
# Similar Products
# -------------------------
def similar_products(product_id):

    target = products[product_id]

    similar = []

    for pid, product in products.items():

        if pid == product_id:
            continue

        if product.category == target.category:
            similar.append(product)

    return similar

# -------------------------
# Report Generation
# -------------------------
def generate_report(recommendations):

    with open(
        "recommendation_report.txt",
        "w"
    ) as file:

        file.write(
            "E-Commerce Recommendation Report\n"
        )

        file.write(
            "================================\n"
        )

        for score, product in recommendations:

            file.write(
                f"{product.name}"
                f" | Score={score:.2f}\n"
            )

# -------------------------
# CLI
# -------------------------
while True:

    print("\n===== MENU =====")

    print("1. Show Recommendations")
    print("2. Similar Products")
    print("3. Generate Report")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        recommendations = recommend_products(
            user,
            products
        )

        print("\nTop Recommendations")

        for score, product in recommendations:

            print(
                f"{product.name}"
                f" | Category={product.category}"
                f" | Rating={product.rating}"
                f" | Score={score:.2f}"
            )

    elif choice == "2":

        pid = int(
            input("Product ID: ")
        )

        sims = similar_products(pid)

        print("\nSimilar Products")

        for p in sims:

            print(
                p.name,
                p.category
            )

    elif choice == "3":

        recommendations = recommend_products(
            user,
            products
        )

        generate_report(
            recommendations
        )

        print(
            "Report Generated Successfully!"
        )

    elif choice == "4":

        break

    else:

        print("Invalid Choice")