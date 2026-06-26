# Find the greatest element and print its index too.

l = [12,567,43,235,1100,347,568,45,927]
largest = l[0]
index = 0
for i in range(len(l)):
  if l[i] > largest:
   largest = l[i]
   index = i
print(f"your largest number is {largest} at index {index}") 