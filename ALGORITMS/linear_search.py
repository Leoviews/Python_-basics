def linearSearch(l,target):
    n = len(l)
    for i in range(0,n):
        if l[i] == target:
            return True
    return False

l=[2,4,3,40,10]
result1=linearSearch(l,40)
print(result1)

result2 = linearSearch(l,9)
print(result2)

# Best Case: Ω(1)
# Avg Case: θ(n)
# Worst case: O(n)
# Space Complexity: o(1)