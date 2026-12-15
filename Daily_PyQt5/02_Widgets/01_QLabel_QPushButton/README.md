# Ders 02 – QLabel ve QPushButton (15 Aralık 2026)

Hedef: 20–30 dakikada bilgi gösteren etiket, komut butonu ve basit tıklama bağlantısı oluşturmak. AI destekli özgün eğitim içeriğidir.

## Temel mantık
QLabel kullanıcıya bilgi gösterir; QPushButton kullanıcıdan komut alır. Parent olarak pencereyi vermek elemanı pencerenin çocuğu yapar. Bugün sabit koordinat kullanıyoruz; esnek yerleşim Layout modülünde, sinyal ayrıntıları Signals and Slots modülünde anlatılacak.

| API | Görev |
|---|---|
| QLabel(text, parent) | Metin gösteren eleman oluşturur. |
| QPushButton(text, parent) | Komut butonu oluşturur. |
| setGeometry(x, y, w, h) | Konum ve boyutu mantıksal piksel cinsinden belirler. |
| setText(text) | Gösterilen metni değiştirir. |
| clicked.connect(callback) | Tıklamada çalışacak fonksiyonu kaydeder; callback sonuna parantez ekleme. |
| setEnabled(bool) | Elemanın kullanılabilirliğini değiştirir. |

## Çalıştırma
Daily_PyQt5 klasöründe daha önce kurulmadıysa python -m pip install -r requirements.txt çalıştır. Sonra ders klasöründe:
```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```
Beklenen: temel panelde tıklayınca durum yazısı değişir. Örnek 1 mesaj gösterir, örnek 2 sayar ve sıfırlar, örnek 3 üç sabit gerilim değerini sırayla gösterir ve sonrasında ölçüm butonunu devre dışı bırakır. Sıfırlama tekrar ölçüm sağlar. Gerçek donanım kullanılmaz.

GUI ve Python sözdizimi çalışma testi bu yayından önce gerçekleştirilmedi.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QLabel](https://doc.qt.io/archives/qt-5.15/qlabel.html)
- [Qt 5.15 QPushButton](https://doc.qt.io/archives/qt-5.15/qpushbutton.html)
- [Qt Wiki – QPushButton](https://wiki.qt.io/How_to_USe_QPushButton)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [Python sınıfları](https://docs.python.org/3/tutorial/classes.html)
- [Üniversite ders materyali – UPI YAI, PyQt5 widgets](https://dosen.upi-yai.ac.id/v5/dokumen/materi/050056/212_20251217085919_Pert%2013%20LayOut%20PYQT5.pdf#page=5)
