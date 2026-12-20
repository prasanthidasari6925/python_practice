#04 safe access
products = {
    'Laptop': 34000,
    'Mouse': 3000,
    'stand': 500,
    'bag': 350
}
print(products.get('Laptop', "product not found"))
print(products.get('keyboard', "product not found"))
