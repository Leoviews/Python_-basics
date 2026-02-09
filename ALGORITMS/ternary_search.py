def ternary_search_algorithm(array,target):
     return ternary_search(array,0,len(array)-1,target)

def ternary_search(array,l,r,target):
     while l<=r:
         mid1= l+  (r-l)//3
         mid2= r - (r-l)//3

         if target == array[mid1]:
             return mid1
         if target == array[mid2]:
             return mid2

         if target <array[mid1]:
             r = mid1-1
         elif target > array[mid2]:
            l= mid2 +1
         else:
            # the target is between mid1 and mid2
            l = mid1 +1
            r = mid2 -1

     return -1

array =[10,20,30,40,50,60,70]

print(ternary_search_algorithm(array,0))

# Best Case: Ω(1)
# Avg Case: θ(logn)
# Worst case: O(logn)
# Space Complexity: o(1)