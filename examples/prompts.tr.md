[English](prompts.md) · [Türkçe](prompts.tr.md) · [Kurulum](../docs/install.md) · [GitHub araştırma rehberi](../docs/github-research.tr.md)

# Codex için örnek istemler

Kurulumdan sonra bir örneği **Codex sohbetine** yapıştırın. Projenize göre amacı, erişim sınırını ve beklediğiniz kanıtı değiştirin. Basit bir metin düzeltmesinde doğrudan görevi vermek yeterli.

| Kurulum | Nasıl çağırırım? |
|---|---|
| [Core](../core/skills/caes/SKILL.md) | Ürün incelemesi, seçenek karşılaştırması veya riskli geçiş için `$caes` |
| [Full](../full/Core/profile/AGENTS.md) | Keşif ve seçim için `$caes-research`, arıza için `$caes-diagnostics`, sonuç ve regresyon kontrolü için `$caes-verification` |

Full tek başına `$caes` kurmaz. Örnek Core ile başlıyorsa Full için başlıktaki adı kullanın. Yalnız Core kuruluysa Full örneklerinde uzman adını çıkarıp isteği doğal dille verin. Uzman dosyaları ve yerel araçlar Core ile gelmez. Skill görünmüyorsa etkin profili ve kurulum klasörünü kontrol edin.

**Açık çağrı** · Core

```text
$caes Bir kullanıcı yarım kalan içe aktarmayı nasıl sürdürebilir? En riskli adımı ve bir kabul testi öner. Salt okunur kal.
```

**Doğal istek** · Skill adı vermeden

```text
Yarım kalan içe aktarmayı devam ettirirken aynı kayıt iki kez yazılabilir mi? Akışı incele ve bunu sınayacak bir örnek ver. Dosya değiştirme.
```

