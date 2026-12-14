[English](github-research.md) · [Türkçe](github-research.tr.md) · [İstemler](../examples/prompts.tr.md) · [Kurulum](install.md)

# CAES ile GitHub araştırması

Bir karar sorusuyla başlayın. **Mevcut içe aktarıcıyı değiştirmeden hatalı CSV kayıtlarını bulabilir miyiz?** Soruyu Codex’e verin. CAES incelemeyi düzenler. Arama sonuçlarını GitHub sağlar.

```text
$caes İçe aktarıcımız geçerli kayıtları kaybetmeden hatalı bir CSV satırını gösterebilir mi? Önce yerel kanıtlara bak. İki açık GitHub sorgusu öner, filtreleri açıkla ve ağa çıkmadan dur.
```

[Core](../core/skills/caes/references/research.md) için `$caes`, [Full](../full/Core/profile/skills/caes-research/SKILL.md) profilinde bunun yerine `$caes-research` kullanın. Core, Codex’te izinli araçlardan yararlanır. Full ayrıca isteğe bağlı bir Python [araştırma istemcisi](../full/Operations/scripts/research.py) getirir. Skill adları Codex sohbetinde kullanılır. Web örnekleri için Python çalıştırmanız gerekmez.

## 1. İhtiyacı sorguya dönüştürün

Önce mevcut çözümü ve hata örneğini tanımlayın. Örneğin hatalı kayıt için özgün satır numarası gösterilsin, tırnak içindeki geçerli alana uyarı verilmesin. Mevcut ayrıştırıcıyı ve testleri kontrol edin. Açık kalırsa siz veya ajan `csv validation` gibi genel teknik terimler seçin. İstemci verilen girdilerden filtre üretir. Özel projeden kendiliğinden anahtar sözcük çıkarmaz, başarısız sorguyu yeniden yazmaz ve GitHub’da otomatik kod araması yapmaz.

Sorgudan isimleri, yolları, günlükleri ve kimlikleri çıkarın. İstemci harfle başlayan bir ila altı kısa ASCII terimi kabul eder. Bazı hassas kalıpları ve uzun rakam dizilerini reddeder. Bu kontrol bilginin gizli olup olmadığını belirleyemez. GitHub sorgusunun tamamını `--public-terms` alanına yapıştırmayın.

### Full ile uygulama

