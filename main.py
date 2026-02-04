# CRUD Data Siswa
# By Evv 😎

data_siswa = []


def tampilkan_data():
    if len(data_siswa) == 0:
        print("📭 Data masih kosong")
    else:
        print("\n📋 DAFTAR SISWA")
        for i, siswa in enumerate(data_siswa):
            print(f"{i+1}. {siswa['nama']} | Umur: {siswa['umur']} | Kelas: {siswa['kelas']}")


def tambah_data():
    nama = input("Masukkan nama siswa: ")
    umur = input("Masukkan umur: ")
    kelas = input("Masukkan kelas: ")

    siswa = {
        "nama": nama,
        "umur": umur,
        "kelas": kelas
    }

    data_siswa.append(siswa)
    print("✅ Data berhasil ditambahkan")


def edit_data():
    tampilkan_data()

    if len(data_siswa) == 0:
        return

    nomor = int(input("Pilih nomor siswa yang mau diedit: ")) - 1

    if nomor >= 0 and nomor < len(data_siswa):
        data_siswa[nomor]["nama"] = input("Nama baru: ")
        data_siswa[nomor]["umur"] = input("Umur baru: ")
        data_siswa[nomor]["kelas"] = input("Kelas baru: ")
        print("✏️ Data berhasil diupdate")
    else:
        print("❌ Nomor tidak valid")


def hapus_data():
    tampilkan_data()

    if len(data_siswa) == 0:
        return

    nomor = int(input("Pilih nomor siswa yang mau dihapus: ")) - 1

    if nomor >= 0 and nomor < len(data_siswa):
        data_siswa.pop(nomor)
        print("🗑️ Data berhasil dihapus")
    else:
        print("❌ Nomor tidak valid")


while True:
    print("\n===== MENU DATA SISWA HSI  =====")
    print("1. Lihat Data")
    print("2. Tambah Data")
    print("3. Edit Data")
    print("4. Hapus Data")
    print("5. Keluar")

    pilih = input("Pilih menu (1-5): ")

    if pilih == "1":
        tampilkan_data()

    elif pilih == "2":
        tambah_data()

    elif pilih == "3":
        edit_data()

    elif pilih == "4":
        hapus_data()

    elif pilih == "5":
        print("👋 Terima kasih, program selesai")
        break

    else:
        print("⚠️ Pilihan tidak tersedia")
