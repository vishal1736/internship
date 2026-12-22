#. Tuple Creation - Create a tuple containing 10 numbers. - Display the first and last elements. - Display the tuple in reverse order. - Find its length. 
tuple=(1,2,3,4,5,6,7,8,9,10)
print(f"First element of tuple:{tuple[0]}")
print(f"last element of tuple:{tuple[-1]}")
tuple_reversed=tuple[::-1]
print(f"tuple in reverse order:{tuple_reversed}")
print(f"length of tuple{len(tuple)}")