#JESLYN JEANNETA
#065002600039
#PRAKTIKUM ALGORITMA Object Oriented Programming

class Mahasiswa :
    total_mahasiswa = 0
    def __init__(self):
        self.nama = input("Masukkan Namamu : ")
        self.nim = input ("Masukkan NIM kamu : ")                   
        self.angkatan = input ("Masukkan Tahun Angkatanmu : ")
        Mahasiswa.total_mahasiswa +=1
    def tampilan(self) :
        print (f"Nama : {self.nama}")
        print (f"NIM :{self.nim}")
        print (f"Angkatan :{self.angkatan}")
        
        
mhs1 = Mahasiswa()
mhs1.tampilan()
print (f"Total Mahasiswa : {Mahasiswa.total_mahasiswa}")

