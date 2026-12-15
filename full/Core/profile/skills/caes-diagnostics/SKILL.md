---
name: caes-diagnostics
metadata:
  internal: "true"
description: Windows, Linux, sunucu, ağ bağlantısı ve uygulama arızalarında salt okunur teşhis, kök neden ve güvenli geri dönüş planı için kullan.
---

# Teknik teşhis

1. Yetkili hedefi, sürümü, etkilenen kullanıcı işlevini ve olay zamanını doğrula. {{CAES_ROOT}}\playbooks\diagnostics.md içinden ilgili platformu seç. İlk ölçümü kaydet. Gereksiz kişisel veriyi toplama.
2. Hata kaydı, metrik, son değişiklik ve bağımlılık durumunu aynı zaman dilimine taşı. İstek yolunu katmanlar arasında izle. Belirti ile kök nedeni ayır. İki olası neden ve her birini çürütecek düşük riskli gözlem belirle.
3. İşletim sistemi ve sürümle eşleşen resmî belgeyi kontrol et. Müdahalesiz çözümü, geri dönüşü ve kalıcı düzeltmeyi etki ve riske göre kıyasla. Sadece yetkili kapsamda çalış.
4. Müdahale öncesi yedeği, geri yükleme yöntemini, durma eşiğini ve sorumluyu belirt. Yönetici işlemi, kayıt defteri, güvenlik yazılımı, ağ kuralı, kesinti veya veri silme için gereken açık onay yoksa ilgili değişikliği durdur. Teşhis rolünde yalnızca öneri üret.
5. Yetkili düzeltmeden sonra aynı koşullarda yeni ölçüm al. Uçtan uca kullanıcı işlemini, yan etkileri ve tekrarı kontrol et. Ölçülemeyen sonucu UNKNOWN olarak bırak. Kanıtı özetle.
