# Ders 05 – QComboBox
18 Aralık 2026 · 25 dakika · AI destekli özgün eğitim içeriği.

QComboBox, çok sayıda seçenekten birini seçmek için kullanılır. Bugün ölçüm kanalı ve birim seçimi yapacağız; gerçek donanım bağlantısı yoktur.

| API | Görev |
|---|---|
| QComboBox(parent) | Açılır liste oluşturur. |
| addItem(text, userData) | Görünen metni ve isteğe bağlı arka plan verisini ekler. |
| addItems(texts) | String listesini ekler. |
| currentText() | Seçili metni döndürür. |
| currentIndex() | Sıfırdan başlayan sıra numarasını döndürür; seçim yoksa -1. |
| currentData() | Seçili öğeye bağlı veriyi döndürür. |
| setCurrentIndex(index) | Program üzerinden seçim yapar. |
| currentIndexChanged[int] | İndeks değişince kullanıcı veya program kaynaklı değişimi bildirir. |
| currentTextChanged | Görünen metin değişince yeni metni bildirir. |
| activated[int] | Kullanıcı seçim yaptığında, aynı öğeyi tekrar seçse bile bildirim verebilir. |
| clear() | Tüm öğeleri siler. |

## Çalıştırma
Önce Daily_PyQt5 altında python -m pip install -r requirements.txt çalıştır. Bu ders klasöründe:

```bash
python lesson.py
python examples.py 1
python examples.py 2
python examples.py 3
```

Temel uygulamada kanal seçimi etiketi günceller. Örnek 1 varsayılan seçim, örnek 2 listeyi temizleme ve yeniden doldurma, örnek 3 sayısal birim katsayısını userData ile saklama üzerinedir. Son örnekte sabit 0.005 A değeri A, mA veya µA olarak gösterilir.

Önemli: indeks bir kimlik değildir; liste sırası değişebilir. Kalıcı anlamı olan değerleri userData ile sakla. Sinyali bağlamadan önce sonuç etiketini oluştur; ilk görünümü ayrıca güncelle.

## Kaynaklar
- [Qt 5.15 QComboBox dokümantasyon aynası](https://qthub.com/static/doc/qt5/qtwidgets/qcombobox.html)
- [Riverbank PyQt5 resmi dokümantasyonu](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Python sys](https://docs.python.org/3/library/sys.html)
- [USC Qt ders notu, s.43 (C++ Qt; kavramsal ek okuma)](https://ee.usc.edu/~redekopp/cs104/slides/L15_Qt.pdf#page=43)
- [Python GUIs PyQt5 widgets](https://www.pythonguis.com/tutorials/pyqt-basic-widgets/)

GUI ve Python sözdizimi çalıştırma testi yapılmadı.
