# Ders 12 — QMainWindow ve merkezi widget

26 Aralık 2026 · AI destekli özgün eğitim içeriği.

## Amaç
QWidget ile QMainWindow farkını kavramak ve merkezi içerik alanına layout kurmak. QMainWindow kendi iç yerleşimine sahiptir; setLayout doğrudan ana pencereye uygulanmaz. Menü, araç ve durum çubukları sonraki dersin konusudur.

| API | Görev |
|---|---|
| QMainWindow() | Ana uygulama penceresi oluşturur. |
| setCentralWidget(widget) | QWidget türevi nesneyi merkez yapar; sahipliği devralır. |
| centralWidget() | Mevcut merkezi widget'ı döndürür; yoksa None. |
| QVBoxLayout(panel) | Panel üzerine dikey yerleşim kurar. |
| resize(w, h) | Başlangıç boyutunu piksel cinsinden ayarlar. |

## Çalıştırma
Daily_PyQt5 dizininde bağımlılıkları kur: `python -m pip install -r requirements.txt`.
Ders klasöründe:
- `python lesson.py`: Örnek al düğmesi 5.00 V gösterir.
- `python examples.py 1`: Tek QLabel merkezi içerik olur; terminalde QLabel yazılır.
- `python examples.py 2`: 5 V ve 0.2 A ile hesapla düğmesi 1.00 W gösterir.

25 dakika: 5 dk API, 5 dk temel ders, 10 dk örnekler, 5 dk alıştırma.
Gerçek GUI ve otomatik sözdizimi testi bu yayımlama sırasında yapılmadı.

## Kaynaklar
- Riverbank: https://www.riverbankcomputing.com/static/Docs/PyQt5/
- Qt 5.15: https://www.qthub.com/static/doc/qt5/qtwidgets/qmainwindow.html
- Florida State University, Qt ders notları s.29: https://www.cs.fsu.edu/~jayarama/python2sp22/Slides/Qt.pdf#page=29
- Python sys: https://docs.python.org/3/library/sys.html
