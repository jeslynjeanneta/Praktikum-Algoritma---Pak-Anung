#JESLYN JEANNETA
#065002600039
#PRAKTIKUM ALGORITMA - SEARCH, LIST & SORTING


def selection_sort(data):
    for i in range(len(data)):
        min_index = i
        for j in range(i+1, len(data)):
            if data[j] < data[min_index]:
                min_index = j 
                data[i], data[min_index] = data[min_index], data[i]
    return data

def binary_search(data, search):
    low = 0
    high = len(data)-1
    while low <= high:
        mid = (low+high)//2
        if data[mid] == search:
            return mid
        elif data[mid] < search:
            low = mid + 1
        else:
            high = mid - 1
    return None

data = [4, 51, 12, 10, 76]
search = int(input("Masukkan angka yang ingin dicari: "))
print(f"Data : {data}")
print(f"Sebelum: {data}")
print(f"Sesudah: {selection_sort(data)}")
hasil = binary_search(data, search)
if hasil != None:
    print(f"Angka yang dicari berada di indeks {hasil}")
else:
    print("Angka tidak ditemukan")            

