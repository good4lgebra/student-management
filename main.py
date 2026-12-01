from data_mahasiswa import DataMahasiswa
from menu import Menu

def main():
    data_mahasiswa = DataMahasiswa()
    menu = Menu(data_mahasiswa)
    menu.jalankan()

if __name__ == "__main__":
    main()