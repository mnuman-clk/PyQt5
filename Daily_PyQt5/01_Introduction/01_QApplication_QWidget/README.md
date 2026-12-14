# Ders 01 – QApplication ve QWidget

Hedef (20–30 dk): boş pencere oluşturmak, olay döngüsünü ve pencere nesnesini ayırt etmek.

## Neden bu kütüphaneler?
- `sys`: Python standart kütüphanesi; komut satırı argümanlarını almak ve çıkış kodunu işletim sistemine iletmek için.
- `PyQt5.QtWidgets`: Qt 5 masaüstü arayüz elemanlarının Python karşılığı; uygulama altyapısı ve pencere oluşturmak için.

| API | Parametre / görev |
|---|---|
| QApplication(argv) | Argüman listesi; Qt uygulamasının altyapısını kurar. QWidget öncesinde bir kez oluşturulur. |
| QWidget() | Üst nesne verilmediğinde bağımsız pencere oluşturur. |
| setWindowTitle(str) | Başlık metni. |
| resize(w, h) | Genişlik ve yükseklik, Qt mantıksal piksel biriminde. |
| move(x, y) | Pencerenin ekran üzerindeki konumunu ayarlar; pencere yöneticisi son konumu değiştirebilir. |
| setFixedSize(w, h) | Kullanıcının boyutu değiştirmesini engeller. |
| setGeometry(x, y, w, h) | Konum ve boyutu birlikte ayarlar. |
| show() | Pencereyi görünür yapar. |
| exec_() | Olay döngüsünü başlatır; çıkışta tamsayı durum kodu döndürür. |
| sys.exit(code) | Durum koduyla Python programını sonlandırır. |

## Çalıştırma
Önce Daily_PyQt5 klasöründe `python -m pip install -r requirements.txt` çalıştır. Sonra bu ders klasöründe:

```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```

Beklenen: ilk kod boş 500×300 pencere, örnekler sırasıyla sabit boyutlu pencere, konumlandırılmış pencere ve sınıf tabanlı ölçüm paneli açar. Pencereyi kapatınca normal koşullarda uygulama sona erer.

Olay döngüsü: QApplication → QWidget → show → exec_ → işletim sistemi olayları → çıkış. Döngü, tıklama ve yeniden çizim gibi olayları işler; bir while döngüsü yazmak gerekmez.

GUI çalışma testi gerçekleştirilmedi.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QApplication arşiv dokümantasyonu](https://doc.qt.io/archives/qt-5.15/qapplication.html)
- [Qt 5.15 QWidget arşiv dokümantasyonu](https://doc.qt.io/archives/qt-5.15/qwidget.html)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [Python sınıfları](https://docs.python.org/3/tutorial/classes.html)
- [Florida State University – Basic PyQt](https://www.cs.fsu.edu/~jayarama/python2sp22/Slides/Qt.pdf)

Özgün AI destekli eğitim örnekleri.
