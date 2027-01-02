# Kanat ve Köprü: üretim kuralları

Türkçe mühendislik ve ulaşım hikâyeleri. Yüz yok, çizimli anlatım, özgün müzik.

## Tutundurma (en önemli bölüm)
- İlk kare tek başına merak uyandırır: yazı 0. saniyede tam görünür, hareket başlamıştır.
- İlk 1-2 saniye: herkesin bildiğini sandığı bir şeyi bozan kısa iddia ("Bu tren viraja giriyor. Direksiyonu yok!").
- 2-5 saniye: cevabı söylemeden soruyu büyüt. En yaygın yanlış cevabı göster ve çürüt.
- Asıl cevap ortada başlar, son parça sona kalır.
- Short: 20-25 sn, her 2-3 saniyede görüntü değişir, son cümle ilk cümleye bağlanır (döngü). Neredeyse hareketsiz saniye en fazla 1-2.
- Short'un 5-10. saniyeleri en güçlü olaydır (S01 izleyicisinin en çok kaybedildiği yer). Açıklama ve kesit bu aralıkta durmaz, olayın içinde anlatılır.
- Uzun video: 3-6 dk, ilk 10 saniyede soru + sonucun ucu, her 30-40 saniyede yeni soru.
- Selamlama, logo girişi, "abone ol" ile başlama yok.
- Başlık vaadi videoda tutulur. Yanıltıcı başlık ya da kapak yok.

## Özgünlük
- Her videoda konu, sahne, renk paleti, kamera ve müzik (tempo, ton) öncekinden farklı olur.
- Önceki videonun sahneleri kopyalanmaz. Ortak olan yalnızca araçlar (lib.js, ses.py, yap.py).
- Başka kanalların görüntüsü, müziği, metni kullanılmaz. Marka logosu ve gerçek kişi çizimi yok.

## Doğruluk
- Her bilgi en az iki güvenilir kaynaktan doğrulanır, kaynaklar açıklamaya yazılır.
- Abartılı çizimde "Çizim abartılıdır" notu olur. Emin olunmayan sayı kullanılmaz.
- Can kaybı olan olaylar saygılı ve kısa anlatılır, kapakta kullanılmaz.

## Teknik
- Short 1080x1920, uzun 1920x1080, 30 fps, 100 MB altı. Ses -16 ile -13 LUFS, tepe -1 dB altı.
- Short yazıları y=1250-1420 aralığında, sağ kenardan 80 px içeride. Alt 400 px boş (YouTube düğmeleri).
- Önce kontrol kareleri çizilir ve bakılır, sonra bir kez tam çizim yapılır.

## Yayın
- Yüklerken default_language tr girilir. Türkçe seslendirme varsa default_audio_language da tr girilir; konuşma yoksa boş bırakılır.
- Yükleme aracı günde 1 videoya izin veriyor, hak her gün 11.00 civarı yenilenir.
- Videolar gizli yüklenir ve en az 24 saat sonrasına zamanlanır. Kanal sahibi o sürede durdurabilir.
- Yalnızca dürüst büyüme: bot, sahte izlenme, toplu yorum, karşılıklı abonelik yok.
