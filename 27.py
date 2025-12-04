products = {"Shirt": 1200, "Shoes": 3000, "Watch": 1500, "Bag": 2000, "Perfume": 2500}

keys_list = list(products.keys())
i = 0
max_product = keys_list[0]

while i < len(keys_list):
    if products[keys_list[i]] > products[max_product]:
        max_product = keys_list[i]
    i += 1

print(max_product)
