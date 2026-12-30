# Ders 16 – QFileDialog

AI destekli, özgün eğitim içeriği. Hedef: 25 dakika. PyQt5 / Qt 5.

## Amaç
Ölçüm dosyası, birden fazla CSV, çalışma klasörü ve rapor hedefi seçmek. Bu ders yalnızca yol seçer; dosya okuma/yazma ileride ele alınacaktır.

## API
| Metot | Dönüş |
|---|---|
| getOpenFileName | (str, str): yol, filtre |
| getOpenFileNames | (list[str], str): yollar, filtre |
| getSaveFileName | (str, str): hedef, filtre |
| getExistingDirectory | str: klasör yolu |

İlk parametre parent (sahip pencere), ikinci caption (başlık), üçüncü directory (başlangıç dizini veya önerilen dosya adı), dördüncü filter (dosya metotlarında uzantı deseni). Filtreler ;; ile ayrılır. İkinci dönüş değeri bool değildir! İptalde boş yol veya boş liste kontrol edilir. Filtre içerik doğrulaması değildir; kaydetme diyaloğu tek başına dosya yazmaz.

## Çalıştırma
```bash
python lesson.py
python examples.py 1
python examples.py 2
```
Beklenen: seçilen yol veya yollar etikette görünür; Cancel önceki sonucu korur. Örnek 1 klasör seçer, örnek 2 çoklu CSV ve rapor hedefi seçer.

## Kaynaklar
- [Riverbank PyQt5](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 QFileDialog](https://doc.qt.io/archives/qt-5.15/qfiledialog.html)
- [University of Exeter – PyQt](https://exeter-data-analytics.github.io/python-data/pyqt.html)
- [Python veri yapıları](https://docs.python.org/3/tutorial/datastructures.html)

GUI ve otomatik sözdizimi testi bu yayında yapılmadı.
