data_teman = []


def lihat_data():
    if len(data_teman) == 0:
        print("📭 Belum ada data teman")
    else:
        print("\n📋 Daftar Teman:")
        for i in range(len(data_teman)):
            print(i+1, ".", data_teman[i]["nama"], "-", data_teman[i]["kelas"])


def tambah_data():
    nama = input("Masukkan nama teman: ")
    kelas = input("Masukkan kelas teman: ")

    teman = {
        "nama": nama,
        "kelas": kelas
    }

    data_teman.append(teman)
    print("✅ Data berhasil ditambahkan")


def edit_data():
    lihat_data()

    if len(data_teman) == 0:
        return

    nomor = int(input("Pilih nomor teman: ")) - 1

    if nomor < len(data_teman):
        data_teman[nomor]["nama"] = input("Nama baru: ")
        data_teman[nomor]["kelas"] = input("Kelas baru: ")
        print("✏️ Data berhasil diubah")
    else:
        print("❌ Nomor tidak ada")


def hapus_data():
    lihat_data()

    if len(data_teman) == 0:
        return

    nomor = int(input("Pilih nomor teman: ")) - 1

    if nomor < len(data_teman):
        data_teman.pop(nomor)
        print("🗑️ Data berhasil dihapus")
    else:
        print("❌ Nomor tidak ada")


while True:
    print("\n=== MENU DATA TEMAN ===")
    print("1. Lihat Data")
    print("2. Tambah Data")
    print("3. Edit Data")
    print("4. Hapus Data")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        lihat_data()

    elif pilihan == "2":
        tambah_data()

    elif pilihan == "3":
        edit_data()

    elif pilihan == "4":
        hapus_data()

    elif pilihan == "5":
        print("👋 Terima kasih, sampai jumpa")
        break

    else:
        print("⚠️ Menu tidak tersedia")
