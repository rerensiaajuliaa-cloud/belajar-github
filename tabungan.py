print("===========================")
print("    Simulasi Tabungan")
print("===========================")

nasabah = []
saldo = []
rekening = []

while True:
    print(" ==== menu ==== ")
    print("1. Buat Rekening")
    print("2. Cek Saldo")
    print("3. Setor Tunai")
    print("4. Tarik Tunai")
    print("5. Kembali")

    pilihan = int(input("Masukkan Menu Yang Dipilih 1-4 : "))

    if pilihan == 1 :
        print("\n==== Buat Rekening ====")

        while True:
            nama = input("Masukkan nama: ").strip()
            if nama != "":
                break
            print("Nama tidak boleh kosong!")

        nomor = int(input("Masukkan nomor Rekening : "))
        Uang = int(input("Masukkan saldo awal : "))

        nasabah.append(nama)
        rekening.append(nomor)
        saldo.append(Uang)

    elif pilihan == 2 :
        print("==== Cek Saldo ====")
        print("Saldo Tersedia : Rp. ",saldo)
    
    elif pilihan == 3 :
        print("==== Setor Tunai ====")
        jumlah = int(input("Masukkan Jumlah Yang Ingin Dimasukkan : Rp. "))
        if jumlah <= 0 :
            print("Maaf Jumlah Setor Tunai Harus Lebih Dari 0!")
        else :
            saldo = saldo + jumlah
            print("Setor tunai berhasil")

    elif pilihan == 4 :
        print("==== Tarik Tunai ====")
        jumlah = int(input("Masukkan Jumlah Uang Yang Ingin Diambil : Rp. "))
        if jumlah <= 0 :
            print("Maaf Jumlah penarikan Tidak Boleh Kurang Dari 0!")
        elif jumlah > saldo :
            print("Maaf Saldo Anda Tidak Mencukupi")
        else :
            saldo -= jumlah
            print("Sisa Saldo Anda : Rp. ",saldo)

    elif pilihan == 5 :
        print("Terima Kasih")
        break
print("==== Sampai Jumpa Lagi ====")