# Ders 15 — QInputDialog

AI destekli, özgün PyQt5 eğitim içeriği. Hedef: 25 dakika.

## Amaç
Açılır diyalogdan tek değer almak ve iptal durumunda eski veriyi korumak. Örnekler fiziksel donanıma bağlı değildir.

## API
| Metot | Parametreler (sırasıyla) | Dönüş |
|---|---|---|
| getText | parent, title, label, echo mode, text | (str, bool) |
| getInt | parent, title, label, value, min, max, step | (int, bool) |
| getDouble | parent, title, label, value, min, max, decimals | (float, bool) |
| getItem | parent, title, label, items, current, editable | (str, bool) |

parent pencerenin sahibi, title başlık, label giriş açıklamasıdır. value başlangıç değeri, min/max sınırlar, step tam sayı artış adımı, decimals ondalık basamak sayısıdır. current sıfır tabanlı seçenek indeksi, editable serbest metin girişine izin verir. QLineEdit.Normal metni görünür tutar. PyQt5 iki elemanlı tuple döndürür: value, ok. Sıfır geçerli bir değer olabilir; if value yerine if ok kullan.

## Çalıştırma
```bash
python lesson.py
python examples.py 1
python examples.py 2
```
İlk uygulamada referans gerilimi yalnızca OK ile değişir. Örnek 1 kanal adı alır, örnek 2 örnek sayısı, ölçüm türü ve sabit simülasyon değeri alır. İptal edildiğinde işlem durur. 0 V geçerli kabul edilir.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QInputDialog referansı (ayna)](https://www.qthub.com/static/doc/qt5/qtwidgets/qinputdialog.html)
- [Python tuple ve sequence unpacking](https://docs.python.org/3/tutorial/datastructures.html)
- [PyQt5 diyalog örnekleri](https://zetcode.com/gui/pyqt5/dialogs/)

Otomatik sözdizimi ve GUI testi yapılmadı. Üniversiteye ait konuya özgü kaynak doğrulanamadı.
