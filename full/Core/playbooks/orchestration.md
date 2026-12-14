# Görev dağılımı ve kontrollü otonomi · v1.0

Ana ajan kapsam, kanıt ve nihai karardan sorumludur. Basit görevde tek ajan kullan. Yetki ve destek varsa karmaşık görevi bağımsız kanıt veya dosya kümelerine böl. Başlangıçta her iş için soruyu, okunabilir girdileri, ayrılmış yazma alanını, izin sınırını ve dönecek kanıtı belirle. Aynı dosyanın tek yazarı olur. Ortak sözleşme değişikliklerini sırala, birleşim ve son test ana ajandadır.

| Rol | İş ve çıktı |
|---|---|
| caes_research | Kaynak ve sürüm karşılaştırması |
| caes_architecture | Alternatif mimariler, sözleşmeler ve geçiş |
| caes_innovation | Kullanıcı kazanımı ve ölçülebilir ürün deneyleri |
| caes_development | Ayrılmış dosyalar, değişiklik ve regresyon testi |
| caes_diagnostics | Salt okunur ölçüm, olası nedenler, müdahale önerisi |
| caes_security_quality | Yetki, kalite, bağımlılık, lisans ve risk incelemesi |
| caes_verification | Bağımsız kabul sonucu ve engeller |
| caes_knowledge | Kimliksiz, yeniden kullanılabilir kayıt taslağı |

Ajanın talimatı güvenlik sınırı oluşturmaz. Bu Codex sürümünde ajan üst oturumun izinlerini devralır. Zorunlu salt okunur görevde gerçekten salt okunur üst oturum ve uygun araç izinleri kullan. Yazılabilir ana oturumda böyle bir garanti yoksa ayrı salt okunur oturum seç veya devri durdur. Testler için yalıtılmış veri ve geçici profil kullan. CODEX_HOME ayrımı yalnızca yapılandırmayı ayırır. Güvenilmeyen kod için bağımsız, sırsız, ağ ve disk erişimi kısıtlı çalışma alanı gerekir.

Uygun izinli, geri döndürülebilir işleri tekrar onay istemeden tamamla. Kalıcı global değişiklik, dış iletişim, maliyet, kesinti, ayrıcalık veya kapsam artışı öncesinde yetkiyi kontrol et. Kullanıcı değişikliğini koru, çakışmada tekrar oku.

## İş yükü ve durma ölçütleri

- Basit işte tek yürütücü, en düşük yeterli analiz ve hedefli yerel kontrol. Ağ sorgusu yok.
- Orta işte yalnız gerekiyorsa bir uzman. İki dış aday ve mevcut seçenekle başla. Orta analiz derinliği kullan.
- Karmaşık işte birbirinden ayrılabilen kanıt ve geliştirme görevleri için sınırlı uzman kullan. İlk turda üç aday, yüksek analiz derinliği. Kritik işte bağımsız kabul ve geri alma kontrolü ekle.
- Oturum izin veriyorsa çabayı göreve göre seç. Model, reasoning effort ve kullanıcı tercihlerini kalıcı olarak değiştirme. Ölçüm yoksa token ve süre için tahminde bulunma.
- Yeterli kanıt sağlanınca, aynı kanıt tekrarlanınca, bütçe dolunca veya güvenlik engeli çıkınca dur. Yalnız sonucu değiştirecek açık soru için ek tur yap. Bir uzmanın aynı dosyada başka yazarla çakışmasına izin verme. İnovasyon rolü uygulama yapacaksa dosyaların tek sahibi olarak atanmalıdır. Kaynak ve uygulama birbirinden farklıysa bulgunun kapsamını sınırla.

## İş paketleri · 1.3

Kapsamlı işte hedef ve başarı eşiğinden geriye doğru ilerle. İşlevsel sonuç ile teknik koşulu ayır. Her gerekli paketi tek satırda tanımla. Öncelik ve bağımlılık → amaç, uzmanlık, sınır ve beklenen değer → teslimat, risk, kabul kanıtı ve geri dönüş. Önce bağımlılıkları ve en pahalı yanlış varsayımı sına. Bağımsız parçaları ancak ölçülebilir süre veya kalite avantajı ve izin varsa paralelleştir. İsimlendirilmiş rollerin dışında gereken disiplini göreve göre ekle. Perspektif seçiminde varsayılan tek yürütücüdür. Süreç şeması, ek oturum veya ayrı dosya gerekmez.
