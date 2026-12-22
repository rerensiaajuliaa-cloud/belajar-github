
print("===========================")
print("    Simulasi Tabungan")
print("===========================")

nasabah = []
saldo = []
rekening = []
riwayat = []

<<<<<<< Updated upstream
def catat_transaksi(idx, jenis, nominal, tanda="+"):
    nominal_str = f"{tanda}Rp {nominal:,}" if nominal > 0 else "Rp 0"
    catatan = f"{jenis:<16} {nominal_str:>14} Saldo: Rp {saldo[idx]:,}"
    riwayat[idx].append(catatan)

def tampilkan_riwayat(idx):
    print(f"Mutasi Rekening : {nasabah[idx]} ({rekening[idx]})")
    print(f"Saldo Saat Ini  : Rp {saldo[idx]:,}")
    if len(riwayat[idx]) == 0:
        print("Belum ada riwayat transaksi.")
    else:
        for no, item in enumerate(riwayat[idx], start=1):
            print(f"{no}. {item}")
=======

def cari_rekening(nomor):
    if nomor in rekening:
        return rekening.index(nomor)
    else:
        return -1


def tampilkan_riwayat(index):
    print("\n==== Riwayat Transaksi ====")
    if len(riwayat[index]) == 0:
        print("Belum ada transaksi.")
    else:
        for transaksi in riwayat[index]:
            print(transaksi)

>>>>>>> Stashed changes

while True:
    print("\n ==== menu ==== ")
    print("1. Buat Rekening")
    print("2. Cek Saldo")
    print("3. Setor Tunai")
    print("4. Tarik Tunai")
<<<<<<< Updated upstream
    print("5. Cek Riwayat Transaksi")
    print("6. Kembali")
=======
    print("5. Riwayat Transaksi")
    print("6. Keluar")
>>>>>>> Stashed changes

    pilihan = int(input("Masukkan Menu Yang Dipilih 1-6 : "))

    if pilihan == 1:
        print("\n==== Buat Rekening ====")

        while True:
            nama = input("Masukkan nama: ").strip()
            if nama != "":
                break
            print("Nama tidak boleh kosong!")

        nomor = int(input("Masukkan nomor Rekening : "))

        if nomor in rekening:
            print("Nomor Rekening Sudah Digunakan")
        else:
            uang = int(input("Masukkan saldo awal : "))

            if uang < 0:
                print("Saldo Awal Tidak boleh Kurang Dari 0!")
            else:
                nasabah.append(nama)
                rekening.append(nomor)
                saldo.append(uang)
                riwayat.append([])

                print("Selamat Rekening Anda Berhasil Dibuat")

    elif pilihan == 2:
        print("\n==== Cek Saldo ====")
<<<<<<< Updated upstream
        nomor = int(input("Masukkan nomor Rekening : ").strip())
        if nomor in rekening :
            index = rekening.index(nomor)
            print("Nama Nasabah : ",nasabah[index])
            print("Nomor Rekening : ",rekening[index])
            print("Saldo Tersedia : Rp. ",saldo[index])
        else :
            print("Nomor Rekening tidak valid!")
    
    elif pilihan == 3 :
        print("\n==== Setor Tunai ====")
        nomor = int(input("Masukkan nomor Rekening : ").strip())
        if nomor in rekening :
            index = rekening.index(nomor)
            jumlah = int(input("Masukkan Jumlah Yang Ingin Dimasukkan : Rp. "))
            if jumlah <= 0 :
                print("Maaf Jumlah Setor Tunai Harus Lebih Dari 0!")
            else :
                saldo[index] += jumlah
                catat_transaksi(index, "Setor Tunai", jumlah, "+")
                print("Setor tunai berhasil")
        else :
            print("Maaf Nomor Rekening Tidak Valid")
=======
        nomor = int(input("Masukkan nomor Rekening : "))
        index = cari_rekening(nomor)
>>>>>>> Stashed changes

        if index != -1:
            print("Nama Nasabah :", nasabah[index])
            print("Nomor Rekening :", rekening[index])
            print("Saldo Tersedia : Rp.", saldo[index])
        else:
            print("Nomor Rekening tidak valid!")

    elif pilihan == 3:
        print("\n==== Setor Tunai ====")
        nomor = int(input("Masukkan nomor Rekening : "))
        index = cari_rekening(nomor)

        if index != -1:
            jumlah = int(input("Masukkan Jumlah Yang Ingin Dimasukkan : Rp. "))

            if jumlah <= 0:
                print("Jumlah setor tunai harus lebih dari 0!")
            else:
                saldo[index] += jumlah
                riwayat[index].append("Setor tunai: Rp. " + str(jumlah))

                print("Setor tunai berhasil")
                print("Nama Nasabah :", nasabah[index])
                print("Nomor Rekening :", rekening[index])
                print("Saldo Tersedia : Rp.", saldo[index])
        else:
            print("Nomor Rekening Tidak Valid")

    elif pilihan == 4:
        print("\n==== Tarik Tunai ====")
        nomor = int(input("Masukkan nomor Rekening : "))
        index = cari_rekening(nomor)

        if index != -1:
            jumlah = int(input("Masukkan Jumlah Uang Yang Ingin Diambil : Rp. "))
<<<<<<< Updated upstream
            if jumlah <= 0 :
                print("Maaf Jumlah penarikan Tidak Boleh 0!")
            elif jumlah > saldo[index] :
                print("Maaf Saldo Anda Tidak Mencukupi")
            else :
                saldo[index] -= jumlah
                catat_transaksi(index, "Tarik Tunai", jumlah, "-")
                print("Sisa Saldo Anda : Rp. ",saldo[index])

    elif pilihan == 5 :            
        print("\n==== Cek Riwayat Transaksi ====")
        if len(nasabah) == 0:
            print("Belum ada rekening terdaftar. Silakan buat rekening dulu (Menu 1).")
            continue
        
        nomor = int(input("Masukkan nomor rekening: ").strip())
        if nomor in rekening:
            index = rekening.index(nomor)
            tampilkan_riwayat(index)
        else:
            print("Nomor rekening tidak ditemukan!")
        
    elif pilihan == 6 :
        print("\n====Terima Kasih====")
=======

            if jumlah <= 0:
                print("Jumlah penarikan harus lebih dari 0!")
            elif jumlah > saldo[index]:
                print("Saldo Anda Tidak Mencukupi")
            else:
                saldo[index] -= jumlah
                riwayat[index].append("Tarik tunai: Rp. " + str(jumlah))

                print("Penarikan berhasil")
                print("Sisa Saldo Anda : Rp.", saldo[index])
        else:
            print("Nomor Rekening Tidak Valid")

    elif pilihan == 5:
        print("\n==== Cek Riwayat Transaksi ====")
        nomor = int(input("Masukkan nomor rekening: "))
        index = cari_rekening(nomor)

        if index != -1:
            tampilkan_riwayat(index)
        else:
            print("Nomor rekening tidak ditemukan!")

    elif pilihan == 6:
        print("\n==== Terima Kasih ====")
>>>>>>> Stashed changes
        break

    else:
        print("Pilihan menu tidak valid!")

print("\n==== Sampai Jumpa Lagi ====")
