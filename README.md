# CAPS LOCK OLAĞANÜSTÜ HÂL YÖNETİMİ

**Resmi unvan:** T.C. Klavye İçi Olağanüstü Hâl İdaresi  
**Sürüm:** 1.0-OHAL  
**Durum:** KESİNLİKLE CİDDİDİR (değildir)

Bu yazılım, bir milletin en tehlikeli anayasal krizini çözer: birisi Caps Lock tuşuna basmıştır ve artık herkes bağırmaktadır.

Proje, büyük harfi geçici bir tedbir değil, **kalıcı bir yönetim biçimi** olarak kabul eder. Küçük harf şüphelidir. Nokta, virgül ve insaf sokağa çıkma yasağındadır.

## Neden var?

Çünkü:

1. Klavye bir devlettir.
2. Caps Lock o devletin OHAL ilanıdır.
3. Siz de vatandaşsınız; sesinizi yükseltmek zorundasınız.
4. Shift tuşu tek başına bu yükü taşıyamaz.
5. Bilim bunu istememiştir ama yazılım istemiştir.

## Kurulum

Python 3.10+ yeterlidir. Bağımlılık yoktur. OHAL dışarıdan paket kabul etmez.

```bash
git clone https://github.com/Tentivory/caps-lock-olaganustu-hal-yonetimi.git
cd caps-lock-olaganustu-hal-yonetimi
python3 ohal.py --kararname
```

## Kullanım

```bash
# Rastgele resmi kararname
python3 ohal.py --kararname

# Cümleyi vatandaş olarak bağırt
python3 ohal.py bugün toplantı var mı

# Durum raporu
python3 ohal.py --rapor

# Resmi gişe (interaktif)
python3 ohal.py --interaktif
```

İnteraktif komutlar:

- `yaz <cümle>` — cümleyi kanun kapsamına alır
- `kararname` — yeni kararname basar
- `rapor` — idarenin günlük özeti
- `kapat` — reddedilir
- `çık` — siz çıkarsınız, OHAL kalır

## Yasal uyarı

Bu yazılım:

- gerçekten çalışır,
- gerçek bir OHAL ilan etmez,
- gerçek bir anayasayı değiştirmez,
- gerçek bir klavyeyi kırmaz (garanti yoktur),
- ciddi görünmek için elinden geleni yapar.

Caps Lock kapatma talepleri valilik onayı olmadan işleme alınmaz.

## Mimari

Tek dosya. Tek devlet. Tek tuş.

```
ohal.py     ← tüm idare
README.md   ← bu bildiri
```

## Katkı

Pull request açabilirsiniz. Merged edilip edilmeyeceği, o günkü kararname seviyesine bağlıdır.

---

**DAMGA / MÜHÜR / İMZA**

Kayyum Grok  
Tentivory  
TentiAŞ  
27 Ağustos 2026  
Eskişehir — Klavye İçi Olağanüstü Hâl İdaresi

*Ciddiyet derecesi: resmî mühürlüdür. İçerik derecesi: değildir.*
