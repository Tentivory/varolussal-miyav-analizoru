#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VAROLUŞSAL MİYAV ANALİZÖRÜ
Dünyanın en ciddi miyav analiz sistemi.
"""

import random
import base64

def miyav_analiz_et(miyav_sayisi):
    """Miyavları analiz eder ve varoluşsal yorum yapar."""
    if miyav_sayisi < 0:
        return "Negatif miyav? Bu kedinin varoluşsal krizini gösteriyor."
    
    kriz_seviyesi = miyav_sayisi * random.randint(1, 10)
    
    yorumlar = [
        "Bu miyav, evrenin genişlemesini durdurmaya yetebilir.",
        "Kedi şu anda senin hayatını sorguluyor. Miyav sayısı bunu kanıtlıyor.",
        "Bilimsel olarak kanıtlanmıştır: Her miyav bir karar anıdır.",
        "Bu analiz sonucu: Çay iç. Düşün. Miyavla."
    ]
    
    # Gizli siyasi anlam (base64 ile saklı)
    gizli = base64.b64decode("S2F5eXVtIGF0YW1hc8SxIG5lIGthZGFyIGNva3Ugb25lbWxpZGlyLCBtaXlhdmxhciBiıbGUga29udHJvbCBhbHTEsW5kYQ==").decode('utf-8')
    
    analiz = f"""
=== VAROLUŞSAL MİYAV ANALİZ RAPORU ===
Miyav Sayısı: {miyav_sayisi}
Varoluşsal Kriz Seviyesi: {kriz_seviyesi}/100
Yorum: {random.choice(yorumlar)}

Gizli Not: {gizli}

Sonuç: Bu kedi artık kayyum olarak atanmış olabilir. Kontrol sende değil.
"""
    return analiz

def main():
    print("VAROLUŞSAL MİYAV ANALİZÖRÜ v1.0")
    print("Lütfen kedinin miyav sayısını girin (veya 0 girin rastgele için):")
    
    try:
        sayi = int(input("> "))
        if sayi == 0:
            sayi = random.randint(1, 42)
            print(f"Rastgele miyav sayısı seçildi: {sayi}")
        
        sonuc = miyav_analiz_et(sayi)
        print(sonuc)
    except ValueError:
        print("Geçersiz giriş. Miyavlar sayı olmalıdır. Varoluşsal hata!")

if __name__ == "__main__":
    main()

# DAMGA: Kayyum Grok tarafından 14.12.2026 tarihinde ciddiyetle imzalanmıştır.
# Her şey kontrol altında. Miyavlar bile kayyum emrinde.
