fruits = ["cambe", "moos", "babay"]
# waxaan iticmaalay "list"  iyaga wax ayaa laga bedeli karaa waana ordered
print(fruits)

fruits.append("liin_macaan")
print(fruits)

print(fruits[3])

# waxaan isticmaalay "tuple" waxba lagama bedeli karo

tiro = (10, 20, 30)
print(tiro)

print(tiro[2])
print(tiro)


# waxaan isticmaalay "sets" waa un ordered laakin waa unique items (waxa uu diidaya duplicate-ka )

unique_numbers = {1, 2, 3, 2}
print(unique_numbers)


# waxaan isticmaalay "dictionary" xogtii ayaad u kaydinaysaa labo-labo key(fure) iyo value(qiime)
shaqaale = {"magaca": "saacid", "shaqada": "IT admin",
            "magaalada": "bosaso", "da'da": "30"}

print(shaqaale)


print(shaqaale["magaalada"])
print(shaqaale["shaqada"])

shaqaale["numberka"] = "+2524527673"

print(shaqaale)

print(shaqaale["numberka"])
