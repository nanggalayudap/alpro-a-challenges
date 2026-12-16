     
def tes_layar(total_baris, total_kolom, operasi):
    for baris in range(1, total_baris + 1):
        for kolom in range(1, total_kolom + 1):
            print(operasi(baris, kolom), end=" ")
        print()

tes_layar(3, 3, lambda baris, kolom: baris)
