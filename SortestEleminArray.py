Array = [1, 2, 3, 4, 5, 6, 7, 8, 9]

def shortest_element_in_array(arr):
    shortest = arr[0]
    for i in arr:
        if i < shortest:
            shortest = i
    return shortest

print("The shortest element in the array is:", shortest_element_in_array(Array))