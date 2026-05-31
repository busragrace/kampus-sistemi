"""
Akıllı Kampüs Duyuru ve Bildirim Yönetim Sistemi
=================================================
BİL 3204 — Final Ödevi Demo Senaryosu

Kullanılan Tasarım Desenleri:
  ✔ Observer Pattern : AnnouncementPublisher → StudentObserver / TeacherObserver
  ✔ Factory Pattern  : AnnouncementFactory + NotificationFactory
  ✔ Singleton Pattern: Logger (sistem genelinde tek örnek)

Senaryo Adımları:
  1. Kullanıcılar sisteme eklenir
  2. Bildirim tercihleri belirlenir
  3. Yönetici yeni duyurular oluşturur
  4. Factory duyuru nesnesini üretir
  5. Observer zinciri devreye girer
  6. Factory bildirim kanalını üretir
  7. Bildirimler konsolda görüntülenir
"""

import sys
import os

# Proje kökünü Python yoluna ekle (paket importları için)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from domain.models.user import Student, Teacher
from application.observers.user_observers import StudentObserver, TeacherObserver
from application.services.announcement_publisher import AnnouncementPublisher
from infrastructure.singletons.logger import Logger


def separator(title: str = "") -> None:
    width = 60
    if title:
        print(f"\n{'═' * width}")
        print(f"  {title}")
        print(f"{'═' * width}")
    else:
        print(f"{'─' * width}")


def main() -> None:
    log = Logger()

    separator("1. SİSTEM BAŞLATILIYOR")
    log.info("Kampüs Duyuru Sistemi başlatıldı.")

    # -------------------------------------------------------
    # ADIM 1: Kullanıcıları oluştur
    # -------------------------------------------------------
    separator("2. KULLANICILER EKLENİYOR")

    ali = Student(
        user_id="S001",
        name="Ali Yılmaz",
        email="ali.yilmaz@ogrenci.edu.tr",
        phone="5551234567",
        student_number="20210001",
        department="Bilgisayar Mühendisliği",
        preferred_channels=["email", "sms"],   # E-posta + SMS tercih eder
    )

    zeynep = Student(
        user_id="S002",
        name="Zeynep Kaya",
        email="zeynep.kaya@ogrenci.edu.tr",
        phone="5559876543",
        student_number="20210042",
        department="Yazılım Mühendisliği",
        preferred_channels=["push"],            # Sadece mobil bildirim
    )

    prof_ayse = Teacher(
        user_id="T001",
        name="Ayşe Demir",
        email="a.demir@akademik.edu.tr",
        phone="5550001122",
        title="Prof. Dr.",
        department="Bilgisayar Mühendisliği",
        preferred_channels=["email"],
    )

    log.info(f"Kullanıcı eklendi → {ali}")
    log.info(f"Kullanıcı eklendi → {zeynep}")
    log.info(f"Kullanıcı eklendi → {prof_ayse}")

    # -------------------------------------------------------
    # ADIM 2: Observer'ları oluştur ve publisher'a abone et
    # -------------------------------------------------------
    separator("3. ABONELIKLER TANIMLANIYOR")

    publisher = AnnouncementPublisher()

    ali_observer    = StudentObserver(ali)
    zeynep_observer = StudentObserver(zeynep)
    ayse_observer   = TeacherObserver(prof_ayse)

    publisher.subscribe(ali_observer)
    publisher.subscribe(zeynep_observer)
    publisher.subscribe(ayse_observer)

    log.info(f"Toplam abone: {publisher.subscriber_count}")

    # -------------------------------------------------------
    # ADIM 3: Sınav duyurusu yayımla
    #   → Factory devrede: AnnouncementFactory.create("exam", ...)
    #   → Observer devrede: her abone update() alır
    #   → Notification Factory: tercih edilen kanal seçilir
    # -------------------------------------------------------
    separator("4. SINAV DUYURUSU YAYIMLANIYOR")

    publisher.publish(
        "exam",
        title="BİL3204 Vize Tarihi Değişti",
        content="Yazılım Mimari dersi vizesi 20 Mayıs'tan 27 Mayıs'a ertelendi.",
        author="Öğrenci İşleri",
        exam_date="27.05.2025",
        location="D Blok - 102"
    )

    # -------------------------------------------------------
    # ADIM 4: Yemekhane menüsü — öğrenciler bu tipi görmez
    # -------------------------------------------------------
    separator("5. YEMEKHANE MENÜSÜ YAYIMLANIYOR  (öğrenciler atlar)")

    publisher.publish(
        "food_menu",
        title="Haftalık Yemekhane Menüsü",
        content="Pazartesi: Mercimek çorbası, tavuk ızgara. Salı: Domates çorbası, köfte.",
        author="Yemekhane Müdürlüğü",
        menu_date="19-23 Mayıs 2025"
    )

    # -------------------------------------------------------
    # ADIM 5: Seminer etkinliği — öğrenciler de görür
    # -------------------------------------------------------
    separator("6. SEMİNER ETKİNLİĞİ DUYURULUYOR")

    publisher.publish(
        "event",
        title="Yapay Zeka ve Geleceği Semineri",
        content="Misafir konuşmacı: Dr. Mehmet Arslan — Giriş ücretsizdir.",
        author="Akademik Birim",
        event_date="22.05.2025 14:00",
        venue="Konferans Salonu A-1"
    )

    # -------------------------------------------------------
    # ADIM 6: Kütüphane duyurusu
    # -------------------------------------------------------
    separator("7. KÜTÜPHANE DUYURUSU")

    publisher.publish(
        "library",
        title="Kütüphane Çalışma Saatleri Güncellendi",
        content="Sınav dönemi boyunca kütüphane 24 saat açık olacaktır.",
        author="Kütüphane Müdürlüğü",
        effective_date="20.05.2025"
    )

    # -------------------------------------------------------
    # ADIM 7: Özet
    # -------------------------------------------------------
    separator("8. SİSTEM ÖZETİ")

    log.info(f"Toplam yayımlanan duyuru: {len(publisher.history)}")
    for i, ann in enumerate(publisher.history, 1):
        log.info(f"  {i}. [{ann.announcement_type.value}] {ann.title}")

    # Singleton doğrulama: aynı Logger örneği mi?
    log2 = Logger()
    separator("9. SİNGLETON DOĞRULAMA")
    print(f"  Logger() is Logger() → {log is log2}")   # True olmalı

    separator()
    log.info("Sistem başarıyla tamamlandı.")


if __name__ == "__main__":
    main()
