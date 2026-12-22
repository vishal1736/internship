#5. Create a set of fruits. Add three new fruits and remove two existing fruits.
fruits={"apple","mango","banana","watermellon"}
print(f"set of fruits:{fruits}")
fruits.add("guava")
fruits.add("orange")
fruits.add("cherry")
print(f"after three new fruits:{fruits}")
fruits.remove("apple")
fruits.remove("mango")
print(f"after removing 2 fruits:{fruits}")