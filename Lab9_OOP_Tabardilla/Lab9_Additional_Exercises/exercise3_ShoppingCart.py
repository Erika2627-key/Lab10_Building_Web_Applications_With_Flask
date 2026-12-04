class ShoppingCart:
    def __init__(self):
        self.products = {
            "1": {"name": "Laptop", "price": 25000, "stock": 5},
            "2": {"name": "Mouse", "price": 500, "stock": 10},
            "3": {"name": "Keyboard", "price": 1200, "stock": 8},
            "4": {"name": "Headphones", "price": 1500, "stock": 6}
        }

        self.cart = {}

    def display_products(self):
        print("\n--- AVAILABLE PRODUCTS ---")

        for key, product in self.products.items():
            print(f"{key}. {product['name']} - PHP {product['price']} "
                  f"(Stock: {product['stock']})")

    def add_product(self):
        self.display_products()

        choice = input("\nEnter product number: ")

        if choice not in self.products:
            print("Invalid product selection!")
            return

        quantity = int(input("Enter quantity: "))

        product = self.products[choice]

        if quantity <= 0:
            print("Invalid quantity!")
        elif quantity > product["stock"]:
            print("Not enough stock available!")
        else:
            product["stock"] -= quantity

            if choice in self.cart:
                self.cart[choice]["quantity"] += quantity
            else:
                self.cart[choice] = {
                    "name": product["name"],
                    "price": product["price"],
                    "quantity": quantity
                }

            print("Product successfully added!")

    def remove_product(self):
        if not self.cart:
            print("Your cart is empty!")
            return

        self.display_cart()

        choice = input("\nEnter product number to remove: ")

        if choice not in self.cart:
            print("Product not found in cart!")
            return

        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0 or quantity > self.cart[choice]["quantity"]:
            print("Invalid quantity!")
        else:
            self.cart[choice]["quantity"] -= quantity
            self.products[choice]["stock"] += quantity

            if self.cart[choice]["quantity"] == 0:
                del self.cart[choice]

            print("Product successfully removed!")

    def display_cart(self):
        print("\n--- SHOPPING CART ---")

        if not self.cart:
            print("Your cart is empty!")
            return

        total = 0

        for key, item in self.cart.items():
            subtotal = item["price"] * item["quantity"]
            total += subtotal

            print(f"{item['name']} x {item['quantity']} "
                  f"= PHP {subtotal:.2f}")

        print(f"Total Price: PHP {total:.2f}")

    def menu(self):
        while True:
            print("\n--- ONLINE SHOPPING CART ---")
            print("1. View Products")
            print("2. Add Product")
            print("3. Remove Product")
            print("4. View Cart")
            print("5. Exit")

            choice = input("Enter your choice: ")

            try:
                if choice == "1":
                    self.display_products()
                elif choice == "2":
                    self.add_product()
                elif choice == "3":
                    self.remove_product()
                elif choice == "4":
                    self.display_cart()
                elif choice == "5":
                    print("Thank you for shopping!")
                    break
                else:
                    print("Invalid choice!")

            except ValueError:
                print("Please enter a valid number!")


shopping_cart = ShoppingCart()
shopping_cart.menu()