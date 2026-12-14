# Yönetim ve kurtarma

Kurulu caes dizininde her komutun önüne python -I -B caes.py ekle. Tüm değişiklikler ayrı niyet gerektirir.

| Komut | Kapsam |
|---|---|
| brief | Konuya özgü kısa özet. --terms yalnız çevrimdışı arama önizlemesi |
| origin | Bağımsız HTTPS hedefi ve yollar, standart girdide sayfa kanıtı |
| journey | Anonim gözlem grafiği ve dönüş durumu |
| product | Ağırlıklı kalite ve kritik engeller. --topic ile --save yalnız anonim özet için |
| status | Sürüm, kritik duyurular, son başarı ve temel durum |
| doctor | Dosya özetleri, uyumluluk ve görev durumu. --public GitHub kotasını okur. --save yerel rapor yazar |
| inventory | 23 kayıt ve adaylar |
| radar | Haftalık önizleme, --topic web isteğe bağlı |
| security | Beş açık npm paketi için duyuru önizlemesi |
| candidates | --topic web veya tüm kuyruk |
| review | Aylık yetenek ve bilgi kontrolü |
| knowledge | Geçerli, tekrar incelenecek ve geri çekilen bilgiler |
| schedule | Yerel görevlerin salt okunur durumu |
| backup | Önizleme. --apply ile yönetilen dosyaların yerel kopyası |
| verify | Bütünlük ve bu dağıtımdaki çevrimdışı testler |
| restore | --file DOSYA --sha ONAYLI_OZET ile planla, --apply ile geri yükle |
| update | İncelenmiş yeni paketin dizinini --file ve manifest özetini --sha ile belirt. Aynı dosya kümesinde daha yüksek sürüm için --apply kullan |
| uninstall | Önizleme. --apply yalnız yönetilen dosyaları kaldırır ve önceki AGENTS.md içeriğini geri koyar |

Ağsız önizlemede yeni kurulumun önbelleği boşsa INCOMPLETE normaldir. radar, security ve review için yalnız izin verilen kaynaklara --public, sonuçları yerelde saklamak için --save kullan. Durum dosyası research/radar/state.json, önceki kopyası previous.json. İlk güvenlik taraması eski kanıta dayanamaz. Etkin içerik indirme veya model çağrısı yok.

Yerel yedekleri ve kullanıcı talimatı içerebilen receipt.json dosyasını özel tut. Yedekler taşınabilir paket parçası değildir. Dosya çakışmasında otomatik silme yapma. Uygulama hatasında değişiklikler geri döner. Güç kesintisinde kayıt defterini ve caes-local-recovery altındaki işlem öncesi kopyayı elle incele. Sistem görevleri çalışan kurulumda kaldırma ve geri yükleme bloke edilir. Paketli sürümün kaldırıcı aracı önceki elle kurulu çekirdeğe uygulanmaz.

Kaynak cihazın zamanlaması bu pakete dahil değildir. 

Kabul örneklerini scripts/test_strategy.py ve knowledge/journey-v1.md içinde bul. Boş kuyruk, kullanıcıdan izin alınmadan sorgu başlatmaz. Beklenen hedef dışarıdan verilmelidir. Görev amacı için geçerli ölçütleri insan denetimiyle seç. Ürün özeti aynı konu içinde 30 gün süresince en fazla iki kategori gösterir. Kaldırmada rapor ve kurtarma kopyaları korunur.
