fruit_basket = []

fruit_basket = ["lipute", "longgan", "atis", "sampalok", "mansanas","passion fruit", "duhat", "koimito"]
print(fruit_basket)

fruit_basket.append("katmon")
fruit_basket.append("mabolo")
fruit_basket.append("labon labon")
fruit_basket.append("chico")
fruit_basket.append("tyesa")
print(fruit_basket)

fruit_basket.insert(1, "pili")
print(fruit_basket)

#removal or deletion pf items within a list
fruit_basket.pop(0)
print(fruit_basket)

fruit_basket.remove("sampalok")
print(fruit_basket)

#list slicing
print(fruit_basket[6])
print(fruit_basket[0])
print(fruit_basket[-1])
print(fruit_basket[0:5])