[Codex](https://developers.openai.com/codex/skills/) açıklamaya göre bir skill seçebilir. [v1.4.0 kontrolleri](../docs/evidence.md) dosyaların görünürlüğünü doğruladı. Bağımsız bir model oturumunda otomatik seçim ve ilgili başvuru dosyasının okunması henüz doğrulanmadı. Belirli bir iş akışı gerekiyorsa adıyla çağırın.

Ağ erişimi, paket kurma, ek model oturumu ve kalıcı değişiklikler için gereken izinler geçerlidir. Gerekli veri yoksa gözlemleri varsayımlardan ayrı isteyin.

## 1. Mevcut projeyi denetle

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Bu projeyi salt okunur incele. Kullanıcıları, bağımlılıkları ve kritik veri akışlarını çıkar. Önemli bir akışı ilk adımdan kayıt ve kurtarmaya kadar izle. Güvenilirlik, kullanılabilirlik ve bakım açısından en önemli üç açığı sırala. Her biri için dosya veya gözlem, etki, belirsizlik ve tekrarlanabilir en küçük testi belirt.
```

## 2. Sıfırdan proje geliştir

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Yeni ve boş bir klasörde mevcut çalışma ortamıyla örnek bir ekipman rezervasyon uygulaması geliştir. Sentetik veri kullan. Önce kimlerin rezervasyon yapabileceğini ve saat çakışmalarını nasıl ele alacağını belirle. Tek bir akışı baştan sona uygula, çakışmayı sına ve çalıştırma adımlarını yaz. Paket kurma veya yayın yapma.
```

## 3. Eksik ürün yeteneğini keşfet

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Depo ekibi teslimat kaydı açabiliyor ama bazen ürünlerin yalnızca yarısı geliyor. Görevlinin bundan sonra neler yapabildiğini incele. Bir eksik yetenek ve bu yeteneğe ihtiyaç duyulmayacak bir durum bul. Gözlemleri varsayımlardan ayır. Özellik eklemeden önce bir test öner.
```

## 4. Arayüzü ve kullanıcı deneyimini yenile

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Randevu seçimini dar ekranda ve klavyeyle incele. Mevcut akışı sayfa içi takvimle karşılaştır. Dolu günleri, hataları ve iptal sonrası odağı hesaba kat. En küçük iyileştirmeyi ve görevin tamamlandığını gösterecek ölçütü öner. Göremediğin görünümleri belirt.
```

## 5. GitHub’da ihtiyaca göre araştır

Full · [GitHub araştırma rehberi](../docs/github-research.tr.md)

```text
$caes-research İçe aktarmadan önce hatalı CSV satırlarını yakalamak istiyoruz. Önce mevcut araçları kontrol et. Sorundan iki genel GitHub sorgusu türet ve filtrelerini göster. İzin varsa az yıldızlı bir aday da içeren küçük bir örneklemi incele. Lisansı, bakımı, kanıtı ve yerel alternatifleri karşılaştır. Gerçekte neleri kontrol ettiğini yaz. Üçüncü taraf kodu kurma veya çalıştırma.
```

## 6. Teknolojileri ve mimarileri karşılaştır

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Yoğunluğu dalgalanan görsel işleme görevlerinde mevcut veritabanı kuyruğunu ayrı bir mesaj aracısıyla karşılaştır. Veri dayanıklılığı ve kurtarma hedefleri aynı kalsın. İşletim yükünü, hata biçimlerini ve geçiş maliyetini değerlendir. Hangi yük ölçümü önerini değiştirirdi?
```

## 7. Yeni uzmanlık kazan

Full

```text
$caes-research Tekrarlanan etkinliklerde saat dilimlerini doğru yönetmeyi öğrenmemiz gerekiyor. Mevcut bilgiyi, incelenecek birincil kaynağı ve atlanan ya da iki kez yaşanan yerel saatleri içeren küçük bir alıştırmayı belirle. Başarı ölçütlerini ve yeniden kullanım için gereken kanıtı yaz. Test edilene kadar bu yeteneği doğrulanmamış olarak işaretle.
```

## 8. Windows sorununu teşhis et

Full

```text
$caes-diagnostics Yetkili Windows test bilgisayarında uygulama oturum açıldıktan sonra yavaş başlıyor. İlk açılışla sonraki açılışı karşılaştır. Salt okunur gözlemlerle disk yoğunluğunu uygulamanın başlatma işlerinden ayır. Ham günlük paylaşmadan kanıtları özetle. Servisleri, başlangıç öğelerini ve ilkeleri değiştirme.
```

## 9. Linux sunucusunda servis teşhisi yap

Full

```text
$caes-diagnostics Linux üzerindeki işleyici her sabah geride kalıyor. Yalnız izinli, salt okunur ölçümlerle aynı zaman aralığındaki kuyruk uzunluğunu, CPU kısıtlamasını ve veritabanı bekleme süresini karşılaştır. Olası nedenleri sırala ve bunları ayıracak sonraki gözlemi belirt. Yeniden başlatma veya yetki yükseltme yapma.
```

## 10. Güvenlik kontrollerini denetle

Full

```text
$caes-verification Kayıt maskeleme politikamızı yerel testlerle karşılaştır. Yalnızca sahte değerlerle başarısız olması gereken bir örnek ve görünür kalması gereken yararlı bir mesaj öner. Kapsam boşluklarını ve en küçük regresyon kontrolünü belirt. Üretim günlüklerine ve kimlik bilgilerine erişme.
```

## 11. Performansı iyileştir

Full

```text
$caes-verification Mevcut ve önerilen rapor üreticilerini aynı sentetik girdide karşılaştır. Isınma turunu tekrarlı ölçümlerden ayır. Çıktı eşitliğini, gecikmeyi ve en yüksek bellek kullanımını kontrol et. Örneklem büyüklüğünü, değişkenliği ve geri dönüş eşiğini yaz. Çalıştıramazsan yöntemi ver ve sonuçları bilinmiyor olarak işaretle.
```

## 12. Token tüketimini azalt

Full

```text
$caes-verification Verilen kimliksiz görev özetlerinde yalnızca eşdeğer işleri karşılaştır. Tekrarları ve yardımcı ajan tüketimini bir kez say. Eksik toplamları ve kabul hatalarını belirt. Bağlamı küçültecek bir değişiklik ve kaliteyi koruyacak bir kontrol öner. Karakterlerden token tahmini yapma, yeni oturum açma.
```

## 13. Rakip ürünleri araştır

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes İki güncel randevu ürününün iptal edilen randevuyu nasıl ele aldığını karşılaştır. İzinli açık belgeleri kullan, her gözlemi tarihle ve tanıtılan davranışı uygulamalı kanıttan ayır. Küçük bir klinik için özgün bir iyileştirme ve değerini ölçme yöntemi öner.
```

## 14. Proje işlerini düzenle

Core · Full kullanıyorsanız ilk sözcüğün yerine `$caes-research` yazın.

```text
$caes Gece yapılan toplu aktarımı artımlı güncellemelere dönüştürmek için plan hazırla. Gerekli uzmanlıkları, bağımlılıkları ve kabul kanıtlarını belirle. Her iş paketine tek sorumlu, geri dönüş noktası ve durma koşulu ata. Tek yürütücüyle planla, bağımsız inceleme gerektiren adımları belirt. Ajan başlatma.
```

## 15. Bir hatadan ders çıkar

Full

```text
$caes-verification Düzeltilmiş bir yuvarlama hatası kütüphane güncellenince tekrarlandı. Verilen önceki ve sonraki testleri oku. Tetikleyici koşulu, kanıtı, regresyon örneğini ve geçerlilik sınırını içeren kimliksiz bir ders taslağı yaz. Başka bir projede neyin yeniden sınanacağını belirt. Henüz kaydetme.
```

## 16. Yeni bir yöntem araştır

Full

```text
$caes-research Örneklere dayanan testlerimiz tarih aralıklarındaki uç durumları kaçırıyor. İzin varsa güncel birincil kaynaklarla özellik tabanlı testleri mevcut örnekleri genişletmekle karşılaştır. Aynı hata girdileri ve inceleme bütçesiyle geri alınabilir küçük bir deney tasarla. Hangi sonuçta yöntemi benimseyeceğimizi, erteleyeceğimizi veya reddedeceğimizi belirle.
```
