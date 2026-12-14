# Windows ve Linux teşhisi · v1.0

Önce kapsamı ve platformu doğrula. Hassas günlük satırlarını çalışma alanı dışına çıkarma. Aşağıdakiler izinli hedefte ihtiyaca göre seçilen gözlemlerdir.

| Kanıt | Windows | Linux |
|---|---|---|
| Sürüm | Get-CimInstance Win32_OperatingSystem | cat /etc/os-release ve uname -r |
| Servis durumu | Get-Service -Name ile onaylı servis | systemctl status ile ilgili birim |
| Olaylar | Get-WinEvent -FilterHashtable ile kısa zaman aralığı ve ilgili kaynak | journalctl -u ile aynı zaman aralığı |
| Kaynak | Get-Process ve Get-Volume | uptime, free -h, df -h |

Yetki hatasını kaydet, kendiliğinden yükseltme. Önce doğru makine, dağıtım, saat dilimi ve bileşen sürümünü eşleştir. Son başarılı işlem ile ilk hatanın arasındaki değişiklikleri ara. Örneklem aralığını ve sıklığı sabitle. Gözlemi beklenen değerle kıyasla. Aynı anda bir değişken sınayarak iki hipotezi ayır. İşletim sistemi üreticisinin sürümle eşleşen belgesini kullan.

Müdahale için kayıp, kesinti ve geri alınabilirlik değerlendirmesi yap. Erişim, güvenlik ayarı, kayıt defteri, firewall, veri kaybı, yönetici işlemi ve servis kesintilerinde gerekli açık onayı kaydet. Başlangıç durumu, doğrulanmış yedek, geri alma adımı ve durma eşiği olmadan riskli işlem başlatma. Değişiklikten sonra aynı pencere ve ölçümle, ayrıca gerçek kullanıcı akışıyla doğrula. Belirti azalmasını kök neden kanıtı sayma.
