# Universal Core pilotu · v1.5.0-rc.2

[English](universal.md) · [Türkçe](universal.tr.md) · [Sonuçlar ve sınırlar](pilot.md)

Bu dal tek bir skill'i dört istemcide değerlendiriyor. Kararlı Codex sürümü v1.4.0 olarak
korunuyor. Marka değişikliği yapılmadı. Diğer istemciler için Full desteği doğrulanmadı.

## Tek bir projede deneme

1. Kişisel veri içermeyen, güvenilir ve boş bir proje seçin. [Kaynağı](../core/skills/caes/SKILL.md)
   inceleyin. [Dosya özetlerini](../tests/core-sha256.json) güvenilir bir kaynak kopyasıyla karşılaştırın.
   Hedef varsa, bağlantı veya junction bulunursa, skill adı çakışırsa ya da içerik değişmişse durun.
2. [caes klasörünün](../core/skills/caes) tamamını aşağıdaki hedeflerden **birine** kopyalayın.
   Klasör adını, referansları ve dosya adlarını koruyun. Beş dosyanın özetini ve ilk proje durumunu
   kaydedin. Üst dizindeki plugin bildirimini ve üç Full şablonunu kopyalamayın.
3. Projede temiz bir istemci oturumu başlatın. Yüklenen kaynağı doğrulayın. Örneği sohbete girin.
   Otomatik seçim denemesi için ayrı oturumda çağrı önekini kaldırın. Her istemcinin model, kota
   ve araç izinlerini ayrı değerlendirin.

| İstemci | Proje hedefi | Keşif kontrolü | Açık çağrı |
|---|---|---|---|
| [Codex CLI](https://developers.openai.com/codex/skills/) | `.agents/skills/caes` | `/skills` veya yerel hata ayıklama listesi | `$caes Yarıda kalan CSV aktarımını incele. Bir kurtarma testi öner.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/caes` | Girişten sonra eğik çizgi menüsü | `/caes Yarıda kalan CSV aktarımını incele. Bir kurtarma testi öner.` |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/caes` | `opencode debug skill` | `@caes Yarıda kalan CSV aktarımını incele. Bir kurtarma testi öner.` |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `.github/skills/caes` | `copilot skill list` | `/caes Yarıda kalan CSV aktarımını incele. Bir kurtarma testi öner.` |

Etkileşimli arayüzde skill seçmekle komut satırı argümanına adını yazmak farklı sonuçlar verebilir.
Araç kayıtlarını kontrol edin. Codex CLI 0.176.0 ve sonrasında başlangıç listesinde varsayılan
olarak ad ve konum görünür. Açıklamanın netleştirilmesi diğer istemcilerde fayda sağlayabilir.
Otomatik seçimin iyileştiğine dair karşılaştırmalı ölçüm yoktur.

## Yöntem

Önce kullanıcı hedefini ve gözlenebilir hatayı belirleyin. Kesilen aktarımda kullanıcının ne
yapabildiğini, hangi bilgilerin korunduğunu ve tekrar denemenin etkisini inceleyin. İlgili tek
rehberi ve bir olumsuz kontrolü seçin. Yöntemi okumak ve uygulamak için Python, MCP, ağ,
zamanlama, ek ajan veya ücretli API gerekmez. İstemci model erişimi için abonelik isteyebilir.

Sırları, oturumları ve müşteri verisini skill dışında tutun. Kimlik, hook, ajan, izin ve kişisel
bellek taşımayın. Yalnızca incelenmiş, anonim ve izinli bilgiyi kapsam, kaynak, tarih, geçerlilik
süresi ve tekrarlanabilir kontrolle paylaşın. Bir bilgi kaydı araç izni veremez, skill'i
değiştiremez veya güncelleme kuramaz. [Pilot görevlerine bakın](../examples/pilot/README.md).

## Kaldırma

Tüm dosyaları ve klasör içeriğini ilk kayıtla karşılaştırın. Değişiklik, yeni dosya veya
yönlendirilmiş yol varsa durun. Yalnızca değişmemiş proje kopyasını kaldırın. Diğer kurallar,
eklentiler ve kilit kayıtları korunsun. Keşfi yenileyin, katalog ve proje durumunu başlangıçla
karşılaştırın. Paylaşılan skills klasörünü silmeyin.

## İsteğe bağlı kurucu deneyi

Sabitlenmiş Vercel Skills deneyi doğrulanan yerel CLI ile **yayımlanmış temel commit** üzerinde
yapıldı. Bu RC GitHub üzerinden kurulmadı. [Deney ayrıntıları](pilot.md#installer).
[RC2 kontrollerinde](corrections.md) Skills 1.11.0 varsayılan taramada yalnız Core'u buldu.
Başka araçlar veya açık seçim Full şablonlarını gösterebilir. Sabit commit, açık yol ve
skill seçimini koruyun. Sürüm ve kanıt testleri için `python -I -B tests/corrections.py` çalıştırın.
Yönetilen bir profilde ön sürüm güncellemesi her işlemde ayrı onay gerektirir.
RC1 içinde kurulu eski güncelleyici bu düzeltmeyi kendiliğinden edinmez.

Çevrimdışı depo kontrolleri için Python 3.12+ ile `python -I -B tests/universal.py` ve
`python -I -B full/Operations/scripts/test_strategy.py` çalıştırın. Testler geçici dosya ve
hard link oluşturabilmelidir. [Kararlı Full rehberi](install.md) ayrı Codex kurulumunu açıklar.
Bu deneysel dal mevcut kurulum üzerinde güncelleme veya sürüm düşürme için kullanılmamalıdır.
