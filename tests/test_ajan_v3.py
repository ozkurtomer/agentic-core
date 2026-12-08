"""ajan_v3 araçları ve ajan döngüsü için testler. Gerçek model çağrısı yapılmaz, sahte sağlayıcı kullanılır."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import ajan_v3  # noqa: E402
from saglayici import AracCagrisi, ModelCevabi  # noqa: E402


def test_hesapla_dort_islem():
    assert ajan_v3.hesapla(2, 3, "topla") == 5
    assert ajan_v3.hesapla(2, 3, "cikar") == -1
    assert ajan_v3.hesapla(2, 3, "carp") == 6
    assert ajan_v3.hesapla(6, 3, "bol") == 2


def test_hesapla_hatalar_programi_cokertmez():
    assert ajan_v3.hesapla(1, 0, "bol").startswith("Hata")
    assert ajan_v3.hesapla(1, 2, "us").startswith("Hata")


def test_dosya_oku_calisma_alani_icinde():
    assert ajan_v3.dosya_oku("calisma_alani/notlar.txt")


def test_dosya_oku_calisma_alani_disini_reddeder():
    assert ajan_v3.dosya_oku("gizli.txt").startswith("Hata")
    assert ajan_v3.dosya_oku("calisma_alani/../gizli.txt").startswith("Hata")
    assert ajan_v3.dosya_oku("/etc/passwd").startswith("Hata")


def test_dosya_oku_baska_klasorden_calistirinca_da_calisir(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert not ajan_v3.dosya_oku("calisma_alani/notlar.txt").startswith("Hata")


def test_bilinmeyen_arac_ve_hatali_parametre():
    assert ajan_v3.araci_calistir("rm_rf", {}).startswith("Hata")
    assert ajan_v3.araci_calistir("hesapla", {"a": 1}).startswith("Hata")


class SahteSaglayici:
    """Önce bir araç çağırır, araç sonucunu görünce metinle cevap verir."""

    def __init__(self):
        self.cagri_sayisi = 0

    def cevap_uret(self, gecmis):
        self.cagri_sayisi += 1
        if gecmis[-1]["rol"] == "arac":
            return ModelCevabi(metin=f"Sonuç: {gecmis[-1]['sonuclar'][0]['sonuc']}")
        return ModelCevabi(arac_cagrilari=[AracCagrisi("hesapla", {"a": 6, "b": 7, "islem": "carp"})])


def test_ajan_dongusu_araci_calistirip_cevap_verir():
    s = SahteSaglayici()
    assert ajan_v3.ajani_calistir(s, "6 kere 7?") == "Sonuç: 42"
    assert s.cagri_sayisi == 2


class HepAracIsteyen:
    def cevap_uret(self, gecmis):
        return ModelCevabi(arac_cagrilari=[AracCagrisi("hesapla", {"a": 1, "b": 1, "islem": "topla"})])


def test_adim_limiti_sonsuz_donguyu_durdurur():
    assert ajan_v3.ajani_calistir(HepAracIsteyen(), "?", adim_limiti=3).startswith("Uyarı")
