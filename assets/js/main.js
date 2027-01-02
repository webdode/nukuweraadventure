/* ==========================================================
   Cave Tubing Ubud Bali — main script (all pages)
   ========================================================== */
(function () {
  "use strict";

  /* ---------- CONFIG (edit here — Publish Rates only) ---------- */
  const CONFIG = {
    whatsapp: "6285156611770", // nomor WhatsApp reservasi
    email: "gatotmananta@gmail.com",
    publishRates: {
      foreigner: {
        tubing: 600000,
        swing_tubing: 850000,
        cycling_tubing: 1200000,
        trekking_tubing: 900000,
      },
      domestic: {
        tubing: 300000,
        swing_tubing: 550000,
        cycling_tubing: 750000,
        trekking_tubing: 550000,
      },
    },
  };

  const fmt = (n) => "IDR " + n.toLocaleString("id-ID");
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const getStore = (k) => { try { return localStorage.getItem(k); } catch (_) { return null; } };
  const setStore = (k, v) => { try { localStorage.setItem(k, v); } catch (_) {} };

  /* ---------- Support opening local files via file:// (Safari/Chrome) ---------- */
  const fixLocalHref = (href) => {
    if (!href || /^(https?:|mailto:|tel:|#|javascript:)/i.test(href)) return href;
    const [base, hash] = href.split("#");
    const [pathPart, query] = base.split("?");
    if (pathPart.endsWith("/") || pathPart === "." || pathPart === "..") {
      const normalized = pathPart.endsWith("/") ? pathPart + "index.html" : pathPart + "/index.html";
      return normalized + (query ? "?" + query : "") + (hash != null ? "#" + hash : "");
    }
    return href;
  };
  const fixAllLocalLinks = () => {
    if (window.location.protocol !== "file:") return;
    $$("a[href]").forEach((a) => {
      const orig = a.getAttribute("href");
      const fixed = fixLocalHref(orig);
      if (fixed !== orig) a.setAttribute("href", fixed);
    });
  };
  fixAllLocalLinks();

  /* ---------- Indonesian translations (shared + home page) ---------- */
  const ID = {
    skip: "Langsung ke konten",
    "nav.tubing": "Cave Tubing",
    "nav.swing": "Swing",
    "nav.cycling": "Bersepeda",
    "nav.trekking": "Trekking",
    "nav.prices": "Harga",
    "nav.gallery": "Galeri",
    "nav.blog": "Blog",
    "nav.location": "Lokasi",
    "nav.book": "Pesan Sekarang",
    "per.person": "/ orang",

    "hero.badge": "Wisata Cave Tubing Viral di Ubud · Tegallalang Bali",
    "hero.h1": "<em>Cave Tubing</em> Ubud Bali",
    "hero.tagline": "Petualangan Tubing Menyusuri Goa Bersejarah Era Kolonial Jepang",
    "hero.lead": "Mengapung melewati 15 goa tersembunyi, ngarai hutan tropis, dan sungai jernih di Sapat, Tegallalang — hanya 25 menit dari Ubud. Wisata cave tubing paling tren di Bali untuk teman, pasangan, dan keluarga.",
    "hero.cta1": "Booking Cave Tubing",
    "hero.cta2": "Lihat Harga",
    "hero.price": "🔒 Harga Spesial Terkunci — Booking Online untuk Membuka (Termasuk Makan Siang)",
    "stat.caves": "Goa bersejarah",
    "stat.duration": "Durasi di air",
    "stat.sessions": "Trip setiap hari (WITA)",
    "stat.price": "Harga Spesial Online",

    "exp.tag": "Ubud · Bali",
    "exp.eyebrow": "Pengalaman Viral",
    "exp.title": "Rasakan serunya <span>Cave Tubing Ubud</span> yang lagi tren di Bali",
    "exp.p1": "Naik ke ban oranye dan biarkan arus sungai alami membawamu melewati 15 goa bersejarah peninggalan kolonial Jepang yang terpahat di tebing Sapat, Tegallalang.",
    "exp.p2": "Memadukan percikan arus ringan, terowongan bawah tanah yang eksotis, dan pemandangan hutan tropis alami, Lazy Cave River Tubing Ubud jadi aktivitas wajib di Bali — didampingi pemandu lokal berpengalaman sepanjang perjalanan.",
    "f1.t": "15 Goa Bersejarah",
    "f1.d": "Melewati terowongan tebing gelap & terang yang eksotis.",
    "f2.t": "Air Stabil Selutut",
    "f2.d": "Selalu setinggi lutut orang dewasa meski hujan deras — diatur penjaga dam.",
    "f3.t": "Hutan Tropis Alami",
    "f3.d": "Tebing berlumut, sulur hijau, dan lembah dekat Ubud.",
    "f4.t": "Aman untuk Semua Usia",
    "f4.d": "Usia 3 thn ke atas sudah bisa main sendiri (single tube); <3 thn tandem dengan orang tua.",
    "exp.cta": "Amankan Tempatmu",

    "how.eyebrow": "Cara Kerja",
    "how.title": "Petualangan Cave Tubing, <span>langkah demi langkah</span>",
    "how.sub": "Mudah, aman, dan terorganisir — cukup bawa semangat petualanganmu.",
    "s1.t": "Pesan & Datang",
    "s1.d": "Reservasi via WhatsApp, lalu check-in di base kami di Sapat, Tegallalang (25 menit dari Ubud).",
    "s2.t": "Perlengkapan & Shuttle",
    "s2.d": "Pakai helm & pelampung, dengarkan briefing keselamatan, lalu naik shuttle menuju titik start sungai.",
    "s3.t": "Susuri 15 Goa",
    "s3.d": "Mengapung melewati goa bersejarah, ngarai hutan, dan arus tenang didampingi pemandu.",
    "s4.t": "Bilas & Makan Siang",
    "s4.d": "Bilas di kamar mandi dan ruang ganti kami, lalu nikmati makan siang (Nasi Goreng atau Mie Goreng) di akhir trip.",
    "sch.title": "Trip Setiap Hari · 10.00 – 17.00",
    "sch.sub": "Pilih jam mulai favoritmu — klik jam untuk memesan.",
    "sch.n1": "Mohon datang minimal <strong>15 menit sebelum</strong> jam mulai untuk registrasi dan briefing keselamatan.",
    "sch.n2": "Jika kamu <strong>booking online</strong>, pastikan <strong>pembayaran sudah selesai sebelum tiba</strong> di lokasi.",

    "pkg.eyebrow": "Paket & Publish Rate",
    "pkg.title": "Harga publish jelas, <span>cave tubing</span> tak terlupakan",
    "pkg.sub": "Harga publish resmi untuk tamu Foreigner dan Domestik / Lokal (wajib KTP / KITAS) — atau booking online untuk membuka harga spesial eksklusif kami.",
    "pkg.save": "🔒 Harga spesial khusus booking online",
    "pkg.cardTitle": "Cave Tubing · 15 Goa",
    "opt.online": "Booking Online",
    "opt.onlineD": "Harga spesial eksklusif — dibuka lewat booking online",
    "price.locked": "Harga Spesial Online",
    "opt.foreigner": "Foreigner — Publish Rate",
    "opt.foreignerD": "Harga publish tamu mancanegara",
    "opt.domestic": "Domestik / Lokal — Publish Rate",
    "opt.domesticD": "Wajib menunjukkan KTP atau KITAS asli saat check-in",
    "pkg.desc": "Trip Cave Tubing sudah termasuk semua fasilitas di bawah ini. Trip dimulai setiap hari pukul 10.00 – 17.00.",
    "inc.1": "Durasi tubing di air 35 menit",
    "inc.2": "Usia 3 tahun ke atas sudah bisa main sendiri (single tube); di bawah 3 tahun tandem dengan orang tua",
    "inc.3": "Makan siang di akhir trip (Nasi Goreng atau Mie Goreng)",
    "inc.4": "Perlengkapan keselamatan & aktivitas standar (ban, helm & pelampung)",
    "inc.5": "Loker, ruang ganti, shower, shampo & sabun",
    "inc.6": "Pemandu profesional",
    "inc.7": "Sudah termasuk asuransi (cover insurance)",
    "inc.towel": "<span>🧺</span><span><strong>Catatan penting:</strong> Untuk handuk mandi (bath towel), tamu membawa sendiri.</span>",
    "pkg.transport": "Butuh antar-jemput hotel dari Ubud atau area Bali? Kirim pesan ke kami untuk tarifnya.",
    "pkg.book": "🔒 Buka Harga Spesial Online",
    "rates.title": "Daftar Harga <span>Publish Rate</span> Resmi",
    "rates.sub": "Aktivitas tunggal dan paket combo — semua tarif di bawah adalah harga publish resmi per orang.",
    "rates.forTitle": "Foreigner / Mancanegara",
    "rates.forSub": "Harga publish per orang",
    "rates.domTitle": "Domestik / Lokal",
    "rates.domSub": "Harga publish per orang · Wajib KTP / KITAS",
    "rates.pubPill": "Publish Rate",
    "rates.ktpPill": "Wajib KTP / KITAS",
    "rates.singleLbl": "Aktivitas Tunggal",
    "rates.comboLbl": "Paket Combo",
    "rates.tubing": "Cave Tubing (15 Goa)",
    "rates.cycling": "Village Cycling",
    "rates.swing": "Jungle View Swing",
    "rates.trekking": "Village Trekking",
    "rates.cSwing": "Swing + Cave Tubing",
    "rates.cCycling": "Cycling + Cave Tubing",
    "rates.cTrekking": "Trekking + Cave Tubing",
    "ktp.title": "Penting untuk Harga Domestik / Lokal: Wajib Menunjukkan KTP atau KITAS",
    "ktp.desc": "Karena harga Domestik / Lokal berbeda dengan harga Foreigner, tamu yang memilih harga Domestik wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi. Jika tidak menunjukkan KTP atau KITAS, maka berlaku harga publish Foreigner.",
    "cancel.note": "<strong>Kebijakan Pembatalan:</strong> Pembatalan di hari yang sama (on the day) untuk booking Village Cycling atau Village Trekking dikenakan biaya pembatalan.",
    "why.t": "Kenapa harga online dikunci?",
    "why.d": "Harga diskon spesial ini khusus untuk tamu yang melakukan booking online lebih dulu lewat website atau WhatsApp — dibanding membayar harga publish di tempat.",

    "act.eyebrow": "Petualangan Lain di Tegallalang",
    "act.title": "Swing, Bersepeda & <span>Trekking</span> di Tegallalang",
    "act.sub": "Lengkapi harimu — gabungkan cave tubing dengan pengalaman lain di lembah hijau yang sama.",
    "act.tubing": "Cave Tubing (15 Goa)",
    "act.swing": "Jungle View Swing",
    "act.swingD": "Uji adrenalinmu di ayunan tinggi yang menghadap lembah hutan.",
    "act.cycling": "Village Cycling",
    "act.cyclingD": "Bersepeda bersama rombongan dan pemandu kami menikmati keindahan Desa Tegallalang.",
    "act.trekking": "Village Trekking",
    "act.trekkingD": "Jalan kaki menyusuri pematang sawah sambil menikmati udara & air desa yang segar.",
    "act.more": "Lihat Swing →",
    "act.more2": "Lihat Cycling →",
    "act.more3": "Lihat Trekking →",
    "act.tubingD": "Mengapung melewati 15 goa bersejarah era Jepang, termasuk makan siang.",
    "act.moreT": "Lihat Cave Tubing →",

    "gal.eyebrow": "Galeri",
    "gal.title": "Momen asli di <span>Cave Tubing Ubud Bali</span>",
    "gal.sub": "Foto asli dari sungai cave tubing kami di Tegallalang, Ubud. Klik foto untuk memperbesar.",
    "gal.ig": "Booking Petualangan Cave Tubing",

    "gd.eyebrow": "Panduan Cave Tubing Ubud",
    "gd.title": "Kenapa <span>Cave Tubing Bali</span> jadi wisata Ubud paling tren",
    "gd.sub": "Semua yang perlu kamu tahu tentang Lazy Cave River Tubing di Sapat, Tegallalang sebelum berangkat.",
    "gd.h1": "Menyusuri 15 Goa Bersejarah Era Kolonial Jepang",
    "gd.p1": "Berbeda dari arung jeram biasa, Cave Tubing Ubud Bali di Sapat, Tegallalang membawamu menyusuri saluran sungai yang dipahat pada masa kolonial Jepang. Selama 35 menit di atas air (usia 3 tahun ke atas sudah bisa main sendiri dengan single tube), banmu akan meluncur melewati 15 terowongan — bergantian antara ngarai hutan penuh sulur hijau dan goa gelap yang memacu adrenalin.",
    "gd.h2": "Waktu Terbaik & Lokasi Strategis Dekat Ubud",
    "gd.p2": "Berjarak hanya 25 menit ke utara dari pusat Ubud dan dekat Terasering Sawah Tegallalang, air sungai tetap sejuk sepanjang tahun. Trip pagi (10.00–11.00) menghadirkan cahaya matahari menembus kanopi hutan yang estetik, sementara trip siang (13.00–16.00) pas setelah jalan-jalan di sekitar Ubud.",
    "gd.h3": "Debit Air Selalu Stabil Selutut & Aturan Usia",
    "gd.p3": "Khawatir hujan di Bali? Debit air sungai kami selalu stabil setinggi selutut orang dewasa, walaupun hujan sangat deras — karena ada penjaga khusus yang mengatur debit air dengan membuka dan menutup dam air jika volume air berlebih. Untuk keluarga, anak di bawah 3 tahun memakai ban tandem bersama orang tuanya, sedangkan usia 3 tahun ke atas memakai single tube sendiri.",
    "cmp.title": "Cave Tubing vs. Rafting di Bali",
    "cmp.sub": "Bingung pilih wisata sungai di Ubud? Ini perbandingannya:",
    "cmp.col1": "Aspek",
    "cmp.col2": "Cave Tubing",
    "cmp.col3": "Rafting",
    "cmp.r1": "Sensasi",
    "cmp.r1a": "Goa + Arus Santai",
    "cmp.r1b": "Dayung Intens",
    "cmp.r2": "Tangga / Tenaga",
    "cmp.r2a": "Ringan (Shuttle)",
    "cmp.r2b": "300–500 Anak Tangga",
    "cmp.r3": "Usia & Ban",
    "cmp.r3a": "<3 thn: Tandem · 3+ thn: Single",
    "cmp.r3b": "Umumnya 7+ (Perahu Bersama)",
    "cmp.r4": "Durasi & Air",
    "cmp.r4a": "35 menit di air · Selutut",
    "cmp.r4b": "±2 jam · Arus dalam",
    "cmp.r5": "Harga Online",
    "cmp.r5a": "🔒 Harga Spesial Online",
    "cmp.r5b": "IDR 400K–700K+",

    "wu.eyebrow": "Kenapa Memilih Kami",
    "wu.title": "Favorit para <span>petualang Bali</span>",
    "wu.sub": "Semua yang kamu butuhkan untuk hari cave tubing yang seru, aman, dan nyaman di Ubud.",
    "wu.1": "Rute goa yang unik — mengapung melewati 15 terowongan kolonial Jepang di tebing, pengalaman langka yang tak ada di tempat lain di Bali.",
    "wu.1t": "15 Goa Bersejarah",
    "wu.2": "Debit air selalu stabil selutut orang dewasa meski hujan deras karena diatur penjaga dam air. Usia <3 thn tandem dengan orang tua, 3+ thn single tube — lengkap dengan perlengkapan keselamatan, pemandu profesional & asuransi.",
    "wu.2t": "Aman & Air Stabil",
    "wu.2s": "Dam diatur penjaga · Asuransi",
    "wu.3": "Loker, ruang ganti, shower, shampo, sabun, dan makan siang di akhir trip (Nasi Goreng atau Mie Goreng) sudah termasuk — cukup bawa baju renang, handuk mandi sendiri, dan senyuman.",
    "wu.3t": "Fasilitas Lengkap",
    "wu.3s": "Makan siang Nasi / Mie Goreng",

    "bk.eyebrow": "Pesan Sekarang",
    "bk.title": "Siap coba <span>Cave Tubing Bali?</span>",
    "bk.sub": "Isi formulir dan kirim langsung ke tim kami via WhatsApp atau Email. Kami akan konfirmasi jadwal dan menjawab pertanyaanmu dengan cepat.",
    "bk.call": "Telepon kami",
    "bk.emailWhyTitle": "Mengapa Kami Menggunakan gatotmananta@gmail.com",
    "bk.emailWhyText": "Kami sengaja menggunakan alamat Gmail pribadi (gatotmananta@gmail.com) daripada email bisnis khusus karena kami berlangganan Google AI Pro—yang memerlukan akun Google pribadi dan bukan akun bisnis—serta karena kami mengelola beberapa situs wisata Bali. Menggunakan satu kotak masuk terpusat membantu kami mengelola dan membalas semua email tamu yang masuk jauh lebih cepat dan andal.",
    "form.title": "Formulir Booking",
    "form.sub": "Pilih kategori tamu, paket, dan metode booking — booking online untuk membuka harga spesial eksklusif, atau bayar harga publish di lokasi.",
    "form.guestFor": "Foreigner / Mancanegara",
    "form.guestForD": "Harga publish mancanegara",
    "form.guestDom": "Domestik / Lokal",
    "form.guestDomD": "Wajib tunjukkan KTP atau KITAS",
    "form.ktpWarn": "⚠️ Khusus harga Domestik / Lokal, wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi.",
    "form.package": "Aktivitas / Paket",
    "form.payOnline": "Booking Online",
    "form.best": "Harga Spesial",
    "form.payOnlineD": "🔒 Terkunci — Harga Spesial Online",
    "form.payLoc": "Bayar di Tempat",
    "form.payLocD": "Harga publish di lokasi",
    "form.name": "Nama lengkap",
    "form.date": "Tanggal",
    "form.country": "Negara / Kota",
    "form.optional": "(opsional)",
    "form.time": "Jam mulai (WITA)",
    "form.pax": "Jumlah orang",
    "form.msg": "Pesan",
    "form.n1": "Mohon datang minimal 15 menit sebelum jam mulai yang dipilih.",
    "form.n2": "Harga Domestik / Lokal wajib menunjukkan KTP atau KITAS asli saat check-in.",
    "form.n3": "Pembatalan di hari yang sama (on the day) untuk Village Cycling atau Village Trekking dikenakan biaya pembatalan.",
    "form.submit": "Kirim Booking via WhatsApp",
    "form.submitEmail": "Kirim Booking via Email",
    "form.redirect": "Pilih WhatsApp atau Email — detail booking kamu akan terisi otomatis.",
    "form.prefTime": "Waktu yang diinginkan",
    "time.morning": "Pagi",
    "time.midday": "Siang",
    "time.afternoon": "Sore",
    "pkg.adult": "Dewasa",
    "pkg.kid": "Anak",

    "loc.eyebrow": "Temukan Kami",
    "loc.title": "Cave Tubing di <span>Tegallalang, Ubud</span>",
    "loc.sub": "Di lembah hijau Sapat, Gianyar — hanya 25 menit perjalanan dari pusat Ubud.",
    "loc.addr": "Alamat",
    "loc.hours": "Jam operasional",
    "loc.hoursD": "Setiap hari · trip dimulai pukul 10.00 – 17.00 WITA (mohon datang 15 menit lebih awal)",
    "loc.dist": "Dari Ubud",
    "loc.distD": "± 25 menit berkendara ke utara dari pusat Ubud, dekat Terasering Tegallalang. Antar-jemput hotel tersedia sesuai permintaan.",
    "loc.dir": "Petunjuk Arah di Google Maps",

    "faq.title": "Cave Tubing Bali — <span>Perlu diketahui</span>",
    q0: "Apa itu Cave Tubing Bali dan kenapa lagi viral?",
    a0: "Cave Tubing Bali adalah petualangan sungai di mana kamu mengapung di atas ban (1 ban untuk 1 orang) melewati air jernih dan 15 goa peninggalan kolonial Jepang di Sapat, Tegallalang dekat Ubud. Berbeda dari rafting yang ekstrem, lazy cave tubing memadukan goa tersembunyi, hutan hijau, dan arus santai sehingga seru dan fotogenik untuk semua.",
    q1: "Berapa lama durasi cave tubing di Ubud?",
    a1: "Durasi tubing di air adalah 35 menit melewati 15 goa dan aliran hutan yang tenang. Siapkan total sekitar 2 jam termasuk briefing keselamatan, bilas, ruang ganti, dan makan siang (Nasi Goreng atau Mie Goreng).",
    q2: "Apa yang perlu saya bawa?",
    a2: "Pakai baju renang atau pakaian cepat kering dan alas kaki yang aman. Untuk handuk mandi (bath towel) tamu membawa sendiri, beserta baju ganti dan sunscreen. Loker, ruang ganti, shower, shampo, dan sabun sudah termasuk di lokasi. Khusus harga Domestik / Lokal, wajib membawa KTP atau KITAS asli.",
    q3: "Apakah Cave Tubing Bali aman untuk anak dan yang tidak bisa berenang?",
    a3: "Ya! Anak usia 3 tahun ke atas sudah bisa main sendiri menggunakan single tube (1 ban untuk 1 orang), sedangkan di bawah 3 tahun memakai ban tandem bersama orang tuanya. Ketinggian air selalu stabil selutut orang dewasa, serta dilengkapi perlengkapan keselamatan (helm & pelampung), briefing, pemandu profesional, dan sudah cover asuransi. Tidak perlu bisa berenang.",
    q8: "Apakah Cave Tubing aman saat hujan sangat deras?",
    a8: "Ya, aman! Debit air selalu stabil setinggi selutut orang dewasa, walaupun hujan sangat deras. Kami memiliki penjaga khusus yang aktif mengatur debit air dengan membuka dan menutup dam air jika debit air berlebih.",
    q4: "Berapa harga Cave Tubing Bali?",
    a4: "Harga publish resmi adalah IDR 600.000 / orang untuk tamu Foreigner dan IDR 300.000 / orang untuk tamu Domestik / Lokal (wajib menunjukkan KTP atau KITAS saat check-in). Kami juga menyediakan harga spesial terkunci khusus untuk booking online lewat website atau WhatsApp. Sudah termasuk durasi tubing di air 35 menit, perlengkapan keselamatan, loker, ruang ganti, shower, shampo, sabun, pemandu profesional, makan siang (Nasi Goreng atau Mie Goreng), dan cover asuransi. Untuk handuk mandi (bath towel), tamu membawa sendiri.",
    q5: "Apa syarat untuk mendapatkan harga Domestik / Lokal?",
    a5: "Karena harga publish Domestik / Lokal berbeda dengan harga Foreigner, tamu yang memilih tarif Domestik wajib menunjukkan KTP atau KITAS asli yang masih berlaku saat registrasi di lokasi. Jika tidak membawa KTP atau KITAS, maka berlaku harga publish Foreigner.",
    q6: "Jam berapa cave tubing beroperasi?",
    a6: "Trip dimulai setiap hari pukul 10.00 – 17.00 WITA. Mohon datang minimal 15 menit sebelum jam yang dipilih.",
    q7: "Aktivitas lain dan paket combo apa yang tersedia?",
    a7: "Selain Cave Tubing, tersedia <a href=\"swing/\">Jungle View Swing</a> (IDR 290K Foreigner / IDR 300K Domestik), <a href=\"cycling/\">Village Cycling</a> (IDR 650K Foreigner / IDR 500K Domestik), <a href=\"trekking/\">Village Trekking</a> (IDR 400K Foreigner / IDR 300K Domestik), serta paket combo dengan Cave Tubing. Pembatalan di hari yang sama untuk Cycling atau Trekking dikenakan biaya pembatalan.",

    "cta.title": "Goa tersembunyi sudah memanggil. <span>Kamu ikut?</span>",
    "cta.sub": "Bergabunglah dengan ratusan tamu yang bahagia dan rasakan wisata Cave Tubing Bali yang paling tren di Tegallalang, Ubud.",
    "cta.wa": "Chat via WhatsApp",
    "ft.about": "Wisata cave tubing di Sapat, Tegallalang — 15 goa kolonial Jepang, jungle swing, village cycling & trekking, serta Pandawa Ubud Cafe dekat Ubud.",
    "ft.partner": "Layanan booking online & partner wisata independen untuk aktivitas Cave Tubing dan petualangan di Sapat, Tegallalang, Ubud, Bali.",
    "ft.explore": "Aktivitas",
    "ft.info": "Info",
    "ft.contact": "Kontak",
  };

  // Page-specific dictionaries (Swing / Cycling / Trekking pages)
  if (window.PAGE_ID) Object.assign(ID, window.PAGE_ID);

  /* ---------- i18n (supports ?lang=id|en for hreflang) ---------- */
  const EN = {};
  $$("[data-i18n]").forEach((el) => { EN[el.dataset.i18n] = el.textContent; });
  $$("[data-i18n-html]").forEach((el) => { EN[el.dataset.i18nHtml] = el.innerHTML; });
  const EN_TITLE = document.title;

  const urlLang = new URLSearchParams(window.location.search).get("lang");
  let lang =
    urlLang === "id" || urlLang === "en"
      ? urlLang
      : getStore("lang") || ((navigator.language || "").toLowerCase().startsWith("id") ? "id" : "en");

  const S = {
    en: {
      summaryAdult: "Adult", summaryKid: "Kid", pax: "Person",
      lockedRate: "🔒 Special Online Rate", lockedHint: "Unlocked & confirmed via WhatsApp / Email",
      save: "Exclusive discount for online booking", total: "Estimated total", best: "ONLINE ONLY",
      errName: "Please enter your name.", errDate: "Please choose a date.", errPax: "Please add at least 1 guest.",
      waIntro: "Hello Cave Tubing Ubud Bali! I'd like to make a booking.",
      waIntroAct: "Hello Cave Tubing Ubud Bali! I'd like to book",
      waName: "Name", waDate: "Date", waTime: "Time", waCountry: "Country",
      waGuest: "Guest Category", waGuestFor: "Foreigner / International", waGuestDom: "Domestic / Local (will show KTP / KITAS)",
      waPkg: "Package", waPay: "Booking Option",
      waPayOnline: "Book Online (Special Online Rate)", waPayLoc: "Pay at Venue (Publish Rate)",
      waMsg: "Message", waTotal: "Estimated total",
      perPersonPub: "/ person (publish rate)", ktpShort: "KTP / KITAS required",
    },
    id: {
      summaryAdult: "Dewasa", summaryKid: "Anak", pax: "Orang",
      lockedRate: "🔒 Harga Spesial Online", lockedHint: "Dibuka & dikonfirmasi via WhatsApp / Email",
      save: "Diskon eksklusif khusus booking online", total: "Estimasi total", best: "KHUSUS ONLINE",
      errName: "Mohon isi nama Anda.", errDate: "Mohon pilih tanggal.", errPax: "Minimal 1 peserta.",
      waIntro: "Halo Cave Tubing Ubud Bali! Saya ingin melakukan booking.",
      waIntroAct: "Halo Cave Tubing Ubud Bali! Saya ingin booking",
      waName: "Nama", waDate: "Tanggal", waTime: "Waktu", waCountry: "Negara/Kota",
      waGuest: "Kategori Tamu", waGuestFor: "Foreigner / Mancanegara", waGuestDom: "Domestik / Lokal (menunjukkan KTP / KITAS)",
      waPkg: "Paket", waPay: "Pilihan Booking",
      waPayOnline: "Booking Online (Harga Spesial Online)", waPayLoc: "Bayar di Tempat (Publish Rate)",
      waMsg: "Pesan", waTotal: "Estimasi total",
      perPersonPub: "/ orang (publish rate)", ktpShort: "Wajib KTP / KITAS",
    },
  };

  const updaters = [];

  function applyLang(l) {
    lang = l;
    document.documentElement.lang = l;
    if (l === "id" && window.PAGE_TITLE_ID) document.title = window.PAGE_TITLE_ID;
    else document.title = EN_TITLE;
    const dict = l === "id" ? ID : EN;
    $$("[data-i18n]").forEach((el) => {
      const v = dict[el.dataset.i18n] ?? EN[el.dataset.i18n];
      if (v != null) el.textContent = v;
    });
    $$("[data-i18n-html]").forEach((el) => {
      const v = dict[el.dataset.i18nHtml] ?? EN[el.dataset.i18nHtml];
      if (v != null) el.innerHTML = v;
    });
    $$(".p-opt.best").forEach((el) => (el.dataset.label = S[l].best));
    $$(".lang-switch button").forEach((b) => {
      const active = b.dataset.lang === l;
      b.classList.toggle("active", active);
      b.setAttribute("aria-pressed", String(active));
    });
    setStore("lang", l);
    fixAllLocalLinks();
    updaters.forEach((fn) => fn());
  }

  $$(".lang-switch button").forEach((b) => b.addEventListener("click", () => applyLang(b.dataset.lang)));

  /* ---------- Header / nav ---------- */
  const header = $("#header");
  if (header) {
    const onScroll = () => header.classList.toggle("scrolled", window.scrollY > 40);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
  const navLinks = $("#navLinks");
  const menuToggle = $("#menuToggle");
  if (navLinks && menuToggle) {
    const backdrop = document.createElement("div");
    backdrop.className = "nav-backdrop";
    document.body.appendChild(backdrop);

    const setMenu = (open) => {
      navLinks.classList.toggle("open", open);
      backdrop.classList.toggle("open", open);
      menuToggle.setAttribute("aria-expanded", String(open));
      menuToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      document.body.style.overflow = open ? "hidden" : "";
    };
    menuToggle.addEventListener("click", () => setMenu(!navLinks.classList.contains("open")));
    backdrop.addEventListener("click", () => setMenu(false));
    $$("a", navLinks).forEach((a) => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && navLinks.classList.contains("open")) setMenu(false);
    });
    window.addEventListener("resize", () => {
      if (window.innerWidth > 980 && navLinks.classList.contains("open")) setMenu(false);
    });
  }

  /* ---------- WhatsApp links ---------- */
  $$(".js-wa").forEach((a) => (a.href = "https://wa.me/" + CONFIG.whatsapp));

  /* ---------- Reveal on scroll ---------- */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    $$(".reveal").forEach((el) => io.observe(el));
  } else {
    $$(".reveal").forEach((el) => el.classList.add("visible"));
  }

  /* ---------- Gallery lightbox ---------- */
  const lb = $("#lightbox");
  const items = $$("#galleryGrid .g-item");
  if (lb && items.length) {
    const lbImg = $("#lbImg"), lbCap = $("#lbCap");
    let idx = 0;
    const show = (i) => {
      idx = (i + items.length) % items.length;
      const img = $("img", items[idx]);
      lbImg.src = img.src; lbImg.alt = img.alt; lbCap.textContent = img.alt;
    };
    items.forEach((it, i) => it.addEventListener("click", () => { show(i); lb.classList.add("open"); document.body.style.overflow = "hidden"; }));
    const closeLb = () => { lb.classList.remove("open"); document.body.style.overflow = ""; };
    $(".lb-close", lb).addEventListener("click", closeLb);
    $(".lb-prev", lb).addEventListener("click", () => show(idx - 1));
    $(".lb-next", lb).addEventListener("click", () => show(idx + 1));
    lb.addEventListener("click", (e) => { if (e.target === lb) closeLb(); });
    document.addEventListener("keydown", (e) => {
      if (!lb.classList.contains("open")) return;
      if (e.key === "Escape") closeLb();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
  }

  const todayISO = () => {
    const t = new Date(); t.setMinutes(t.getMinutes() - t.getTimezoneOffset());
    return t.toISOString().slice(0, 10);
  };
  const openWA = (msg) => window.open(`https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(msg)}`, "_blank", "noopener");
  const openEmail = (subject, body) => {
    window.location.href = `mailto:${CONFIG.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  };

  /* ---------- Cave tubing booking form (home) ---------- */
  const form = $("#bookingForm");
  if (form) {
    const qty = { adult: 2, kid: 0 };
    const summary = $("#summary");
    const ktpInline = $("#ktpInline");
    const pkgSel = $("#fPkg");
    const locRateLbl = $(".js-loc-rate-label", form);
    form.date.min = todayISO();

    const payment = () => (form.payment.value === "location" ? "location" : "online");
    const guestType = () => (form.guestType && form.guestType.value === "domestic" ? "domestic" : "foreigner");
    const pkgKey = () => (pkgSel ? pkgSel.value : "tubing");
    const pkgLabel = () => (pkgSel && pkgSel.selectedOptions[0] ? pkgSel.selectedOptions[0].textContent : "Cave Tubing (15 Caves)");
    const publishPrice = () => CONFIG.publishRates[guestType()][pkgKey()] || CONFIG.publishRates.foreigner.tubing;

    const calc = () => {
      const isOnline = payment() === "online";
      const unitPub = publishPrice();
      const lines = [
        { key: "summaryAdult", n: qty.adult, sub: isOnline ? null : qty.adult * unitPub, locked: isOnline },
        { key: "summaryKid", n: qty.kid, sub: isOnline ? null : qty.kid * unitPub, locked: isOnline },
      ];
      const total = isOnline ? null : lines.reduce((sum, l) => sum + (l.sub || 0), 0);
      return { lines, total, isOnline, unitPub };
    };

    const update = () => {
      const s = S[lang];
      const { lines, total, isOnline, unitPub } = calc();
      const isDom = guestType() === "domestic";
      if (ktpInline) ktpInline.hidden = !isDom;
      if (locRateLbl) {
        locRateLbl.textContent = `${fmt(unitPub)} ${s.perPersonPub}`;
      }
      $$(".qty", form).forEach((row) => {
        const item = row.dataset.item;
        $("output", row).textContent = qty[item];
        const unit = $(".js-unit-price", row);
        if (unit) {
          unit.textContent = isOnline ? `· ${s.lockedRate}` : `· ${fmt(unitPub)}`;
        }
      });
      const rowVal = (l) => (l.locked ? (l.n > 0 ? s.lockedRate : "—") : fmt(l.sub));
      const totalDisplay = isOnline ? s.lockedRate : fmt(total);
      summary.innerHTML =
        `<div class="row"><span>${s.waPkg}</span><span><strong>${pkgLabel()}</strong></span></div>` +
        `<div class="row"><span>${s.waGuest}</span><span>${isDom ? s.waGuestDom : s.waGuestFor}</span></div>` +
        lines.map((l) => `<div class="row"><span>${s[l.key]} × ${l.n}</span><span>${rowVal(l)}</span></div>`).join("") +
        (isOnline ? `<div class="row save-row"><span>${s.save}</span><span>${s.lockedHint}</span></div>` : "") +
        `<div class="row total"><span>${s.total}</span><span>${totalDisplay}</span></div>`;
    };
    updaters.push(update);

    $$(".qty", form).forEach((row) => {
      $$("button", row).forEach((btn) => btn.addEventListener("click", () => {
        const item = row.dataset.item;
        qty[item] = Math.max(0, Math.min(50, qty[item] + Number(btn.dataset.step)));
        update();
      }));
    });
    $$('input[name="payment"], input[name="guestType"]', form).forEach((r) => r.addEventListener("change", update));
    if (pkgSel) pkgSel.addEventListener("change", update);

    $$(".time-chip").forEach((c) => c.addEventListener("click", () => {
      $("#fTime").value = c.dataset.time;
      $("#booking").scrollIntoView({ behavior: "smooth" });
    }));
    $$("[data-preset]").forEach((b) => b.addEventListener("click", () => {
      if (b.dataset.preset === "adult" && qty.adult === 0) qty.adult = 1;
      $("#payOnline").checked = true;
      update();
    }));

    const buildCaveBooking = (forEmail) => {
      const s = S[lang];
      const name = form.name.value.trim();
      if (!name) { alert(s.errName); form.name.focus(); return null; }
      if (!form.date.value) { alert(s.errDate); form.date.focus(); return null; }
      if (qty.adult + qty.kid < 1) { alert(s.errPax); return null; }
      const { lines, total, isOnline, unitPub } = calc();
      const isDom = guestType() === "domestic";
      const totalStr = isOnline ? s.lockedRate : fmt(total);
      const totalLine = forEmail ? `${s.waTotal}: ${totalStr}` : `*${s.waTotal}: ${totalStr}*`;
      const fmtLine = (l) => (l.locked ? `- ${s[l.key]} × ${l.n} (${s.lockedRate})` : `- ${s[l.key]} × ${l.n} = ${fmt(l.sub)}`);
      const msg = [
        s.waIntro, "",
        `• ${s.waPkg}: ${pkgLabel()}`,
        `• ${s.waGuest}: ${isDom ? s.waGuestDom : s.waGuestFor}`,
        `• ${s.waName}: ${name}`,
        `• ${s.waDate}: ${form.date.value}`,
        `• ${s.waTime}: ${$("#fTime").value} WITA`,
        form.country.value.trim() ? `• ${s.waCountry}: ${form.country.value.trim()}` : null,
        `• ${s.waPay}: ${isOnline ? s.waPayOnline : `${s.waPayLoc} (${fmt(unitPub)} / pax)`}`,
        "",
        ...lines.filter((l) => l.n > 0).map(fmtLine),
        "",
        totalLine,
        form.message.value.trim() ? `\n${s.waMsg}: ${form.message.value.trim()}` : null,
      ].filter((x) => x !== null).join("\n");
      const subject = lang === "id"
        ? `Booking ${pkgLabel()} — Cave Tubing Ubud Bali — ${name} (${form.date.value})`
        : `${pkgLabel()} Booking — Cave Tubing Ubud Bali — ${name} (${form.date.value})`;
      return { subject, msg };
    };

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const res = buildCaveBooking(false);
      if (res) openWA(res.msg);
    });

    const emailBtn = $("[data-send-email]", form);
    if (emailBtn) {
      emailBtn.addEventListener("click", () => {
        const res = buildCaveBooking(true);
        if (res) openEmail(res.subject, res.msg);
      });
    }
  }

  /* ---------- Activity booking form (Swing / Cycling / Trekking) ---------- */
  const aForm = $("#activityForm");
  if (aForm) {
    let pax = 2;
    const out = $(".js-pax", aForm);
    const summary = $(".summary", aForm);
    const rateEl = $(".js-act-rate", aForm);
    const ktpInline = $(".js-ktp-inline", aForm);
    const pkgSel = $('select[name="pkg"]', aForm);
    aForm.date.min = todayISO();

    const guestType = () => (aForm.guestType && aForm.guestType.value === "domestic" ? "domestic" : "foreigner");
    const isCombo = () => (pkgSel ? pkgSel.value === "combo" : false);
    const currentPrice = () => {
      const dom = guestType() === "domestic";
      if (isCombo()) return Number(dom ? aForm.dataset.comboDomestic : aForm.dataset.comboForeigner);
      return Number(dom ? aForm.dataset.priceDomestic : aForm.dataset.priceForeigner);
    };
    const actName = () => {
      if (pkgSel && pkgSel.selectedOptions[0]) return pkgSel.selectedOptions[0].textContent;
      return (lang === "id" && aForm.dataset.activityId) || aForm.dataset.activity;
    };

    const update = () => {
      const s = S[lang];
      const price = currentPrice();
      const isDom = guestType() === "domestic";
      out.textContent = pax;
      if (rateEl) rateEl.textContent = fmt(price);
      if (ktpInline) ktpInline.hidden = !isDom;
      summary.innerHTML =
        `<div class="row"><span>${s.waGuest}</span><span>${isDom ? s.waGuestDom : s.waGuestFor}</span></div>` +
        `<div class="row"><span>${actName()} × ${pax}</span><span>${fmt(pax * price)}</span></div>` +
        `<div class="row total"><span>${s.total}</span><span>${fmt(pax * price)}</span></div>`;
    };
    updaters.push(update);

    $$("[data-step]", aForm).forEach((btn) => btn.addEventListener("click", () => {
      pax = Math.max(1, Math.min(50, pax + Number(btn.dataset.step)));
      update();
    }));
    $$('input[name="guestType"]', aForm).forEach((r) => r.addEventListener("change", update));
    if (pkgSel) pkgSel.addEventListener("change", update);

    const buildActivityBooking = (forEmail) => {
      const s = S[lang];
      const name = aForm.name.value.trim();
      if (!name) { alert(s.errName); aForm.name.focus(); return null; }
      if (!aForm.date.value) { alert(s.errDate); aForm.date.focus(); return null; }
      const price = currentPrice();
      const isDom = guestType() === "domestic";
      const timeSel = aForm.time;
      const totalLine = forEmail ? `${s.waTotal}: ${fmt(pax * price)}` : `*${s.waTotal}: ${fmt(pax * price)}*`;
      const msg = [
        `${s.waIntroAct} ${actName()}.`, "",
        `• ${s.waGuest}: ${isDom ? s.waGuestDom : s.waGuestFor}`,
        `• ${s.waName}: ${name}`,
        `• ${s.waDate}: ${aForm.date.value}`,
        `• ${s.waTime}: ${timeSel.selectedOptions[0].textContent}`,
        aForm.country.value.trim() ? `• ${s.waCountry}: ${aForm.country.value.trim()}` : null,
        `- ${actName()} × ${pax} = ${fmt(pax * price)}`,
        "",
        totalLine,
        aForm.message.value.trim() ? `\n${s.waMsg}: ${aForm.message.value.trim()}` : null,
      ].filter((x) => x !== null).join("\n");
      const subject = lang === "id"
        ? `Booking ${actName()} — Cave Tubing Ubud Bali — ${name} (${aForm.date.value})`
        : `${actName()} Booking — Cave Tubing Ubud Bali — ${name} (${aForm.date.value})`;
      return { subject, msg };
    };

    aForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const res = buildActivityBooking(false);
      if (res) openWA(res.msg);
    });

    const aEmailBtn = $("[data-send-email]", aForm);
    if (aEmailBtn) {
      aEmailBtn.addEventListener("click", () => {
        const res = buildActivityBooking(true);
        if (res) openEmail(res.subject, res.msg);
      });
    }
  }

  /* ---------- Misc ---------- */
  const yearEl = $("#year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();
  applyLang(lang);
})();
