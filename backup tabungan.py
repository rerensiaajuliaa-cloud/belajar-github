import random
from datetime import datetime

print("===========================")
print("    Simulasi Tabungan")
print("===========================")

nasabah = []
rekening = []
saldo = []
riwayat = []  # List bersarang: tiap indeks menyimpan list transaksi 1 nasabah


def buat_nomor_rekening(daftar_rekening):
    while True:
        nomor = str(random.randint(100000, 999999))
        if nomor not in daftar_rekening:
            return nomor


def catat_transaksi(idx, jenis, nominal, tanda="+"):
    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    nominal_str = f"{tanda}Rp {nominal:,}" if nominal > 0 else "Rp 0"
    catatan = f"[{waktu}] {jenis:<16} | {nominal_str:>14} | Saldo: Rp {saldo[idx]:,}"
    riwayat[idx].append(catatan)


def tampilkan_riwayat(idx):
    garis = "-" * 78
    print(f"\n{garis}")
    print(f"Mutasi Rekening : {nasabah[idx]} ({rekening[idx]})")
    print(f"Saldo Saat Ini  : Rp {saldo[idx]:,}")
    print(garis)
    if len(riwayat[idx]) == 0:
        print("Belum ada riwayat transaksi.")
    else:
        for no, item in enumerate(riwayat[idx], start=1):
            print(f"{no}. {item}")
    print(garis)


while True:
    print("\n ==== menu ==== ")
    print("1. Buat Rekening")
    print("2. Cek Saldo")
    print("3. Setor Tunai")
    print("4. Tarik Tunai")
    print("5. Cek Riwayat Transaksi")
    print("6. Keluar")

    try:
        pilihan = int(input("Masukkan Menu Yang Dipilih 1-6 : "))
    except ValueError:
        print("Input tidak valid! Masukkan angka 1-6.")
        continue

    if pilihan == 1:
        print("\n==== Buat Rekening ====")

        while True:
            nama = input("Masukkan nama: ").strip()
            if nama != "":
                break
            print("Nama tidak boleh kosong!")

        nomor = buat_nomor_rekening(rekening)
        uang = int(input("Masukkan Saldo awal : Rp. "))

        nasabah.append(nama)
        rekening.append(nomor)
        saldo.append(uang)
        riwayat.append([])

        idx_baru = len(nasabah) - 1
        catat_transaksi(idx_baru, "Rekening Dibuat", uang)

        print("\nRekening berhasil dibuat!")
        print(f"Nama Nasabah   : {nama}")
        print(f"Nomor Rekening : {nomor}")
        print(f"Saldo Awal     : Rp {uang:,}")

        print("\nDaftar Nasabah Saat Ini:")
        for j in range(len(nasabah)):
            print(f"{j + 1}. {nasabah[j]} - No. Rek: {rekening[j]} - Rp {saldo[j]:,}")

    elif pilihan == 2:
        print("\n==== Cek Saldo ====")
        if len(nasabah) == 0:
            print("Belum ada rekening terdaftar. Silakan buat rekening dulu (Menu 1).")
            continue

        nomor = input("Masukkan nomor rekening: ").strip()
        if nomor in rekening:
            idx = rekening.index(nomor)
            print(f"Nama Nasabah   : {nasabah[idx]}")
            print(f"Nomor Rekening : {rekening[idx]}")
            print(f"Saldo Tersedia : Rp. {saldo[idx]:,}")
        else:
            print("Nomor rekening tidak ditemukan!")

    elif pilihan == 3:
        print("\n==== Setor Tunai ====")
        if len(nasabah) == 0:
            print("Belum ada rekening terdaftar. Silakan buat rekening dulu (Menu 1).")
            continue

        nomor = input("Masukkan nomor rekening: ").strip()
        if nomor in rekening:
            idx = rekening.index(nomor)
            try:
                jumlah = int(input("Masukkan Jumlah Yang Ingin Disetor : Rp. "))
            except ValueError:
                print("Nominal setor harus berupa angka!")
                continue

            if jumlah <= 0:
                print("Maaf, jumlah setor tunai harus lebih dari 0!")
            else:
                saldo[idx] += jumlah
                catat_transaksi(idx, "Setor Tunai", jumlah, "+")
                print(f"Setor tunai berhasil untuk {nasabah[idx]}!")
                print(f"Saldo Terbaru : Rp. {saldo[idx]:,}")
        else:
            print("Nomor rekening tidak ditemukan!")

    elif pilihan == 4:
        print("\n==== Tarik Tunai ====")
        if len(nasabah) == 0:
            print("Belum ada rekening terdaftar. Silakan buat rekening dulu (Menu 1).")
            continue

        nomor = input("Masukkan nomor rekening: ").strip()
        if nomor in rekening:
            idx = rekening.index(nomor)
            try:
                jumlah = int(input("Masukkan Jumlah Uang Yang Ingin Diambil : Rp. "))
            except ValueError:
                print("Nominal penarikan harus berupa angka!")
                continue

            if jumlah <= 0:
                print("Maaf, jumlah penarikan harus lebih dari 0!")
            elif jumlah > saldo[idx]:
                print("Maaf, saldo Anda tidak mencukupi!")
                print(f"Saldo Tersedia : Rp. {saldo[idx]:,}")
            else:
                saldo[idx] -= jumlah
                catat_transaksi(idx, "Tarik Tunai", jumlah, "-")
                print(f"Penarikan berhasil untuk {nasabah[idx]}!")
                print(f"Sisa Saldo Anda : Rp. {saldo[idx]:,}")
        else:
            print("Nomor rekening tidak ditemukan!")

    elif pilihan == 5:
        print("\n==== Cek Riwayat Transaksi ====")
        if len(nasabah) == 0:
            print("Belum ada rekening terdaftar. Silakan buat rekening dulu (Menu 1).")
            continue

        nomor = input("Masukkan nomor rekening: ").strip()
        if nomor in rekening:
            idx = rekening.index(nomor)
            tampilkan_riwayat(idx)
        else:
            print("Nomor rekening tidak ditemukan!")

    elif pilihan == 6:
        print("Terima Kasih")
        break

    else:
        print("Pilihan tidak tersedia! Silakan masukkan angka 1-6.")

print("==== Sampai Jumpa Lagi ====")