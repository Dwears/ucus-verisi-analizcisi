import pandas as pd
import matplotlib.pyplot as plt


def veriyi_oku(dosya_yolu):
    veri = pd.read_csv(dosya_yolu)
    zamanlar = list(veri["t"])
    irtifalar = list(veri["altitude_m"])
    return zamanlar, irtifalar


def hareketli_ortalama_hesapla(irtifalar, yarim_pencere=7):
    filtreli = []
    n = len(irtifalar)

    for i in range(n):
        baslangic = i - yarim_pencere
        bitis = i + yarim_pencere

        if baslangic < 0:
            baslangic = 0
        if bitis >= n:
            bitis = n - 1

        toplam = 0.0
        adet = 0
        for j in range(baslangic, bitis + 1):
            toplam = toplam + irtifalar[j]
            adet = adet + 1

        filtreli.append(toplam / adet)

    return filtreli


def apogee_bul(zamanlar, irtifalar):
    en_yuksek_irtifa = irtifalar[0]
    en_yuksek_zaman = zamanlar[0]

    for i in range(len(irtifalar)):
        if irtifalar[i] > en_yuksek_irtifa:
            en_yuksek_irtifa = irtifalar[i]
            en_yuksek_zaman = zamanlar[i]

    return en_yuksek_irtifa, en_yuksek_zaman


def hiz_hesapla(zamanlar, irtifalar):
    hizlar = [0.0]

    for i in range(1, len(irtifalar)):
        yol_farki = irtifalar[i] - irtifalar[i - 1]
        zaman_farki = zamanlar[i] - zamanlar[i - 1]
        hizlar.append(yol_farki / zaman_farki)

    return hizlar


def maks_hiz_bul(zamanlar, hizlar):
    maks_hiz = hizlar[0]
    maks_hiz_zamani = zamanlar[0]

    for i in range(len(hizlar)):
        if hizlar[i] > maks_hiz:
            maks_hiz = hizlar[i]
            maks_hiz_zamani = zamanlar[i]

    return maks_hiz, maks_hiz_zamani


def gercek_zamanli_apogee_tespit(zamanlar, ham_irtifalar):
    son_olcumler = []
    pencere = 10
    en_yuksek = 0.0
    dusus_sayaci = 0

    for i in range(len(ham_irtifalar)):
        anlik_zaman = zamanlar[i]
        anlik_irtifa = ham_irtifalar[i]

        son_olcumler.append(anlik_irtifa)
        if len(son_olcumler) > pencere:
            son_olcumler.pop(0)

        toplam = 0.0
        for deger in son_olcumler:
            toplam = toplam + deger
        anlik_ortalama = toplam / len(son_olcumler)

        if anlik_ortalama > en_yuksek:
            en_yuksek = anlik_ortalama
            dusus_sayaci = 0
        elif en_yuksek > 30.0 and (en_yuksek - anlik_ortalama) >= 2.5:
            dusus_sayaci = dusus_sayaci + 1
        else:
            dusus_sayaci = 0

        if dusus_sayaci >= 5:
            return anlik_zaman, anlik_ortalama

    return None, None


def grafik_ciz(zamanlar, ham_irtifalar, filtreli_irtifalar, hizlar,
               apogee_zamani, apogee_irtifa, yanma_bitisi, rt_zaman, rt_irtifa):
    plt.figure(figsize=(10, 7))

    plt.subplot(2, 1, 1)
    plt.plot(zamanlar, ham_irtifalar, color="lightgray", label="Ham Veri (Gürültülü)")
    plt.plot(zamanlar, filtreli_irtifalar, color="blue", label="Hareketli Ortalama")
    plt.scatter([apogee_zamani], [apogee_irtifa], color="red", s=80, zorder=5,
                label=f"Apogee ({round(apogee_irtifa, 1)} m @ {round(apogee_zamani, 2)} s)")

    if rt_zaman is not None:
        plt.scatter([rt_zaman], [rt_irtifa], color="green", marker="v", s=90, zorder=5,
                    label=f"Gerçek Zamanlı Karar (@ {round(rt_zaman, 2)} s)")

    plt.ylabel("İrtifa (m)")
    plt.title("Roket Uçuş Verisi Analizi")
    plt.grid(True)
    plt.legend()

    plt.subplot(2, 1, 2)
    plt.plot(zamanlar, hizlar, color="green", label="Dikey Hız (m/s)")
    plt.axvline(yanma_bitisi, color="purple", linestyle="--",
                label=f"Tahmini Motor Yanma Bitişi (~{round(yanma_bitisi, 2)} s)")
    plt.xlabel("Zaman (s)")
    plt.ylabel("Hız (m/s)")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.savefig("ucus_analizi.png", dpi=150)
    plt.show()


def main():
    zamanlar, ham_irtifalar = veriyi_oku("ucus.csv")
    filtreli_irtifalar = hareketli_ortalama_hesapla(ham_irtifalar, yarim_pencere=7)

    apogee_irtifa, apogee_zamani = apogee_bul(zamanlar, filtreli_irtifalar)
    ham_apogee_irtifa, ham_apogee_zamani = apogee_bul(zamanlar, ham_irtifalar)

    hizlar = hiz_hesapla(zamanlar, filtreli_irtifalar)
    maks_hiz, yanma_bitisi = maks_hiz_bul(zamanlar, hizlar)

    rt_zaman, rt_irtifa = gercek_zamanli_apogee_tespit(zamanlar, ham_irtifalar)

    print("--------------------------------------------------")
    print("ROKET UÇUŞ ÖZETİ")
    print("--------------------------------------------------")
    print("Filtreli Apogee İrtifası :", round(apogee_irtifa, 2), "m")
    print("Apogee Zamanı            :", round(apogee_zamani, 2), "s")
    print("Ham Veri Max (Gürültülü) :", round(ham_apogee_irtifa, 2), "m (@", round(ham_apogee_zamani, 2), "s)")
    print("Maksimum Hız             :", round(maks_hiz, 2), "m/s")
    print("Motor Yanma Bitişi       :", round(yanma_bitisi, 2), "s")
    if rt_zaman is not None:
        print("Gerçek Zamanlı Apogee    :", round(rt_zaman, 2), "s anında tespit edildi")
    print("--------------------------------------------------")

    grafik_ciz(zamanlar, ham_irtifalar, filtreli_irtifalar, hizlar,
               apogee_zamani, apogee_irtifa, yanma_bitisi, rt_zaman, rt_irtifa)

if __name__ == "__main__":
    main()