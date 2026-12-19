# Ders 06 – QSpinBox ve QDoubleSpinBox

Hedef: 25 dakikada sınırlandırılmış sayısal giriş ve canlı hesaplama. QLineEdit'ten farklı olarak value() doğrudan sayı döndürür.

| API | Görev |
|---|---|
| QSpinBox(parent) | Tam sayı girişi |
| QDoubleSpinBox(parent) | Ondalıklı sayı girişi |
| setRange(min, max) | Alt ve üst sınır |
| setSingleStep(step) | Oklarla artış/azalış miktarı |
| setDecimals(n) | Ondalık basamak ve yuvarlama |
| setSuffix(text) | Görünen birim |
| setValue(value) | Programdan değer atama |
| value() | int veya float değer |
| valueChanged[int/float] | Değişen sayıyı ileten sinyal |

Adım miktarı elle girilen değerleri adımın katlarına zorlamaz. Ondalık hassasiyet ölçüm doğruluğu değildir. Qt yerel ayarlara göre ondalık ayırıcı gösterebilir.

## Çalıştırma
Daily_PyQt5 içinde python -m pip install -r requirements.txt; sonra ders klasöründe:

```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```

Temel uygulama 10 örnek ve 5.00 V ile açılır. Örnek 1 örnek sayısını, örnek 2 V-mV dönüşümünü, örnek 3 Ohm kanununu gösterir (5 V / 1000 Ω = 5 mA). Gerçek donanım kullanılmaz. GUI ve otomatik sözdizimi testi yapılmadı.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QSpinBox kaynak dokümantasyonu](https://third-party-mirror.googlesource.com/orbit/+/refs/heads/master/qt-everywhere-src-5.15.1/qtbase/src/widgets/widgets/qspinbox.cpp)
- [Qt 5.15 QDoubleSpinBox dokümantasyon aynası](https://www.qthub.com/static/doc/qt5/qtwidgets/qdoublespinbox.html)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [NUS Beginning Qt, s.7 (C++ kavramsal ek okuma)](https://www.comp.nus.edu.sg/~cs3249/lecture/beginning%20Qt.pdf#page=7)
- [PyQt5 Widgets](https://www.pythonguis.com/tutorials/pyqt-basic-widgets/)

AI destekli özgün eğitim içeriği.
