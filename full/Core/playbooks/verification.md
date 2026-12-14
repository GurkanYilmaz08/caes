# Doğrulama standartları · v1.0

İddia → ölçüt → test → gözlem → durum → sınır. Komut, çıkış kodu, çalışma dizini türü, sürüm ve süreyi gerektiği kadar kaydet. Test edilemeyenleri, başarısız olanları ve ilgisiz kontrolleri ayır.

| İş | Asgari anlamlı kanıt | Risk büyüdüğünde ek kontrol |
|---|---|---|
| Kod | Gerçek hata tekrarı, hedefli regresyon, derleme ve lint | Birim, entegrasyon, bağımsız kod incelemesi |
| Web, mobil, masaüstü | Gerçek kullanıcı akışı, hata durumu, odak ve klavye | Tarayıcı/cihaz matrisi, dokunma, erişilebilirlik, yükleme süresi |
| API, veri | Sözleşme, yetki sınırı, yanlış girdinin reddi | İzole migrasyon, geri dönüş, eşzamanlılık ve sorgu maliyeti |
| Sistem, otomasyon | Sürüm, başlangıç ölçümü, güvenli tekrar | Kesinti, log, performans ve geri yükleme provası |
| Skill ve ajan | Temiz profilde şema, gerçek keşif, negatif kontrol | Yeni oturumda doğru yönlendirme, gereksiz tetiklenmeme ve veri sınırları |

Önemli bağımlılıklarda lisans, desteklenen sürüm, bilinen güvenlik duyuruları, kurulum betiği ve izin değişimini incele. Üretim sırlarını test verisi olarak kullanma. Regresyon eşiğini ölçümden önce belirle. Üçüncü taraf beyanı bağımsız ölçüm yerine geçmez.

- VERIFIED — doğrudan gözlendi ve belirtilen koşullarda tekrar edilebilir.
- DOCUMENTED — kaynakta yer alıyor, yerel davranış henüz sınanmadı.
- HYPOTHESIS — sınanabilir neden veya tahmin.
- UNKNOWN — değerlendirmeye yetecek veri yok.
- FAILED — çalıştırılan test kabul koşulunu karşılamadı.
- BLOCKED — izin, bağımlılık veya ortam testi ya da geçişi engelliyor.

Önemli bir test başarısızsa ilgili fazı ilerletme. Sorunu düzeltip aynı kontrolü tekrar çalıştır. Test çıktısını seçerek başarılı gösterme. Önce ve sonra ölçüm koşulları farklıysa kıyas sınırlamasını belirt.

Doğrulanmış genellenebilir bulguyu knowledge/template.md biçiminde yeni sürüm olarak sakla. Kaynak tarihini, hangi değişiklikte yeniden kontrol edileceğini ve başarısız denemeleri ekle. Kişisel tanımlayıcıları, müşteri kayıtlarını, gizli ayrıntıları, iç adresleri, özel kodu ve ham günlükleri dahil etme. Ana kural değişikliklerini ayrı, sürümlü öneri olarak bırak.

## Tekrarı engelle · 1.3

Başarıyı bağımsız hedefle tanımla. Doğrudan çıktıyı ve aynı kaynaktan türeyen tüketicileri belirle. Eski kabulü geçen yanlış bir örnek üret. En ucuz güvenilir test, tür, şema veya statik kontrol ile reddedildiğini ve doğru örneğin geçtiğini göster. Bir güvenlik sınırını yalnız talimata bırakma. Yüksek riskli durum geçişlerinde tekrar, sıralama, eşzamanlılık ve geri dönüşü sına. Standart testler yetersizse model denetimini ayrıca değerlendir.

İndekslenebilir kişisel sitelerde `caes.py brief --topic web` ve geçerli knowledge/origin-v1.md kaydını kullan. Beklenen adresi ve rotaları çıktının dışında doğrula. `caes.py origin` olumsuzsa yayına uygunluk verme. Başarılı alan kontrolünü dizin veya sıralama kanıtı sayma. Şema değişirse sözleşmeyi gözden geçir.

Kapanışta hangi adımın işe yaradığını, başarısızlığın sebebini, eksik bilgi ve tekrar riskini, neyin çıkarılabileceğini ve otomatik kontrolü kısa değerlendir. Mevcut kanıtı güncelle veya izinli, doğrulanmış, kimliksiz ve yeni ders için kayıt aç. Süreç yararını kabul edilen görev başına toplam token (başarısız deneme ve tüm ajanlar dahil), süre, müdahale, tekrarlanan hata, kullanılan yöntem ve gerçek kullanıcı sonucuyla ölç. Eş kalite koşulunda %20 token azaltma hedeftir. Eksik ölçümü sıfır sayma.

## Ürün kabulü · 1.3

Kapsamlı işte playbooks/research.md içindeki eksik yetenek denetimini kullan. Yeterli iz varsa knowledge/journey-v1.md ile caes.py journey çalıştır. Kritik akışta nodes ile gözlenen işlemlerden başla. Genel erişim, iş sonundaki görünür eylemler ve farklı girişlerden dönüşleri ayrı incele. Son ekrandaki çevrimi, tek hedefe toplanmayı veya eksik bağlamı gerçek etkileşimle yeniden üret. review bir inceleme sinyalidir. Yalnız doğrulanmış ve kullanıcı amacını bozan durumu product eksikliği say. Örneklemde gözlenmeyeni eksik ilan etme. Kullanıcı tarafından verilen veya önceden bilinen bulgu regresyondur. Kör kabulde cevapları, geçmişi ve önerilen kaynakları değerlendirmeden ayır. Sonuçları dondur, sonra cevap anahtarıyla eşleştir. Yeni geçerli bulguları bağımsız kanıtla say. Hatalı alarm, gereksiz arama, çözüm, kullanıcı değeri, token ve başarıyı ayrı izle.

caes.py product standart girdiden anonim JSON alır. Örnek yapıyı scripts/test_strategy.py içindeki Product sınıfında bul. goals her beklenti için id, axis, kind, basis (bağımsız ölçüt kimliği), required ve gerekirse target içerir. observations aynı kimliğe value ve evidence (tekrar edilebilir test veya belge kimliği) bağlar. Belge eşlemesini yerel proje raporunda tut. Ölçülmemiş girdiyi atla. Uygulanmayan isteğe bağlı kriterde na gerekçe kodu kullan. İsimleri ve özel verileri merkeze yazma.

Kabulden önce kritik güvenlik, veri bütünlüğü ve zorunlu fonksiyonları required olarak sabitle. İstismar ve veri kaybı engeli, işlem doğruluğu, ana işin tamamlanması, erişilebilir etkileşim, rakibe göre özgün değer, yükte süre, hedefe ulaşma, kurtarma, bakım desteği, ölçüm kapsaması için uygun gözlenebilir eşikleri seç. Boyut başına geçen kontrol oranı kullanılır. Ağırlık değişirse weights ile toplam 100 ve rationale gerekçesi ver. Eksik kanıt, telafi edilemez hata ve bilinmeyen zorunlu koşulda toplam yok. Başarısız girişleri başarı sayma.

metrics içinde tokens, reused, interventions, acquired, prevented, transfers ayrı isteğe bağlı sayılardır. Bilinmeyen null. --save --topic web ancak kayıt izni varsa kimliksiz özet kaydeder. En son ilgili rapordaki kritik ve tekrarlanan açıkları brief komutunda denetle. Aynı konu farklı proje olabilir. Doğrulamadan güncel iddiaya dönüştürme.
