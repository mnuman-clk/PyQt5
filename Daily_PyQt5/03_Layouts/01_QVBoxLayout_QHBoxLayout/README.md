# Ders 07 – QVBoxLayout ve QHBoxLayout

20–30 dakika. Amaç: sabit koordinatlar yerine pencere boyutuna uyum sağlayan düzenler kurmak. AI destekli özgün eğitim içeriği.

QVBoxLayout elemanları yukarıdan aşağıya, QHBoxLayout soldan sağa (varsayılan soldan sağa arayüzde) yerleştirir. Layout görünür bir widget değildir; boyut ve konumu yönetir. Bir QWidget'e tek ana layout bağlanır, alt layout'lar addLayout ile eklenir.

| API | Görev |
|---|---|
| QVBoxLayout() / QHBoxLayout() | Dikey / yatay düzen |
| addWidget(widget, stretch=0) | Widget ekler; stretch göreli alan ağırlığıdır |
| addLayout(layout, stretch=0) | Alt düzen ekler |
| addStretch(stretch=0) | Esnek boşluk ekler |
| setSpacing(n) | Komşu öğeler arasındaki boşluk |
| setContentsMargins(l,t,r,b) | Sol, üst, sağ, alt dış boşluk |
| setLayout(layout) | Ana düzeni QWidget'e bağlar |

Stretch 1:2 kesin genişlik oranı değildir; minimum/maksimum boyutlar ve size policy de etkilidir. Layout yönetimindeki widget'lara setGeometry ile kalıcı konum vermeye çalışma.

## Çalıştırma
Daily_PyQt5 altında python -m pip install -r requirements.txt; sonra bu klasörde:
```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```
Temel uygulama: ölçüm etiketi üstte, iki düğme altta. Pencereyi büyütüp küçült. Örnek 1: dikey etiketler. Örnek 2: farklı stretch ağırlıklı kanal düğmeleri. Örnek 3: iki yatay alt düzenli sensör paneli. Veriler simülasyondur.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5 QBoxLayout](https://doc.qt.io/archives/qt-5.15/qboxlayout.html)
- [Qt 5 Layout Management](https://doc.qt.io/archives/qt-5.15/layout.html)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [Florida State University – Box Layout](https://www.cs.fsu.edu/~jayarama/python2sp22/Slides/Qt.pdf#page=39)
- [Johannes Gutenberg Üniversitesi – Python/PyQt5 yerleşimleri](https://luna.informatik.uni-mainz.de/compmod/cm1_script/01-Python-Grundlagen.md)

Otomatik sözdizimi ve GUI çalışma testi yapılmadı.
