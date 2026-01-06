def orta_kare_uret(cekirdek_deger, adet):
    uretilmis_sayilar = []
    mevcut_sayi = cekirdek_deger

    basamak_sayisi = len(str(cekirdek_deger))

    for _ in range(adet):
        karesi = mevcut_sayi ** 2
        kare_str = str(karesi)

        hedef_uzunluk = basamak_sayisi * 2
        kare_str = kare_str.zfill(hedef_uzunluk)

        baslangic = (hedef_uzunluk - basamak_sayisi) // 2
        bitis = baslangic + basamak_sayisi
        yeni_deger = kare_str[baslangic:bitis]
        uretilmis_sayilar.append(yeni_deger)
        mevcut_sayi = int(yeni_deger)

    return uretilmis_sayilar

tohum = int(input("Başlangıç değerini giriniz (Seed): "))
miktar = int(input("Kaç adet sayı üretilsin?: "))

sonuc_listesi = orta_kare_uret(tohum, miktar)

print("\n--- Üretilen Sayı Listesi ---")
for sayi in sonuc_listesi:
    print(sayi)