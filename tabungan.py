print("===========================")
print("    Simulasi Tabungan")
print("===========================")

nasabah = []
saldo = []
rekening = []

while True:
    print("\n ==== menu ==== ")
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
        if nomor in rekening :
            print("Nomor Rekening Sudah Digunakan")
        else :
            ("Selamat Rekening Anda Berhasil Dibuat")

        uang = int(input("Masukkan saldo awal : "))
        if uang < 0 :
            print("Maaf Jumlah Saldo Yang Anda Masukkan Tidak boleh Kurang Dari 0")
        else :
            nasabah.append(nama)
            rekening.append(nomor)
            saldo.append(uang)

    elif pilihan == 2 :
        print("\n==== Cek Saldo ====")
        nomor = int(input("Masukkan nomor Rekening : "))
        index = rekening.index(nomor)
        if nomor in rekening :
            print("Nama Nasabah : ",nasabah[index])
            print("Nomor Rekening : ",rekening[index])
            print("Saldo Tersedia : Rp. ",saldo[index])
    
    elif pilihan == 3 :
        print("\n==== Setor Tunai ====")
        jumlah = int(input("Masukkan Jumlah Yang Ingin Dimasukkan : Rp. "))
        if jumlah <= 0 :
            print("Maaf Jumlah Setor Tunai Harus Lebih Dari 0!")
        else :
            saldo = saldo + jumlah
            print("Setor tunai berhasil")

    elif pilihan == 4 :
        print("\n==== Tarik Tunai ====")
        jumlah = int(input("Masukkan Jumlah Uang Yang Ingin Diambil : Rp. "))
        if jumlah <= 0 :
            print("Maaf Jumlah penarikan Tidak Boleh Kurang Dari 0!")
        elif jumlah > saldo :
            print("Maaf Saldo Anda Tidak Mencukupi")
        else :
            saldo -= jumlah
            print("Sisa Saldo Anda : Rp. ",saldo)

    elif pilihan == 5 :
        print("\n====Terima Kasih====")
        break
print("\n==== Sampai Jumpa Lagi ====")