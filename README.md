# ucus-verisi-analizcisi

Uçuş verisi analiz projesi. Gürültülü barometre verisinden uçuş özetini çıkarıyor, hız ile motor yanma bitişini hesaplıyor ve gerçek zamanlı apogee tespiti yapıyor.

## Dosyalar

- `veriuret.py`: Simülasyon verisini (`ucus.csv`) oluşturan script.
- `ucus_analiz.py`: Veriyi okuyup analiz eden ve grafiği (`ucus_analizi.png`) çizen ana kod.

## Nasıl Çalıştırılır?

Gerekli kütüphaneleri kurun:
```bash
pip install numpy pandas matplotlib
```

Önce uçuş verisini üretin, ardından analizi çalıştırın:
```bash
python3 veriuret.py
python3 ucus_analiz.py
```
Kod çalıştığında özet sonuçlar terminale yazdırılır ve grafik `ucus_analizi.png` olarak kaydedilir.

## Apogee Nasıl Bulundu?

- **Gürültü Filtreleme:** Ham veride +-3 metrelik sensör gürültüsü olduğu için doğrudan `max()` almak yanıltıcı oluyor; tepe noktasında roket zaten yavaşlamışken gelen anlık bir gürültü sıçraması gerçek zirveden daha yüksek çıkabiliyor. Bunu önlemek için her noktanın 7 adım gerisi ve 7 adım ilerisindeki toplam 15 ölçümün (`yarim_pencere = 7`) ortalamasını alan bir hareketli ortalama kullandım ve apogee'yi bu temizlenmiş veriden buldum.
- **Pencere Boyutu:** Pencere boyutunu çok büyütürsem tepe noktası biraz basıklaşıyor ve irtifa olduğundan biraz düşük çıkıyor; çok küçültürsem de özellikle türevle hesaplanan hız grafiğinde dalgalanma kalıyor.
- **Hız ve Yanma Bitişi:** Filtrelenmiş irtifanın zamana göre değişiminden hızı hesapladım. İtki bittiği an roket yavaşlamaya başladığı için hızın en yüksek olduğu anı motor yanma bitişi olarak aldım.

## Gerçek Zamanlı Tespitte Erken Tetiklemeyi Nasıl Önledim?

`gercek_zamanli_apogee_tespit` fonksiyonu veriyi satır satır alıyor ve sonraki satırlara hiç bakmıyor. Gürültü yüzünden erken karar vermemek için üç şart koydum:

1. **Son 10 Ölçüm Ortalaması:** Anlık tekil sıçramaları yumuşatmak için sadece geçmiş son 10 verinin ortalamasını takip ettim.
2. **30 Metre Emniyet Kilidi:** Rampada veya kalkışın hemen başında gürültü yüzünden yanlış tetikleme olmaması için 30 metre geçilene kadar sistemi pasif tuttum.
3. **2.5 Metre Düşüş + 5 Onay Sayacı:** O ana kadar görülen en yüksek ortalamadan en az `2.5 m` aşağı inilmesini ve bu düşüşün **üst üste 5 ölçüm** boyunca devam etmesini şart koştum. Anlık gürültülerde sayaç sıfırlandığı için sadece roket gerçekten alçalmaya başladığında `"apogee geçildi"` kararı veriyor.

## Örnek Çıktı

```text
--------------------------------------------------
ROKET UÇUŞ ÖZETİ
--------------------------------------------------
Filtreli Apogee İrtifası : 721.08 m
Apogee Zamanı            : 12.1 s
Ham Veri Max (Gürültülü) : 725.51 m (@ 11.75 s)
Maksimum Hız             : 137.16 m/s
Motor Yanma Bitişi       : 3.75 s
Gerçek Zamanlı Apogee    : 13.0 s anında tespit edildi
--------------------------------------------------
```
