---
name: caes-verification
metadata:
  internal: "true"
description: Önemli değişiklik, bağımsız kabul, regresyon veya tamamlanan işten doğrulanmış ders çıkarma gerektiğinde kullan.
---

# Doğrulama ve öğrenme

Merkez {{CAES_ROOT}}. İddia ve kabul ölçütünü belirle. İş türüne göre playbooks/verification.md tablosundan gerekli kontrolleri seç. Komutları proje tanımlarından doğrula. Önce ve sonra aynı koşulları kullan.

Temiz profil, bağımsız süreç veya incelemeyle olumlu, olumsuz ve regresyon durumlarını sına. Üretim verisi kullanma. Gözlem ile sınırını raporla. VERIFIED, DOCUMENTED, HYPOTHESIS, UNKNOWN, FAILED ve BLOCKED ayrımını koru. Başarısız kritik kontrolde ilerleme.

Kapsamlı işin sonunda yalnızca tekrar kullanılabilir VERIFIED bulguyu ele al. knowledge içinde aynı sorun, sürüm ve kapsamı ara. Karar öncesinde ilgili knowledge kaydının sürümünü, son doğrulamasını ve kaynak kanıtını karşılaştır. Koşullar değişmişse önce yeniden ölç. Başarısız bir denemeyi ancak gözlenen sınırıyla kaydet. HYPOTHESIS veya DOCUMENTED bilgisini doğrulanmış sonuç olarak yükseltme. Geçerli kaydı çoğaltma. Yeni kanıt varsa knowledge/template.md ile tarihli, kimliksiz kayıt oluştur. Özel veri, sır veya ham günlük ekleme. Yazma yetkisi yoksa taslak sun. Skill iyileştirmesini öneri olarak bırak.
