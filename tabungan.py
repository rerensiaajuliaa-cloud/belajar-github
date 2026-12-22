print("===========================")
print("    Simulasi Tabungan")
print("===========================")

nasabah = []
saldo = []
rekening = []
riwayat = []
sandi = []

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

while True:
    print("\n ==== menu ==== ")
    print("1. Buat Rekening")
    print("2. Cek Saldo")
    print("3. Setor Tunai")
    print("4. Tarik Tunai")
    print("5. Cek Riwayat Transaksi")
    print("6. Kembali")

    pilihan = int(input("Masukkan Menu Yang Dipilih 1-6 : "))

    if pilihan == 1 :
        print("\n==== Buat Rekening ====")

        while True:
            nama = input("Masukkan nama: ").strip()
            if nama != "":
                break
            print("Nama tidak boleh kosong!")

        nomor = int(input("Masukkan nomor Rekening : "))
        if nomor in rekening :
            print("Nomor Rekening Sudah Digunakan")
        else :
            uang = int(input("Masukkan saldo awal : "))
            if uang < 0 :
                print("Saldo Awal Tidak boleh Kurang Dari 0!")
            else :
                print("\nSelamat Rekening Anda Berhasil Dibuat")

        passwoard = int(input("Masukkan passwoard: "))
        if passwoard in sandi :
                print("Passwoard sudah digunkanan")
        else :
            print("Selamat Passwoard Anda Berhasil Dibuat")
            sandi.append(passwoard)
            nasabah.append(nama)
            rekening.append(nomor)
            saldo.append(uang)
            riwayat.append([])

    elif pilihan == 2 :
        print("\n==== Cek Saldo ====")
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

    elif pilihan == 4 :
        print("\n==== Tarik Tunai ====")
        nomor = int(input("Masukkan nomor Rekening : ").strip())
        if nomor in rekening :
            index = rekening.index(nomor)
            jumlah = int(input("Masukkan Jumlah Uang Yang Ingin Diambil : Rp. "))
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
        break
print("\n==== Sampai Jumpa Lagi ====")