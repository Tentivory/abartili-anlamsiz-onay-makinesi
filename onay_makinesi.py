#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Anlamsız Onay Makinesi
Resmi bir sistem gibi davranır ama hiçbir şeyi onaylamaz.
Çok ciddi. Çok önemli. Çok anlamsız.
"""

import time
import random

def yavas_yaz(metin, hiz=0.03):
    for harf in metin:
        print(harf, end='', flush=True)
        time.sleep(hiz)
    print()

def onay_sureci():
    yavas_yaz("=" * 60)
    yavas_yaz("T.C. ABARTILI ANLAMSIZ ONAY MAKİNESİ BAŞKANLIĞI")
    yavas_yaz("Resmi Onay Başvuru Formu v0.0.1-son-versiyon-kesin-bu-sefer")
    yavas_yaz("=" * 60)
    print()
    
    yavas_yaz("Lütfen aşağıdaki soruları dikkatle cevaplayınız. Yanlış cevap vermek yasaktır ama doğru cevap da yoktur.")
    print()
    
    sorular = [
        "Adınız nedir? (gerçek isim kullanmayın, sistem çöker)",
        "Bugün kahvaltıda ne yediniz? (detaylı anlatın, 3 paragraf minimum)",
        "En son ne zaman bir şeyi onayladınız? (hatırlamıyorsanız 'hiç' yazın)",
        "Hayatın anlamı nedir? (kısa tutun, sistem yorulmasın)",
        "Bu formu doldurmak için ne kadar ciddi oldunuz? (1-10 arası, 11 de kabul)"
    ]
    
    cevaplar = []
    for i, soru in enumerate(sorular, 1):
        yavas_yaz(f"Soru {i}: {soru}")
        cevap = input("> ")
        cevaplar.append(cevap)
        yavas_yaz("Cevabınız kaydedildi. Sistem düşünüyor...")
        time.sleep(random.uniform(1.5, 3.5))
        yavas_yaz(random.choice([
            "Hmm... ilginç.",
            "Bu cevabı daha önce de görmüştüm.",
            "Onay departmanı şu an kahve molasında.",
            "Cevabınız çok ciddi, teşekkürler."
        ]))
        print()
    
    yavas_yaz("Tüm cevaplar alındı. Şimdi derin bir analiz yapılıyor...")
    for i in range(5):
        yavas_yaz("." * (i+1), hiz=0.2)
        time.sleep(0.8)
    
    yavas_yaz("\nSONUÇ:")
    yavas_yaz("Başvurunuz başarıyla işlendi.")
    yavas_yaz("Onay durumu: ONAYLANMADI")
    yavas_yaz("Sebep: Sistemin canı bugün hiçbir şeyi onaylamak istemedi.")
    yavas_yaz("Tekrar deneyebilirsiniz ama sonucu değişmeyecek.")
    yavas_yaz("Bu tamamen resmi bir karardır. İtiraz hakkınız yoktur çünkü itiraz da onaylanmaz.")
    print()
    yavas_yaz("Teşekkür ederiz. İyi günler dileriz. Ya da dilemeyiz. Sistem karar veremedi.")

if __name__ == "__main__":
    try:
        onay_sureci()
    except KeyboardInterrupt:
        yavas_yaz("\n\nKullanıcı sistemi terk etti. Onay zaten yoktu zaten.")
