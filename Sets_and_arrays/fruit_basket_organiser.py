# Fruit Basket Organiser
basket_1 = {"apple", "banana", "mango", "apple", "grape"}
basket_2 = {"mango", "kiwi", "banana", "kiwi"}
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)

basket_1.add("orange")
print("Basket 1 after adding orange:", basket_1)

common_fruits = basket_1.intersection(basket_2)
print("Fruits in both baskets:", common_fruits)

import array as arr
fruit_counts = arr.array('i', [3, 5, 2, 4])
print("Fruit counts array:", fruit_counts)

fruit_counts.insert(0, 1)
fruit_counts.append(6)
print("Fruit counts after adding items:", fruit_counts)

count_of_4 = fruit_counts.count(4)
print("Number of times 4 appears:", count_of_4)

fruit_counts.reverse()
print("Reversed fruit counts array:", fruit_counts)

print("===== CLASS FRUIT BASKET ORGANIZER =====")
print("Basket 1:", basket_1)
print("Basket 2:", basket_2)
print("Shared fruits", common_fruits)
print("Fruit counts:", fruit_counts)
print("========================================")