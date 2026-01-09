bus_data = [
    {"kode": "R", "nama": "Rosalia", "tujuan": "SBY", "harga": 300000},
    {"kode": "R", "nama": "Rosalia", "tujuan": "MLG", "harga": 400000},
    {"kode": "S", "nama": "Sinar Jaya", "tujuan": "SLO", "harga": 200000},
    {"kode": "S", "nama": "Sinar Jaya", "tujuan": "TGL", "harga": 250000},
    {"kode": "H", "nama": "Hiba Utama", "tujuan": "LMP", "harga": 350000},
    {"kode": "H", "nama": "Hiba Utama", "tujuan": "JGY", "harga": 400000},
]
ulang = "IYA"
while ulang == "IYA":
    print("AGEN BUS PERJALANAN")
    print ("------------------")
    nama = input("Masukkan Nama Penumpang : ")
    kode = input("Masukkan Kode Bus [R/S/H] : ").upper()
    tujuan = input("Masukkan Tujuan Bus : ").upper()

    bus_dipilih = None
    for bus in bus_data:  
        if bus["kode"] == kode and bus["tujuan"] == tujuan:
            bus_dipilih = bus
            break

    if bus_dipilih is None:
        print("Data bus tidak ditemukan!")
        continue

    harga = bus_dipilih["harga"]
    print("Harga Tiket :", harga)

    jumlah = int(input("Masukkan Jumlah Beli : "))
    print ("---------------------------------------------")
    # Hitung total
    total_harga = harga * jumlah

    if jumlah >= 3:  
        total_harga -= harga
        hadiah = "Jam Tangan"
    else:
        hadiah = "Tidak Ada"

    ppn = total_harga * 0.05
    total_bayar = total_harga + ppn

    print("Total Harga :", total_harga)
    print("Hadiah      :", hadiah)
    print("PPN (5%)    :", int(ppn))
    print("Total Bayar :", int(total_bayar))
    print ("---------------------------------------------")
    bayar = int(input("Masukkan Pembayaran : "))
    print("Uang Kembalian :", int(bayar - total_bayar))
    print("********* Terima Kasih *********")
    ulang = input ("ingin menginput data kembali? iya/tidak:  "). upper()