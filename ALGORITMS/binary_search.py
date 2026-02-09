def binarySearchAlgoritm(array,target):
    return binarySearch(array,0,len(array)-1,target)

def binarySearch(array,l,r,target):
    while l<=r:
        mid = l+r//2
        if array[mid] == target:
            return mid
        elif array[mid] < target:
            l=mid+1
        else:
            r= mid-1
    return -1

array = [10,20,30,40]
print(binarySearchAlgoritm(array,40))

# Best Case: Ω(1)
# Avg Case: θ(logn)
# Worst case: O(logn)
# Space Complexity: o(1)