[Full kurulumundan](install.md#full--standalone-profile) sonra PowerShell’i **kurulu merkezde**, `caes.py` ve `scripts/` bulunan dizinde açın. Kurulum rehberindeki oturumdaysanız `Set-Location -LiteralPath $center` kullanın. İlk iki komut çevrimdışı çalışır.

```powershell
python -I -B scripts/research.py plan --level medium --novel
python -I -B caes.py brief --terms "csv validation"
```

Bu iki komuttan seçilen alanlar aşağıda tek görünümde birleştirildi. `discover` araştırma önerisidir. Henüz GitHub’a istek gönderilmedi.

```json
{
  "plan": {
    "action": "discover",
    "reason": "new decision"
  },
  "brief": {
    "query_preview_only": "csv validation in:name,description archived:false fork:false stars:>=0"
  }
}
```

- `plan` hangi yolun izleneceğini gösterir. Yeni bir karar için `--novel`, bir gereksinimi denetlemek için `--need "module:csv"` kullanın. İhtiyaç karşılanıyorsa yerel çözüm yeterli olabilir. Basit bir işte eksik varsa `reassess` döner. Bir skill dosyasının diskte bulunması oturumda kullanılabildiğini kanıtlamaz.
- `brief` çıktısındaki `query_preview_only` temel sorguyu **sıfır** yıldız alt sınırıyla gösterir. Aşağıdaki ek filtreler önizlemeye girmez. `run` komutunun varsayılan alt sınırı **10** yıldızdır.
- Ağ erişimi ayrıca onaylandıysa aşağıdaki filtreleri inceleyip komutu çalıştırın. Birden çok açık dosya ve üst veri kaydı alınabilir. Yalnızca bir arama isteği için aşağıdaki ilk REST bağlantısını kullanın.

```powershell
$since = (Get-Date).AddDays(-90).ToString('yyyy-MM-dd')
python -I -B scripts/research.py run --public --novel --level medium --public-terms "csv validation" --language Python --topic csv --stars 10 --since $since
```

| Girdi | v1.4.0 davranışı |
|---|---|
| Genel terimler | Ad ve açıklamada arar. `archived:false fork:false` ekler. GitHub varsayılan olarak çatalları dışarıda bırakır |
| `--language Python`, `--topic csv` | Dil ve depo konu etiketi ekler. Doğru etiketi taşımayan projeler gözden kaçabilir |
| `--stars 10` | Popülerlik alt sınırı. Yeni projeler için 0 seçilebilir. Yıldız sayısı teknik kalite garantisi vermez |
| `--since YYYY-MM-DD` | Tarih dahil `pushed:>=` filtresi ekler. Yakın tarihli bir gönderim tek başına bakım kalitesini göstermez |
| `--updated YYYY-MM-DD` | Dönen sayfayı yerelde `updated_at` alanına göre süzer. Yeni sayfa getirmez |

[Yönlendirme](../full/Operations/scripts/research.py) keşfi gereksiz bulabilir. Keşif gerektiğinde terim eksikse `NEED_PUBLIC_KEYWORDS` döner. Hem `run` hem ayrı katalog okuyucusu `--public` ister. İsteğe bağlı `--save` yeni bir yerel kanıt adı alır. Adayı kurmaz veya radar kuyruğuna eklemez. Kaydedilen sorguları gizli tutun.

## 2. Doğru arama türünü seçin

Bunlar başlangıç örnekleridir. Her görevde aynı sözcüklere bağlı kalmayın. Bağlantılardaki 90 günlük eşik, **14 Aralık 2026** tarihli inceleme için **2026-09-15** olarak sabitlendi. Yeni araştırmada tarihi yeniden hesaplayın. Seyrek sürüm çıkaran kararlı kütüphaneler için farklı bir dönem seçin.

### Depolar

İlk sorgu, örnek tarihteki Full komutuyla eşleşir. [Depo araması](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) eşleşen projeleri getirir. Kaynak satırlarını görmek için kod aramasına geçin.

```text
csv validation in:name,description archived:false fork:false stars:>=10 language:Python topic:csv pushed:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=repositories&q=csv%20validation%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D10%20language%3APython%20topic%3Acsv%20pushed%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/repositories?q=csv%20validation%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D10%20language%3APython%20topic%3Acsv%20pushed%3A%3E%3D2026-09-15&per_page=15)

Konu etiketi fazla daraltıyorsa eş anlamlı bir terim deneyin, etiketi kaldırın ve yıldız eşiğini düşürün. Full komutundaki ilk terimlerin ve filtrelerin yerine `--public-terms "csv schema" --stars 0 --language Python` yazarak bu sorguyu oluşturabilirsiniz.

```text
csv schema in:name,description archived:false fork:false stars:>=0 language:Python
```

[GitHub Web](https://github.com/search?type=repositories&q=csv%20schema%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D0%20language%3APython) · [REST API](https://api.github.com/search/repositories?q=csv%20schema%20in%3Aname%2Cdescription%20archived%3Afalse%20fork%3Afalse%20stars%3A%3E%3D0%20language%3APython&per_page=15)

Yeni Go kütüphaneleri için yıldız aralığını ve oluşturulma tarihini elle sınırlayın. İstemcide yıldız üst sınırı ve oluşturulma tarihi seçenekleri yoktur. Küçük projeleri de yerleşik çözümlerle aynı testlerde karşılaştırın.

```text
retry in:name,description archived:false stars:0..9 language:Go created:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=repositories&q=retry%20in%3Aname%2Cdescription%20archived%3Afalse%20stars%3A0..9%20language%3AGo%20created%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/repositories?q=retry%20in%3Aname%2Cdescription%20archived%3Afalse%20stars%3A0..9%20language%3AGo%20created%3A%3E%3D2026-09-15&per_page=3)

### Kaynak kodu

