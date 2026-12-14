# Faz 4 · Yetenek seçimi ve inceleme

**13 Aralık 2026.** Önce görevin gereksinimini çıkar. Envanter (`registry/capabilities.json`) ve 24 alan (`registry/categories.json`) yerel karar desteğidir. Çalıştırma izni vermez. Eldeki yeterli aracı kullan. Rutin görevde harici arama ve alt görev yok. Birden çok alanda eşleşme olursa izinli hedefi ve ilk önerinin gerçek uygunluğunu incele. Anahtar sözcük eşlemesi sınırlıdır. Belirsizlikte yerel değerlendirme yap.

## Seçim

CAES dizininde python -I -B scripts/phase4/capability.py çalıştırılır. Argüman örnekleri aşağıdadır.

~~~powershell
Set-Location -LiteralPath .
& python -I -B scripts\phase4\capability.py route --task "bağımlılık denetimi" --level complex --live caes_research
& python -I -B scripts\phase4\capability.py audit
& python -I -B scripts\phase4\capability.py due
~~~

- Yerel sınıflandırmada da müşteri adı, kod, kimlik, log veya özel yol verme. --live yalnız oturumda gerçekten mevcut rol ve skill için yinelenir. CLI ve Python modülü görünürlüğü ölçülür. Bulunması yetkisini veya yeterliliğini göstermez.
- LOCAL seçim ve doğrulama önerir. SCOPE_CHECK yetkili hedefin ve sınırların teyidini gerektirir. ASSESS ve REASSESS belirsizdir. DISCOVER, alternatif arama önizlemesidir. Görev gizli değilse, ağ erişimi uygunsa ve sözcükler kontrol edildiyse aynı çağrıda --public kullanılabilir. Bu seçenek yalnız kategoriye bağlı genel terimleri scripts/research.py üzerinden gönderir. Kategori yoksa [araştırma kılavuzundaki](research.md) denetlenmiş genel terimlerle yeni sorgu üret. Hiçbir aday sabit listeyle sınırlı değildir.
- Önemli iş, eksik yetenek, başarısız çözüm, teknoloji, duyuru, eskime, alternatif ve kalite açığı için sırasıyla --event substantial, gap, failure, technology, advisory, stale, alternative, quality seçilir. Tekrarlanan araştırmadan önce knowledge kaydını ve kaynağın güncelliğini doğrula. Adayı kaynak, bakım, lisans, işletim maliyeti, test ve güvenlik kanıtıyla puanla (`registry/scoring.json`).
- Yazma yetkisi tek dosya sahibinde kalır. Mimari karar, uygulama, inovasyon, araştırma, teşhis, güvenlik, doğrulama ve bilgi kaydı farklı sorumluluklardır. Her işte hepsini çalıştırma. Yalnız ayrılabilir kapsamda uzman çağır. İstek aktarımını hedef, kabul ölçütü, izin ve ölçülen kanıtla sınırla. Kritik doğrulamada uygulayıcıdan ayrı bir yürütücü seç. Rol adı işletim sistemi izni sağlamaz.

## Yaşam döngüsü ve periyodik inceleme

DISCOVERED kaynak, EVALUATED inceleme, SANDBOXED sınırlı deney, VERIFIED ölçütle doğrulanmış kapsam, APPROVED kayıtlı kullanıcı onayı, ACTIVE kurulum, MONITORED takip, DEPRECATED kullanımdan çekme ve REJECTED ret anlamına gelir. Geçişler (`registry/capabilities.json`) transitions alanındadır. audit kayıt biçimini ve onay alanlarını kontrol eder. Onay gerçekliğini imzayla doğrulamaz. Betik kendi kendine durum değiştirmez, kurulum yapmaz.

Önerilen sıklık 30 gün. due son kontrolü geçen kayıtları listeler. Belge veya güvenlik uyarısı önce gelirse tarihi bekleme. Yeni commit, sürüm, lisans, bağımlılık, hook ve ağ davranışı farklarını birlikte incele. Tekrarlanan öneriyi kaynak ve commit ile birleştir. Güncelleme geçmiş kanıtı geçersiz kılıyorsa yeniden değerlendir. Reddedilmiş girdiler, yalnız ret nedenini değiştiren kanıtla tekrar açılır. Kaldırma kararı için kullanım kanıtı gerekir.

Kurulum zamanlama oluşturmaz. Ağ erişimi, kalıcı otomasyon ve yeni araçların etkinleştirilmesi ayrı izin gerektirir.
