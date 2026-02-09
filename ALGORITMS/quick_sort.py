
def partition(array, l, r, pivot):
    while l <= r:
        while array[l] < pivot:
            l += 1
        while array[r] > pivot:
            r -= 1
        if l >= r:
            return r
        array[l], array[r] = array[r], array[l]
        l += 1
        r -= 1



def quick_sort_algorithm(array):
    quick_sort(array,0,len(array)-1)

def quick_sort(array,s,e):
    if s<e:
        mid= (s+e)//2
        pivot = array[mid]
        index = partition(array,s,e,pivot)
        quick_sort(array,s,index)
        quick_sort(array,index+1,e)



numbers = [2,5,3,1,4]
print(f"Before Sort:{numbers}")
quick_sort_algorithm(numbers)
print(f"After Sorting:{numbers}")




# Best Case: Ω(nlogn)
# Avg Case: θ(nlogn)
# Worst case: O(n2)
# Space Complexity: o(logn)