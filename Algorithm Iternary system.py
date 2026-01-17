def count_once(n):
    count = 0
    for i in range(n):
        count += 1
    return count

def count_twice(n):
    count = 0
    for i in range(n):
        count += 1
    return count

n = 1000

print("count once:", count_once(n))
print("count twice:", count_twice(n))

def using_variable(n):
    total = 0
    for i in range(n):
        total += 1
        return total 
    
def using_list(n):
    numbers = []
    for i in range(n):
        numbers.append(i)
        return sum(numbers)
print(using_variable(1000))
print(using_list(1000))