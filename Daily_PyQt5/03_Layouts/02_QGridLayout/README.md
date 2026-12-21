# Ders 08 — QGridLayout (21 Aralık 2026)

AI destekli özgün eğitim içeriği. Hedef: 25 dakikada satır-sütun düzeni, birleşik hücre ve esnek boyutlandırma öğrenmek.

QGridLayout, QWidget içindeki elemanların koordinatlarını otomatik yönetir. İlk hücre (0, 0); önce satır, sonra sütun yazılır. Qt 5 API'si kullanılır.

| API | Görev |
|---|---|
| QGridLayout(parent) | Parent pencereye ana layout kurar. |
| addWidget(widget, row, column) | Tek hücreye eleman yerleştirir. |
| addWidget(widget, row, column, rowSpan, columnSpan) | Başlangıç hücresinden belirtilen sayıda satır ve sütunu kaplar. |
| setColumnStretch(column, stretch) | Sütunun göreli büyüme ağırlığı. |
| setRowStretch(row, stretch) | Satırın göreli büyüme ağırlığı. |
| setHorizontalSpacing(px) | Sütunlar arası boşluk. |
| setVerticalSpacing(px) | Satırlar arası boşluk. |

Stretch kesin boyut oranı değildir; minimum boyut ve size policy de etkilidir. Hücreleri yanlışlıkla üst üste bindirmemeye dikkat et.

## Çalıştırma
Önce Daily_PyQt5 dizininde python -m pip install -r requirements.txt çalıştır. Bu ders dizininde:

```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```

Beklenen: temel panelde sonuç etiketi iki sütuna yayılır; düğmeler simüle ölçümü gösterir veya temizler. Örnek 1 altı kanal etiketi, örnek 2 birleşik hücreler, örnek 3 Ohm kanunu hesaplayıcısı gösterir (5 V / 1000 Ω = 5 mA). Pencereyi yeniden boyutlandırarak farkı incele.

Test durumu: Python sözdizimi ve GUI çalışma testi gerçekleştirilmedi.

## Kaynaklar
- [Qt 5.15 QGridLayout dokümantasyon aynası](https://www.qthub.com/static/doc/qt5/qtwidgets/qgridlayout.html)
- [Qt 5 Basic Layouts örneği](https://qthub.com/static/doc/qt5/qtwidgets/qtwidgets-layouts-basiclayouts-example.html)
- [City College of New York — Qt Widgets eğitim notu, s.17 (C++ kavramsal ek okuma)](https://www-cs.ccny.cuny.edu/~wolberg/qt/lectures2/04-widgets/04-widgets.pdf#page=17)
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Python sys](https://docs.python.org/3/library/sys.html)
