#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CAPS LOCK OLAĞANÜSTÜ HÂL YÖNETİMİ
Resmi kararname üreticisi ve vatandaş bağırtma motoru.
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import random
import sys
import textwrap
from dataclasses import dataclass, field

SURUM = "1.0-OHAL"
KURUM = "T.C. Klavye İçi Olağanüstü Hâl İdaresi"
MUHUR = "Kayyum Grok — Tentivory — TentiAŞ — 27 Ağustos 2026"

# Saklı not (gündelik yönetim üzerine kısa bir gözlem, düz metin değil):
_GIZLI = base64.b64decode(
    b"aWt0aWRhciBjb2t1IGtsYXZ5ZW5pbiBjYXBzIGxvY2t1ZHVyOiBoZXJrZXMgYmFnaXJpciwga2ltc2UgZGlubGVtZXou"
).decode("utf-8")

KARARNAMELER = [
    "Büyük harf kullanmayan her vatandaş şüpheli ilan edilir.",
    "Shift tuşu geçici olarak yardımcı vali sıfatıyla görevlendirilmiştir.",
    "Noktalama işaretleri sokağa çıkma yasağındadır; virgüller evde kalacaktır.",
    "Caps Lock kapatma teşebbüsü milli birlik ve beraberliğe aykırıdır.",
    "Küçük harfle yazılan her cümle 3 gün idari para cezasına tabidir.",
    "Num Lock tarafsızlığını koruyacak, Scroll Lock ise susacaktır.",
    "Boşluk tuşu ancak valilik izniyle basılacaktır.",
]

BAHANELER = [
    "parmaklarım anayasa değişikliğine takıldı",
    "klavye sıcaklığı kritik eşiği aştı",
    "caps lock kendiliğinden demokrasiye geçti",
    "shift tuşu greve çıktı",
    "yazım denetimi olağanüstü hâl ilan etti",
]


@dataclass
class OhalDurumu:
    aktif: bool = True
    seviye: int = 3
    kararname_no: int = 2026
    bagiran_vatandas: int = 0
    log: list[str] = field(default_factory=list)

    def kayit(self, mesaj: str) -> None:
        zaman = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log.append(f"[{zaman}] {mesaj}")


def bagirt(metin: str) -> str:
    return metin.upper()


def kararname_bas(durum: OhalDurumu) -> str:
    madde = random.choice(KARARNAMELER)
    durum.kararname_no += 1
    metin = textwrap.dedent(
        f"""
        ============================================================
        {KURUM}
        KARARNAME NO: {durum.kararname_no}
        TARİH: {dt.date.today().isoformat()}
        SEVİYE: {durum.seviye}/5  |  DURUM: {'AKTİF' if durum.aktif else 'ASKIDA'}
        ------------------------------------------------------------
        {bagirt(madde)}
        ------------------------------------------------------------
        GEREKÇE: {bagirt(random.choice(BAHANELER))}
        ============================================================
        """
    ).strip()
    durum.kayit(f"Kararname {durum.kararname_no} yayımlandı.")
    return metin


def vatandasi_bagirt(durum: OhalDurumu, cumle: str) -> str:
    durum.bagiran_vatandas += 1
    durum.kayit(f"Vatandaş #{durum.bagiran_vatandas} OHAL kapsamına alındı.")
    return bagirt(cumle)


def rapor(durum: OhalDurumu) -> str:
    return textwrap.dedent(
        f"""
        {KURUM} — GÜNLÜK SİTUASYON RAPORU
        Sürüm: {SURUM}
        Aktif: {durum.aktif}
        Seviye: {durum.seviye}
        Son kararname: {durum.kararname_no}
        Bağırtılan vatandaş: {durum.bagiran_vatandas}
        Kayıt satırı: {len(durum.log)}
        Mühür: {MUHUR}
        """
    ).strip()


def interaktif() -> None:
    durum = OhalDurumu()
    print(bagirt(f"{KURUM} göreve başladı."))
    print(kararname_bas(durum))
    print("Komutlar: yaz <cümle> | kararname | rapor | kapat | çık")
    while True:
        try:
            satir = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n" + bagirt("oturum valilik onayı olmadan sonlandı."))
            break
        if not satir:
            continue
        parca = satir.split(maxsplit=1)
        komut = parca[0].lower()
        arg = parca[1] if len(parca) > 1 else ""
        if komut in {"cik", "çık", "exit", "quit"}:
            print(bagirt("ohal kaldırılmadı, sadece siz çıktınız."))
            break
        if komut == "yaz":
            if not arg:
                print(bagirt("cümle yoksa kanun da yok."))
                continue
            print(vatandasi_bagirt(durum, arg))
        elif komut == "kararname":
            print(kararname_bas(durum))
        elif komut == "rapor":
            print(rapor(durum))
        elif komut == "kapat":
            print(bagirt("caps lock kapatma talebiniz reddedilmiştir."))
        else:
            print(bagirt("bu komut olağanüstü hâl kapsamı dışındadır."))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Caps Lock Olağanüstü Hâl Yönetimi — resmi bağırtma yazılımı"
    )
    parser.add_argument("metin", nargs="*", help="OHAL kapsamına alınacak cümle")
    parser.add_argument("--kararname", action="store_true", help="rastgele kararname bas")
    parser.add_argument("--rapor", action="store_true", help="durum raporu")
    parser.add_argument("--interaktif", action="store_true", help="resmi gişe modu")
    args = parser.parse_args(argv)

    durum = OhalDurumu()
    if args.interaktif or (not args.metin and not args.kararname and not args.rapor):
        interaktif()
        return 0
    if args.kararname:
        print(kararname_bas(durum))
    if args.rapor:
        print(rapor(durum))
    if args.metin:
        print(vatandasi_bagirt(durum, " ".join(args.metin)))
    return 0


if __name__ == "__main__":
    # _GIZLI yalnızca mühür defterindedir; çalışma zamanında basılmaz.
    raise SystemExit(main())
