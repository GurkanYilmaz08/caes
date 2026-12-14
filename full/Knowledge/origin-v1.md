# Çevrimdışı yayın kimliği denetimi · 1.0

VERIFIED · 13 Aralık 2026 · Statik App Router HTML ve HTTP üst verileri. Bağımsız hedef, yayımlanması beklenen yollar ve tekil mutlak adres gerekir. Sitemap veya HTML kendi beklenen değerini sağlayamaz. Aynı yanlış kökten türemiş alanların birbirini tutması yeterli değildir.

- Eski yol kontrolü canlı örnekte 11/11, mevcut derleme örneğinde 11/11 yolu kabul etti. Hedef alan adı karşılaştırması her sette 11 uyuşmazlık gösterdi. İki set aynı siteye aittir. Genelleme ve sıralama ölçümü yok.
- Hedefi ayrı doğrula. Tek kökü değiştirerek hatayı yeniden üret. HTML, sosyal adresler, kişi veya makale ana kimliği, robots, harita ve yönlendirmeyi ayrı denetle. Haritadan dışlanan içerik için ayrı kural kullan. Aykırı sonucun giderildiği ancak yeni çıktı ile doğrulanır.
- Merkezde caes.py origin --origin https://example.org --routes / /cases ile standart girdiden normalize JSON al. Şema ve olumsuz örnekler scripts/test_strategy.py içinde. Eksik gözlemi başarı sayma. Bu kontrol bir tarayıcı, arama dizini, tam JSON-LD veya robots ayrıştırıcısı değildir.
- Geçerliliği alan adı, rota sözleşmesi, şema veya dağıtım değişiminde yeniden sına. Uyuşmazlıkta yayımlama, son doğrulanmış sürümü koru.

[Google](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) · [MADR karar ve doğrulama](https://github.com/adr/madr/blob/0aeec91ad7d208ecc1e8244b4d8b73ee11aeb26d/template/adr-template.md) · [Pstack süreçten kontrole](https://github.com/michael-denyer/pstack-claude/blob/6ebb13ae532cc41940b4b03a1034cb2bcf981fbb/plugins/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)
