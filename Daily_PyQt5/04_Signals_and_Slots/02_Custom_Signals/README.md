# Ders 11 — Özel sinyaller
AI destekli eğitim içeriği. Amaç: ölçüm üreticisini arayüzden ayırmak.
 
| API | Açıklama |
|---|---|
| QObject(parent) | Qt nesnesi; parent yaşam döngüsünü yönetir. |
| pyqtSignal(float) | Sınıf seviyesinde float taşıyan sinyal tanımlar. |
| pyqtSignal(str, float) | İki argüman taşır. |
| emit(value) | Bağlı slotlara değer iletir. |
| connect(slot) | Çağrılabilir alıcıyı bağlar; parantezsiz verilir. |
| @pyqtSlot(float) | Metodu Qt meta-nesne sistemine float alan slot olarak kaydeder; çoğu Python slotu için isteğe bağlıdır. |

Aynı thread içinde varsayılan AutoConnection doğrudan çalışır. Kuyruklu bağlantılar için alıcı olay döngüsü gerekir. Sinyal bir dönüş değeri almak için kullanılmaz.

## Çalıştırma
```bash
python lesson.py
python examples.py 1
python examples.py 2
```
PyQt5 kurulu olmalıdır. Düğmeye basınca 5.00 V görünür. Örnek 1 konsolda 5.00 V; örnek 2 kanal A, 12.00 V ve Yüksek durumunu gösterir. Fiziksel donanım yoktur. GUI ve otomatik sözdizimi testi yapılmadı.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/signals_slots.html)
- [PyQt5 dokümantasyon kaynak metni](https://github.com/baoboa/pyqt5/blob/master/doc/sphinx/signals_slots.rst)
- [Qt 5.15](https://doc.qt.io/archives/qt-5.15/signalsandslots.html)
- [ENIB ders notu, s.25](https://web.enib.fr/~nedelec/docs/poly/ihm_pyqt.pdf#page=25)
- [Python sys](https://docs.python.org/3/library/sys.html)
