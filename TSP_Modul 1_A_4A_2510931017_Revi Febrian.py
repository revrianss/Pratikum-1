print("Nama = Revi Febrian")
print("NIM = 2510931017")
print("Kelompok = 4A ")
print("Nama Asisten = Andre Nugraha Akbar")
print("Pratikum Modul 1 Programa Komputer")
print("Menghitung Pemakaian Listrik")

AB = 10
CD = 17
print (f"1.a Jumlah Pemakaian KWH bulan pertama = {AB} KWH ")
print (f"  b Jumlah Pemakaian KWH bulan kedua = {CD} KWH ")
TPKWH = AB + CD
print (f"2. Total Pemakaian KWH 2 Bulan = {TPKWH} KWH " )

BE1 = 1500*AB
BE2 = 1500*CD
print (f"3.a Biaya Energi bulan pertama = {BE1} Rupiah ") 
print (f"  b Biaya Energi bulan kedua = {BE2} Rupiah ") 

BB = 20000
TBTPA = (BE1 + BE2) + (BB*2)
print (f"4. Biaya yang Dikeluarkan Selama Dua bulan tanpa pajak dan administrasi = {TBTPA} Rupiah ") 

PJ = 5/100 * (BE1 + BE2 )
print (f"5. Total Pajak Kedua Bulan = {PJ} Rupiah ") 

BA = 2/100 * (TBTPA + PJ)
print (f"6. Total Biaya Administrasi Kedua Bulan= {BA} Rupiah ")

TT = (TBTPA + PJ + BA)
print (f"7. Total tagihan yang dikeluarkan seluruhnya = {TT} Rupiah ") 