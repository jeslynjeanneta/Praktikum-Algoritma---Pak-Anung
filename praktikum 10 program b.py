#JESLYN JEANNETA
#065002600039
#PRAKTIKUM ALGORITMA - SEARCH, LIST & SORTING
def bubble_sort(data, n=None, i=0):
    if n is None:
        n = len(data)
    if n == 1:
        return data
    if i == n-1:
        return bubble_sort(data, n-1, 0)
    if data[i] > data[i+1]:
        data[i], data[i+1] = data[i+1], data[i]

    return bubble_sort(data, n, i+1)

data = [4,51,12,10,76]
print (f"data : {data}")
print (f"sebelum : {data}")
print (f"sesudah : {bubble_sort(data)}")
