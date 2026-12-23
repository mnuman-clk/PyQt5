# Ders 10 — Yerleşik sinyaller ve slotlar

23 Aralık 2026. AI destekli, özgün eğitim içeriği.

## Amaç
Olay tabanlı programlamada gönderici, sinyal ve alıcı arasındaki ilişkiyi kurmak. Özel sinyaller sonraki derste.

## API
- `clicked(bool)`: düğme tıklandığında seçim durumunu taşır.
- `textChanged(str)`: kullanıcı veya program metni değiştirdiğinde yeni metni taşır.
- `valueChanged[int]`: QSpinBox sayısal sinyal imzasını seçer.
- `toggled(bool)`: seçim durumu değiştiğinde yeni durumu taşır.
- `connect(slot)`: çağrılabilir nesneyi bağlar; PyQt5'te bağlantı nesnesi döndürür (güncel 5.x). Varsayılan bağlantı türü AutoConnection.
- `disconnect(slot)`: belirtilen bağlantıyı kaldırır; bağlantı yoksa hata oluşabilir.
- Slot, sinyalin fazladan argümanlarını kullanmayabilir. connect(self.refresh) doğrudur; connect(self.refresh()) fonksiyonu hemen çağırır.
- Aynı sinyal birden fazla slota, bir slot birden fazla sinyale bağlanabilir. Aynı bağlantıyı tekrar eklemek tekrarlı çağrıya neden olabilir.

## Çalıştırma
Daily_PyQt5 klasöründe python -m pip install -r requirements.txt, ardından bu ders klasöründe:

    python lesson.py
    python examples.py 1
    python examples.py 2
    python examples.py 3

Beklenen: sayaç artar ve sıfırlanır; örnek 1 metni yansıtır ve konsola yazar; örnek 2 başlangıçta 5 mA gösterir; örnek 3 kayıt seçiliyken son örnek kaydını günceller, seçim kaldırıldığında sayaç çalışmaya devam eder fakat kayıt değişmez.

25 dakika: 5 dk API, 5 dk temel uygulama, 10 dk örnekler, 5 dk alıştırma. GUI ve otomatik sözdizimi testi bu yayında gerçekleştirilmedi.

## Kaynaklar
- [Riverbank PyQt5 referansı](https://www.riverbankcomputing.com/static/Docs/PyQt5/signals_slots.html)
- [PyQt5 referans metni aynası](https://docs.huihoo.com/pyqt/PyQt5/signals_slots.html)
- [Qt 5.15 Signals & Slots (dokümantasyon aynası)](https://qthub.com/static/doc/qt5/qtcore/signalsandslots.html)
- [Python sys.argv](https://docs.python.org/3/library/sys.html#sys.argv)
- [Marburg Üniversitesi, Qt olay işleme (C++ kavramsal okuma)](https://www.mathematik.uni-marburg.de/~thormae/lectures/graphics1/graphics_2_4_eng_web.html)
