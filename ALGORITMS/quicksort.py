def partition(array, l, r):
    pivot = array[(l + r) // 2]  # pivot is middle element
    while True:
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
    quick_sort(array, 0, len(array) - 1)


def quick_sort(array, s, e):
    if s < e:
        index = partition(array, s, e)
        quick_sort(array, s, index)      # left side
        quick_sort(array, index + 1, e)  # right side


# Example
numbers = [2, 5, 3, 1, 4]
print(f"Before Sort: {numbers}")
quick_sort_algorithm(numbers)
print(f"After Sorting: {numbers}")