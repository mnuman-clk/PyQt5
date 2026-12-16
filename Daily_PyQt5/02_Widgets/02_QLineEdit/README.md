# Ders 03 – QLineEdit

Hedef: 25 dakikada tek satırlı veri girişi, metin okuma ve temel doğrulama. AI destekli özgün eğitim içeriği.

| API | Görev |
|---|---|
| QLineEdit(parent) | Tek satırlı giriş alanı; parent sahip pencere. |
| text() | Girilen değeri Python str olarak döndürür; sayı yazılsa bile str döner. |
| setText(str) | Gerçek giriş değerini değiştirir. |
| setPlaceholderText(str) | Alan boşken ipucu gösterir; text() sonucuna dahil değildir. |
| clear() | Giriş değerini boşaltır. |
| setMaxLength(int) | Karakter sayısını sınırlar; sayısal doğrulama yapmaz. |
| returnPressed | Enter ile tetiklenen sinyal. |
| textChanged | Program veya kullanıcı metni değiştirdiğinde yeni metni gönderir. |

## Çalıştırma
Daily_PyQt5 içinde python -m pip install -r requirements.txt; sonra bu ders klasöründe:
```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```
Temel ders: cihaz adı gir, Enter veya butonla göster, temizle ya da varsayılan değer yükle.
Örnek 1: canlı karakter sayacı. Örnek 2: iki girişten cihaz etiketi. Örnek 3: girilen gerilim ve dirençten Ohm kanunu ile akım hesaplama; geçersiz, sonsuz veya sıfır direnç girişlerini reddeder. Gerçek donanım yoktur.
Sayı dönüşümü için float kullanılır; ValueError yakalanır. Ondalık ayırıcı olarak nokta veya tek virgül kabul edilir. QLabel yalnızca çıktı gösterir, QLineEdit veri alır.
GUI ve Python sözdizimi çalıştırma testi yapılmadı.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QLineEdit](https://doc.qt.io/archives/qt-5.15/qlineedit.html)
- [Qt 5.15 referans kopyası](https://qthub.com/static/doc/qt5/qtwidgets/qlineedit.html)
- [Python float](https://docs.python.org/3/library/functions.html#float)
- [Python math.isfinite](https://docs.python.org/3/library/math.html#math.isfinite)
- [UPI YAI ders notu, QLineEdit](https://dosen.upi-yai.ac.id/v5/dokumen/materi/050056/212_20251217085919_Pert%2013%20LayOut%20PYQT5.pdf#page=12)
