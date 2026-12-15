[English](README.md) · [Türkçe](README.tr.md)

<img src="docs/caes.svg" width="72" alt="CAES">

# CAES — Codex Autonomous Engineering System

*Uygula, keşfet, sorgula ve geliştir.*

**Kararlı v1.4.0** · [MIT](LICENSE) · [Yalıtılmış Windows testleri](docs/evidence.md) · GitHub CI sonucu yok

[Universal Core v1.5.0-rc.2 pilotu](docs/universal.tr.md) · [Hedefli kontroller](docs/corrections.md) · [RC1 ölçümleri](docs/pilot.md) · Yayımlanmadı.

CAES, Codex ile çalışan bağımsız bir açık kaynak mühendislik projesidir. OpenAI ile resmî bir bağı, onayı veya destek ilişkisi yoktur.

**Bütün bağlantılar çalışıyor. Peki okur başladığı işe geri dönebiliyor mu?** Bir bağlantı testi bu soruyu atlayabilir. CAES, kullanıcının asıl amacını bulmaya, alternatifleri karşılaştırmaya ve en önemli varsayımı sınamaya yardımcı olur. Mevcut modelin yeteneklerini iş akışları ve isteğe bağlı yerel araçlarla düzenler. Modeli yeniden eğitmez.

[Hızlı başlangıç](#hızlı-başlangıç) · [Kurulum](docs/install.md) · [Mimari](docs/architecture.md) · [Örnekler](examples/README.md) · [Ölçümler](docs/evidence.md) · [İlk tartışma](docs/first-discussion.md)

## Codex’te ilk isteğiniz

Kurulumdan sonra bu örneklerden birini Codex sohbetine yapıştırın.

- **Core** · `$caes Yarım kalan içe aktarma nasıl sürdürülebilir? Bir eksik adım ve bir test öner.`
- **Full** · `$caes-research CSV doğrulaması için iki GitHub sorgusu öner. Ağa çıkmadan dur.`
- **Doğal istek** · “İçe aktarmayı yeniden başlatırsam kayıtlar tekrarlanır mı? Dosyaları değiştirmeden incele.”

Full kendi başına `$caes` kurmaz. Skill adı verilmeden otomatik seçim, bağımsız bir model oturumunda henüz doğrulanmadı.

[16 örnek istem](examples/prompts.tr.md) · [GitHub araştırma rehberi](docs/github-research.tr.md)

## Önce sorunu deneyin

[İki rehberli örnekte](examples/reader.json) her sayfadan dizine ulaşılabiliyor. Ancak sayfa sonundaki öneriler okuru iki rehber arasında dolaştırıyor. Dönüş bağlantısı da okurun nereden geldiğine bakmadan dizine götürüyor.

| Aynı örnekteki değişiklik | İnceleme sinyali | Kanıtlanmış eksik yol |
|---|---:|---:|
| İlk durum | 4 | 0 |
| A rehberinin sonunda dizine çıkış var | 2 | 0 |
| Dönüş hedefi de geliş noktasına uyuyor | 0 | 0 |

“Tüm rehberler” bağlantısı beklenen işi yapıyor olabilir. “Sonuçlarıma dön” düğmesi ise arama ve filtreleri koruma beklentisi yaratır. [Kabul testi](tests/acceptance.py) sinyal değişimini ölçer. Doğru ürün kararını vermek için kullanıcı davranışını ayrıca incelemek gerekir.

## Hızlı başlangıç

| | [Core](core/skills/caes/SKILL.md) | [Full](full/OPERATIONS.md) |
|---|---|---|
| Uygun kullanım | İlk ürün denetimi ve karar desteği | Tekrarlanabilir kontroller ve yerel yönetim |
| Kurulum | Tek skill klasörünü kopyalayın | Ayrı profilin önizlemesini inceleyip onaylayın |
| Gereksinim | Uyumlu skill ortamı | Windows üzerinde sınandı. Python 3.12+, Git ve Codex CLI gerekir |
| İçerik | Ana skill ve üç kısa başvuru dosyası | Üç skill, sekiz rol tanımı, komutlar, envanter, kılavuzlar ve bilgi bankası |
| Arka plan | Yok | Varsayılan olarak kapalı |

**Core.** İncelediğiniz `core/skills/caes` klasörünü güvendiğiniz projenin `.agents/skills/caes` konumuna kopyalayın. Aynı isim varsa durun. Projeyi yeniden açın.

**Full.** Kaynak dizininde PowerShell ile ayrı bir profil için önizleme alın.

```powershell
python -I -B ./full/setup.py --home (Join-Path $HOME 'caes-demo/.codex')
```

[Kurulum ve kurtarma rehberi](docs/install.md) dosya özeti denetimini, kurulumu ve geri almayı açıklar. Kalıcı profil kurmadan denemek için `python -I -B tests/acceptance.py` çalıştırın. [Türkçe komut kılavuzunda](full/OPERATIONS.md) yönetim seçeneklerini bulabilirsiniz.

## Bir görev nasıl ilerler?

1. Kullanıcının hedefini, sonraki adımını ve başarısızlığın maliyetini belirleyin. Eksik işlevleri, yarım kalan yolculukları ve yenileme fırsatlarını arayın.
2. İlgili uzmanlıkları seçin ve işleri bağımlılıklarına göre sıralayın. Başlangıçta tek yürütücü yeterlidir. Sekiz rol tanımı sekiz model çağrısı anlamına gelmez.
3. Geçerli bilgiyi yeniden kullanın. Mevcut ürünü, güncel alternatifleri ve küçük bir yerel geliştirmeyi aynı ölçütlerle karşılaştırın. İzin varsa resmî belgelerde ve GitHub’da soruna göre arama yapın. Güvenliği ve lisansı inceleyin.
4. Yetki kapsamındaki değişikliği geri alınabilir biçimde uygulayın. Önceki davranışı ve hatayı yakalayacak bir karşı örneği sınayın.
5. İzin varsa doğrulanmış dersi kimliksiz biçimde kaydedin. Hangi durumda geçersiz olacağını yazın. Adayı ilgili görevde yeniden değerlendirin ve gerçek katkıyı ayrıca ölçün.

[Beş mimari akışı](docs/architecture.md) ve [on kullanım örneğini](examples/README.md) inceleyin.

## Neler çalışıyor?

- **Çalıştırılabilir araçlar** hedef alan adını, gezinme yollarını, zorunlu ürün ölçütlerini, dosya bütünlüğünü ve geri almayı denetler. Full, izinli araştırmayı, teknoloji radarını, güvenlik duyurularını, aday kuyruğunu ve konuya özel özeti destekler.
- **Kılavuzlar** strateji, güncel ürün karşılaştırması, tasarım, görev dağılımı ve hataların tekrarlanmasını önleme kararlarını yönlendirir. Sonuçlar modelin seçimine ve gözlemlere bağlıdır.
- **Açık hedefler** yeni projelerde keşif başarısını, gelişmiş UX değerlendirmesini, otomatik yönlendirmeyi ve standart Codex ile karşılaştırmayı kapsar.

## Güvenlik, maliyet ve kanıt

Önce yerel kanıtı kullanın. Yalnız gereken bağlamı yükleyin. Her depoyu klonlamadan önce sınırlı sorguları ve değişmemiş veriyi yeniden kullanmayı değerlendirin. Karar netleşince araştırmayı durdurun. Ölçülebiliyorsa tekrarları ve yardımcı ajanları toplam tüketime katın.

CAES telemetri eklemez. Ağ araştırması ayrı izin gerektirir. Dış içerikleri veri olarak ele alın. Keşif, kurulum ve zamanlama için yetki vermez. Profil ve kurtarma kayıtlarını gizli tutun. [Güvenlik ilkeleri](SECURITY.md).

Windows testleri temiz kurulumu, yapay hata sonrası geri almayı ve üç düğümlü 512 yönlü grafiği kapsıyor. [Kanıt dosyası](docs/evidence.md) kısmi ve engellenen denemeleri de içerir. Önceki token ölçümleri standart Codex’e üstünlük kanıtlamıyor. Bu sürüm için yeni model oturumu açılmadı. Linux, macOS ve eklenti dizini yayını doğrulanmadı.

## Hangi varsayımı değiştirmeliyiz?

[İlk olarak neyi çıkarırdınız?](docs/first-discussion.md) Kimliksiz bir karşı örnek, daha iyi bir yöntem veya tekrarlanabilir bir test paylaşın. [Katkı rehberi](CONTRIBUTING.md), [bildirim şablonları](.github/ISSUE_TEMPLATE) ve [davranış kuralları](CODE_OF_CONDUCT.md) başlangıç için hazır.

[Yol haritası](ROADMAP.md) · [Değişiklikler](CHANGELOG.md) · [Lisans](LICENSE) · [Kaynaklar ve atıflar](THIRD_PARTY_NOTICES.md)

Pstack, MADR, XState ve açık skill topluluğuna yöntemlerini incelemeye açtıkları için teşekkür ederiz.
