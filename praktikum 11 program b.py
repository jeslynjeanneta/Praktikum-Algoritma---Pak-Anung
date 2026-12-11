#JESLYN JEANNETA
#065002600039
#PRAKTIKUM ALGORITMA - Object Oriented Programming

class mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def getnilai(self):
        return self.nilai

    def setnilai(self, nilai_baru):
        if 0 <= nilai_baru <= 100:
            self.nilai = nilai_baru
            return True
        else:
            return False


daftar_mahasiswa = []
while True:
    print("\n==== Program OOP ====")
    print("1. Mendeklarasikan Objek")
    print("2. Menampilkan Objek")
    print("3. Merubah Nilai Objek")
    print("4. Menghapus Objek")
    print("5. Keluar dari Program")

    pilih = input("Masukkan Pilihan Berupa Angka (1/2/3/4/5): ")

    if pilih == "1":
        nama = input("Masukkan Namamu: ")
        nilai = int(input("Masukkan Nilaimu: "))
        mhs = mahasiswa(nama, nilai)
        daftar_mahasiswa.append(mhs)
        print("Data berhasil ditambahkan")

    elif pilih == "2":
        if len(daftar_mahasiswa) == 0:
            print("Nama: None")
            print("Nilai: None")
        else:
            for mhs in daftar_mahasiswa:
                print(f"Nama: {mhs.nama}")
                print(f"Nilai: {mhs.getnilai()}")

    elif pilih == "3":
        nama = input("Masukkan Nama Mahasiswa: ")
        ketemu = False
        for mhs in daftar_mahasiswa:
            if mhs.nama.strip().lower() == nama:
                nilai_baru = int(input("Masukkan Nilai Baru: "))
                if mhs.setnilai(nilai_baru):
                    print("Nilai Berhasil Diubah")
                else:
                    print("Nilai harus 0-100")
                ketemu = True
                break
        if ketemu == False:
            print("Mahasiswa Tidak Ditemukan")

    elif pilih == "4":
        nama = input("Masukkan Nama Mahasiswa: ")
        ketemu = False
        for mhs in daftar_mahasiswa:
            if mhs.nama.strip().lower() == nama:
                daftar_mahasiswa.remove(mhs)
                print("Data Berhasil Dihapus")
                ketemu = True
                break
        if ketemu == False:
            print("Mahasiswa Tidak Ditemukan")

    elif pilih == "5":
        print("Terima kasih sudah menggunakan program saya")
        break
    else:
        print("Pilihan Tidak Tersedia")
