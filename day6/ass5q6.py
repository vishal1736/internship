#6.Create a set of even numbers from 1 to 20 using a loop.
numbers=set()
for i in range(1,21):
    if i%2==0:
        numbers.add(i)
print(f"set of even numbers from 1 to 20:{numbers}")        