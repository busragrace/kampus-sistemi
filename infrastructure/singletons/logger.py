"""
Logger — Singleton Pattern
----------------------------
Neden Singleton?
  Loglama altyapısı sistem genelinde TEK olmalı.
  Her sınıf ayrı Logger oluşturursa loglar dağılır, sıra bozulur.

Python'da Singleton'ı thread-safe yapmak için __new__ override kullanıyoruz.
İlk çağrıda örnek oluşturulur; sonraki çağrılarda aynı örnek döner.
"""

import logging
import threading
from datetime import datetime


class Logger:
    """
    Singleton Logger.
    Kullanım:
        log = Logger()
        log.info("Sistem başlatıldı")
    """

    _instance = None
    _lock = threading.Lock()           # Çok iş parçacıklı ortam güvenliği

    def __new__(cls) -> "Logger":
        if cls._instance is None:
            with cls._lock:            # Çift kontrol kilidi (double-checked locking)
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:          # Tekrar __init__ çalışmasını engelle
            return
        self._initialized = True

        # Python standart logging modülünü yapılandır
        self._logger = logging.getLogger("KampusSistemi")
        self._logger.setLevel(logging.DEBUG)

        # Konsol çıktısı
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter(
            "%(asctime)s [%(levelname)s] %(message)s",
            datefmt="%H:%M:%S"
        ))
        self._logger.addHandler(handler)

    # ----- Kısayol metodlar -----

    def info(self, msg: str) -> None:
        self._logger.info(msg)

    def warning(self, msg: str) -> None:
        self._logger.warning(msg)

    def error(self, msg: str) -> None:
        self._logger.error(msg)

    def debug(self, msg: str) -> None:
        self._logger.debug(msg)

    @classmethod
    def reset(cls) -> None:
        """Testlerde singleton'ı sıfırlamak için (üretim kodunda kullanma!)."""
        cls._instance = None
