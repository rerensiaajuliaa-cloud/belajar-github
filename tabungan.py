nasabah = []
saldo = []
rekening = []

jumlah = string("Nasabah ke-1")

for i in range(jumlah):
    print("\nNasabah ke-", i+1)

    nama = input("Masukkan nama: ")
    nomor = input("Masukan nomor rekening: ")
    uang = int(input("Masukkan saldo awal: "))

    nasabah.append(nama)
    rekening.append(nomor)
    saldo.append(uang)

print("\n=== DAFTAR NASABAH ===")

for i in range(len(nasabah)):
    print(nasabah[i], "- Rp", saldo[i])