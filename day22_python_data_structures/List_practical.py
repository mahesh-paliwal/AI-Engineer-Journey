numbers = [10, 20, 30, 40, 50, 20, 10]

numbers.append(60)
numbers.remove(20)
numbers.sort()
total = sum(numbers)

print(f"Final List:", numbers)
print(f"Total Sum: {total}")