Oturum açarak [GitHub kod aramasını](https://docs.github.com/en/search-github/github-code-search/understanding-github-code-search-syntax) ayrıca kullanın. Ayrıştırıcı veya HTTP istemcisinin davranışı nasıl uyguladığını inceleyin. Aynı commit’teki ilgili testleri kontrol edin. Web sözdizimi ile kimlik doğrulaması isteyen REST kod araması farklıdır. Full istemcisi kod aramak için bu hizmetleri çağırmaz.

```text
repo:python/cpython path:Lib/csv.py "DictReader"
```

[GitHub Web](https://github.com/search?type=code&q=repo%3Apython%2Fcpython%20path%3ALib%2Fcsv.py%20%22DictReader%22)

```text
repo:golang/go path:src/net/http "Retry-After"
```

[GitHub Web](https://github.com/search?type=code&q=repo%3Agolang%2Fgo%20path%3Asrc%2Fnet%2Fhttp%20%22Retry-After%22)

### Issue kayıtları

[Hata bildirimlerini ve gerilemeleri](https://docs.github.com/en/search-github/searching-on-github/searching-issues-and-pull-requests) inceleyin. REST araması pull request kayıtlarını da kapsar. Yalnızca sorun kayıtları için `is:issue` filtresini koruyun.

```text
repo:pandas-dev/pandas is:issue csv in:title updated:>=2026-09-15
```

[GitHub Web](https://github.com/search?type=issues&q=repo%3Apandas-dev%2Fpandas%20is%3Aissue%20csv%20in%3Atitle%20updated%3A%3E%3D2026-09-15) · [REST API](https://api.github.com/search/issues?q=repo%3Apandas-dev%2Fpandas%20is%3Aissue%20csv%20in%3Atitle%20updated%3A%3E%3D2026-09-15&per_page=3)

### GitHub Discussions

[Tartışmalarda](https://docs.github.com/en/search-github/searching-on-github/searching-discussions) tasarım kararlarını ve geçici çözümleri araştırın. Kabul edilmiş yanıtı başlangıç kanıtı sayın ve ilgili sürümü doğrulayın. İstemcinin Issue örneklemi tartışmaları kapsamaz.

```text
repo:vercel/next.js cache in:title is:answered
```

[GitHub Web](https://github.com/search?type=discussions&q=repo%3Avercel%2Fnext.js%20cache%20in%3Atitle%20is%3Aanswered)

## 3. Araştırma çıktısını okuyun

İstemci [GET /search/repositories](https://docs.github.com/en/rest/search/search) üzerinden kimliksiz olarak 15 sonuçluk tek sayfa ister. Arşivlenmiş, özel veya devre dışı öğeleri atlar ve varsa yerel tarih filtresini uygular. Medium için üst sınır **2 depo / 26 istek**, complex ve critical için **3 depo / 40 istek**. Simple düzeyinde keşif bütçesi yoktur. İstemci yeni istekten önce 120 saniyelik bütçeyi kontrol eder. GitHub kotası daha önce tükenebilir.

İstemci her adayın HEAD commit’ini ve dosya ağacını bulmaya çalışır. O SHA üzerinden README, lisans, bağımlılık, test ve kaynak gruplarından birer dosya örnekler. Ham örnek başına üst sınır 196.608 bayttır. Raporda yollar, örneklerin özet değerleri ve sözcük eşleşmelerinden gelen sinyaller bulunur. Ayrıca son sürüm listesini, yakın zamanda güncellenmiş açık veya kapalı on kaydı ve yayımlanmış en fazla 30 depo güvenlik duyurusunu ister. Pull request kayıtlarını sonradan ayıklar. Bu üst veriler örneklenen commit’ten farklı bir sürümü anlatabilir.

| Çıktı | Yorum |
|---|---|
| `matches`, `results`, `incomplete` | Eşleşme sayısı, incelenen alt küme ve GitHub’ın eksik sonuç işareti. Üçünü birlikte okuyun |
| `NO_MATCH` | Bu sayfadan aday seçilmedi. Terimleri değiştirin veya bir filtreyi gevşetin |
| `PARTIAL`, `BLOCKED` | `errors`, `stop`, `remaining`, örnek kapsamı ve aday durumlarını inceleyin. Eksik kanıtı bilinmiyor olarak bırakın |
| `REVIEW` | İnsan incelemesine hazır. Dosya ağacının kesilip kesilmediğini, lisansı, açık sorunları ve duyuruları ayrıca denetleyin |
| `integration: NOT_APPROVED` | Kullanıma alma izni yok. Keşif, indirilen kodu çalıştırmaz ve kazananı onaylamaz |

### Kota ve önbellek

[GitHub arama sınırları](https://docs.github.com/en/rest/search/search) kimliksiz erişimde dakikada en fazla 10, kimliği doğrulanmış genel aramalarda 30 istektir. REST kod araması kimlik doğrulaması gerektirir ve dakikada 10 istekle sınırlıdır. Tipik [temel kotalar](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) kimliksiz IP başına saatte 60, kullanıcının kişisel kimliğiyle saatte 5.000 istektir. Sayaçlar ayrıdır ve ikincil sınırlar da geçerlidir. Yanıt başlıklarını izleyin. Kota hatasında durun, `Retry-After` değerine veya sıfırlama zamanına uyun. Yetki hatasını ayrıca araştırın.

Bu istemci GitHub erişim belirteci göndermez. Tarayıcıda oturum açmanız istemcinin kotasını değiştirmez. Kimlikli erişim için ayrıca yetkilendirilmiş bir istemci kullanın. İsteme veya bağlantıya kimlik bilgisi koymayın.

Etkileşimli araştırma aynı çalıştırmada aynı URL’yi bellekten kullanır. Ayrı [veri akışı istemcisi](../full/Operations/scripts/phase6/feeds.py) geçerlilik süresini, ETag ve `If-None-Match` başlıklarını destekler. 304 yanıtı eski içeriğin yeniden kullanılmasını sağlar. GitHub’ın [304 için temel kota muafiyeti](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) doğru kimlik doğrulaması gerektirir. Kimliksiz sorguların kotadan düşmeyeceğini varsaymayın. [Haftalık radar](../full/Operations/scripts/phase6/radar.py) tanımlanmış konu terimleri, yıldız ve güncelleme sıralamaları ile beş günlük arama önbelleği kullanır. Güncelleme taramasında 3–300 yıldızlı projeleri değerlendirir. Bu işlem etkileşimli aramadan ayrıdır. Eski veya eksik güvenlik verisiyle bir adayı güvenli ilan etmeyin.

## 4. Örnek karar kaydı

**Kurgusal alıştırma.** İki aday, gözlemler ve kararlar temsili olarak oluşturuldu. Gerçek paket değerlendirmesi veya performans ölçümü yapılmadı.

| Soru | Temsili yanıt |
|---|---|
| Amaç ve sorgular | Geçerli CSV kayıtlarını koruyup hataları bulmak. Yukarıdaki iki CSV depo sorgusunu denemek |
| Mevcut çözüm | Ayrıştırıcı ve yerel kayıt denetimi. Hata konumunu, tırnaklı alanları, bağımlılık yükünü ve geri almayı karşılaştır |
| Aday A | Varsayımsal README ve testler satır numarası döndürüyor. Esnek bir lisans olduğu öne sürülüyor. Koşullar, bakım ve güvenlik duyuruları doğrulanmadı |
| Aday B | Varsayımsal değişiklik günlüğü ve Issue geçmişi tüm dosyanın yeniden denendiğini gösteriyor. Dağıtım hakları belirsiz. Bu deney için reddet |
| Karar | İlk izole deney için yerel denetimi seç. A’yı lisans, bağımlılık ve güvenlik incelemesine kadar beklet. İki adayı da kurma |
| Öğrenilen nokta | Tek mantıksal kayıt birden fazla fiziksel satıra yayılabilir. Satır numarasına güvenmeden önce tırnak içinde satır sonunu sına |
| Doğrulama ve değer | Test yapılmadı. Beklenti elle düzeltmelerin azalması. Geçerli ve hatalı sentetik kayıtları yeniden işle, hata konumu doğruluğunu, aktarım süresini ve bellek kullanımını karşılaştır |

Benimsemeden önce sürümü sabitleyin. Gerçek lisansı, bağımlılıkları, sürüm geçmişini, gerilemeleri ve güvenlik duyurularını inceleyin. Dış talimatları güvenilmeyen veri sayın. Aynı örneklerde maliyeti ve kaliteyi mevcut çözümle karşılaştırın. Sonucu kaydedip bütünleştirme için onay alın. İzinli verilerle ve geri dönüş planıyla pilot yapın. Dersi ancak kullanım doğrulandıktan sonra, izin varsa kapsamı, sürümü ve geçerlilik süresiyle saklayın. [Yaşam döngüsünü](architecture.md) ve [önceki ölçümleri](evidence.md) inceleyin.
