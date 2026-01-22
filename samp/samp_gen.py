def count_up_to(n):
    i = 1
    while i <= n:
        yield i # Generator
        i += 1

# Using generator
for num in count_up_to(5):
    print(num)

print("---------")

def count_up_to_temp(n):
    i = 1
    while i <= n:
        i += 1
        return i

print(count_up_to_temp(10))
print(count_up_to_temp(10))
print(count_up_to_temp(10))