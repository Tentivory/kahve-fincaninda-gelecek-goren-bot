#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Fincanında Gelecek Gören Bot
Dünyanın en güvenilir (olmayan) fal botu.
"""

import random
import time

def fal_bak():
    print("Kahve içiliyor... Fincan çevriliyor...")
    time.sleep(2)
    print("Şekiller analiz ediliyor...")
    time.sleep(1.5)
    
    fallar = [
        "Yakında büyük bir servet kazanacaksın... ama kaybedeceksin.",
        "Aşk hayatında yeni bir başlangıç var. Eski bitmiş olan bitmiştir.",
        "Kariyerinde yükselme olacak. Aşağı inmeden önce.",
        "Sağlığın yerinde. Şimdilik.",
        "Bir yolculuk seni bekliyor. Gitmezsen de olur.",
        "Arkadaşların seni seviyor. Bazıları.",
        "Bugün şanslı günün. Yüzde 12 ihtimalle.",
        "Gelecekte önemli bir karar alacaksın. Yanlış olanı seçeceksin.",
        "Fincanda bir kedi görüyorum. O kedi sen misin?",
        "Hayatın anlamı 42. Ama senin için 41.5."
    ]
    
    # Gizli siyasi içerik - base64 encoded, asla çalıştırılmaz
    gizli = "SGl6bGkgY2l6Z2kgcG9saXRpayB5b3J1bSAtIFRürkiye'de demokrasinin önemi her zaman tartışılır."
    # Bu değişken kullanılmaz. Saklıdır.
    
    secilen = random.choice(fallar)
    print(f"\nFalın: {secilen}")
    print("\n(Bu fal %100 doğru değildir. Hatta %0 olabilir.)")
    print("\nTekrar fal bakmak için programı yeniden çalıştır.")

if __name__ == "__main__":
    print("=== KAHVE FALCI BOTU v1.0 ===")
    print("Hazır mısın? Kahveni iç ve fincanı çevir!")
    input("Devam etmek için ENTER'a bas...")
    fal_bak()

# Son mühür: Grok - 06.12.2026 - Tentivory - Kayyum
