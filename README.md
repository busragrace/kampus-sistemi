# Akıllı Kampüs Duyuru ve Bildirim Yönetim Sistemi

**BİL 3204 — Yazılım Mimari ve Tasarımı | Final Ödevi**

---

## Kullanılan Tasarım Desenleri

### 1. Observer Pattern
`AnnouncementPublisher` → `StudentObserver` / `TeacherObserver`

Yeni bir duyuru yayımlandığında tüm aboneler otomatik `update()` alır.
Yayımcı, kimin dinlediğini bilmez — sadece `IObserver` arayüzünü kullanır.

### 2. Factory Pattern
`AnnouncementFactory` ve `NotificationFactory`

Nesne üretimi merkezi bir noktada toplanır.
Yeni duyuru/bildirim tipi eklemek için sadece factory'ye kayıt yapmak yeterlidir.

### 3. Singleton Pattern
`Logger` sınıfı — sistem genelinde TEK örnek.

Thread-safe double-checked locking ile uygulanmıştır.

---

## Mimari Yapı

```
kampus_sistemi/
├── domain/                  ← Saf iş mantığı, dış bağımlılık yok
│   ├── interfaces/
│   │   ├── observer_interfaces.py   # IObserver, IObservable
│   │   └── factory_interfaces.py   # IAnnouncement, INotification
│   └── models/
│       ├── user.py                  # Student, Teacher
│       └── announcement.py         # Exam, Event, FoodMenu, Library
│
├── application/             ← Desenleri bir araya getiren katman
│   ├── observers/
│   │   └── user_observers.py       # StudentObserver, TeacherObserver
│   └── services/
│       └── announcement_publisher.py  # AnnouncementPublisher
│
├── infrastructure/          ← Teknik altyapı
│   ├── factories/
│   │   └── announcement_factory.py # AnnouncementFactory + NotificationFactory
│   ├── notifications/
│   │   └── notification_types.py   # Email, SMS, Push
│   └── singletons/
│       └── logger.py               # Logger (Singleton)
│
└── presentation/
    └── main.py              ← Demo senaryosu — buradan çalıştır
```

---

## Çalıştırma

```bash
# Proje kökünden:
PYTHONPATH=kampus_sistemi python kampus_sistemi/presentation/main.py
```

Python 3.10+ gereklidir. Harici kütüphane kullanılmamıştır.

---

## Senaryo Akışı

1. 2 öğrenci + 1 öğretmen sisteme eklenir
2. Bildirim tercihleri belirlenir (email / sms / push)
3. Yönetici **4 farklı duyuru** oluşturur
4. `AnnouncementFactory` uygun nesneyi üretir
5. `AnnouncementPublisher` tüm abonelere bildirir
6. `StudentObserver` yalnızca sınav ve etkinlik duyurularını iletir
7. `TeacherObserver` tüm duyuruları iletir
8. `NotificationFactory` tercih edilen kanalı (email/sms/push) seçer
9. Singleton doğrulaması: `Logger() is Logger() → True`
