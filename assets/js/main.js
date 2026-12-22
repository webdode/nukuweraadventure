/* ==========================================================
   Nukuwera Cave Tubing Bali — main script
   ========================================================== */
(function () {
  "use strict";

  /* ---------- CONFIG (edit here) ---------- */
  const CONFIG = {
    whatsapp: "6281804455858", // nomor WhatsApp resmi dari Linktree @nukuweradventure
    prices: {
      online: { adult: 250000, kid: 250000 },   // Bayar online
      location: { adult: 350000, kid: 350000 }, // Booking online, bayar di lokasi
      walkin: { adult: 675000, kid: 525000 },   // Datang langsung tanpa booking
      photoSingle: 150000,
      photoTandem: 250000,
    },
  };

  const fmt = (n) => "IDR " + n.toLocaleString("id-ID");
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  /* ---------- Indonesian translations (SEO-tuned for Cave Tubing Bali) ---------- */
  const ID = {
    skip: "Langsung ke konten",
    "nav.experience": "Pengalaman",
    "nav.packages": "Paket",
    "nav.photo": "Foto & Video",
    "nav.gallery": "Galeri",
    "nav.guide": "Panduan Goa",
    "nav.location": "Lokasi",
    "nav.book": "Pesan Sekarang",
    "hero.badge": "Wisata Cave Tubing Viral di Ubud · Tegallalang Bali",
    "hero.h1": "<em>Cave Tubing Bali</em> — Nukuwera Ubud",
    "hero.tagline": "Petualangan Tubing Menyusuri Goa Bersejarah Era Kolonial Jepang",
    "hero.lead": "Mengapung melewati 15 goa tersembunyi, ngarai hutan tropis, dan sungai jernih di Sapat, Tegallalang — hanya 25 menit dari Ubud. Wisata cave tubing paling tren di Bali untuk teman, pasangan, dan keluarga.",
    "hero.cta1": "Booking Cave Tubing",
    "hero.cta2": "Lihat Harga",
    "hero.price": "🔥 Harga Spesial Online: IDR 250K / orang (Termasuk Makan Siang)",
    "stat.caves": "Goa bersejarah",
    "stat.duration": "Susur sungai goa",
    "stat.sessions": "Sesi per hari",
    "stat.price": "Online / orang",
    "exp.tag": "Ubud · Bali",
    "exp.eyebrow": "Pengalaman Viral",
    "exp.title": "Rasakan serunya <span>Cave Tubing Ubud</span> yang lagi tren di Bali",
    "exp.p1": "Naik ke ban oranye Nukuwera dan biarkan arus sungai alami membawamu melewati 15 goa bersejarah peninggalan kolonial Jepang yang terpahat di tebing Sapat, Tegallalang.",
    "exp.p2": "Memadukan percikan arus ringan, terowongan bawah tanah yang eksotis, dan pemandangan hutan tropis alami, Lazy Cave River Tubing Ubud jadi aktivitas wajib di Bali — didampingi pemandu lokal berpengalaman sepanjang perjalanan.",
    "f1.t": "15 Goa Bersejarah",
    "f1.d": "Melewati terowongan tebing gelap & terang yang eksotis.",
    "f2.t": "Sungai Mata Air Jernih",
    "f2.d": "Air alami yang sejuk dan segar di Tegallalang.",
    "f3.t": "Hutan Tropis Alami",
    "f3.d": "Tebing berlumut, sulur hijau, dan lembah dekat Ubud.",
    "f4.t": "Aman untuk Semua Usia",
    "f4.d": "Dipandu penuh, aman untuk anak, keluarga & yang tak bisa berenang.",
    "exp.cta": "Amankan Tempatmu",
    "how.eyebrow": "Cara Kerja",
    "how.title": "Petualangan Cave Tubing, <span>langkah demi langkah</span>",
    "how.sub": "Mudah, aman, dan terorganisir — cukup bawa semangat petualanganmu.",
    "s1.t": "Pesan & Datang",
    "s1.d": "Reservasi via WhatsApp, lalu check-in di base Nukuwera di Sapat, Tegallalang (25 menit dari Ubud).",
    "s2.t": "Perlengkapan & Shuttle",
    "s2.d": "Pakai helm & pelampung, dengarkan briefing keselamatan, lalu naik shuttle menuju titik start sungai.",
    "s3.t": "Susuri 15 Goa",
    "s3.d": "Mengapung melewati goa bersejarah, ngarai hutan, dan arus tenang didampingi pemandu profesional.",
    "s4.t": "Makan Siang di Pandawa Cafe",
    "s4.d": "Bilas badan, nikmati makan siang dengan pemandangan lembah, dan bawa pulang foto aksimu.",
    "sch.title": "Jadwal Mulai Harian",
    "sch.sub": "Pilih sesi favoritmu — klik jam untuk memesan.",
    "sch.n1": "Mohon datang minimal <strong>15 menit sebelum</strong> jam mulai untuk registrasi dan briefing keselamatan.",
    "sch.n2": "Jika kamu <strong>booking online</strong>, pastikan <strong>pembayaran sudah selesai sebelum tiba</strong> di lokasi.",
    "pkg.eyebrow": "Paket & Harga",
    "pkg.title": "Harga simpel, <span>cave tubing</span> tak terlupakan",
    "pkg.sub": "Hemat besar dengan bayar online — harga flat IDR 250.000 / orang untuk dewasa dan anak. Harga reguler berlaku jika bayar langsung di lokasi.",
    "pkg.saveA": "Hemat hingga 63% online",
    "pkg.saveK": "Hemat hingga 52% online",
    "pkg.adult": "Dewasa",
    "pkg.kid": "Anak",
    "opt.online": "Bayar Online Sekarang",
    "opt.onlineD": "Amankan slot & hemat 63%",
    "opt.onlineDK": "Amankan slot & hemat 52%",
    "opt.arrive": "Booking Online, Bayar di Lokasi",
    "opt.arriveD": "Pesan sekarang, bayar di tempat",
    "opt.walk": "Harga Walk-in (Tanpa Booking)",
    "opt.walkD": "Harga standar di lokasi",
    "pkg.adultD": "Petualangan cave river tubing Ubud lengkap untuk dewasa.",
    "pkg.kidD": "Harga spesial untuk petualang cilik — aman & seru untuk keluarga.",
    "inc.1": "Rute 15 goa bersejarah & sungai hutan",
    "inc.2": "Pemandu sungai profesional",
    "inc.3": "Helm, pelampung & ban tubing",
    "inc.4": "Briefing keselamatan & shuttle lokal",
    "inc.5": "Termasuk makan siang di Pandawa Ubud Cafe",
    "pkg.transport": "Butuh antar-jemput hotel dari Ubud atau area Bali? Kirim pesan ke kami untuk tarifnya.",
    "pkg.bookA": "Pesan Tiket Dewasa",
    "pkg.bookK": "Pesan Tiket Anak",
    "why.t": "Kenapa bayar online?",
    "why.d": "Dengan pembayaran online, kami sebagai pelaku usaha tidak dikenakan pajak pembayaran — jadi penghematannya kami berikan langsung untukmu dengan harga flat spesial IDR 250.000 / orang (Dewasa & Anak).",
    "doc.eyebrow": "Dokumentasi Foto & Video",
    "doc.title": "Abadikan setiap <span>momen cave tubing</span>",
    "doc.sub": "Bawa pulang foto dan video keren siap unggah dengan layanan dokumentasi profesional kami — tanpa khawatir HP basah di dalam goa.",
    "doc.single": "Paket Single",
    "doc.tandem": "Paket Tandem",
    "doc.perP": "/ orang",
    "doc.per2": "/ 2 orang",
    "doc.i1": "Foto aksi resolusi tinggi",
    "doc.i2": "Momen seru di dalam goa",
    "doc.i3": "Pemandangan ngarai tropis",
    "doc.i4": "File digital langsung kirim",
    "doc.quote": "Jangan biarkan petualanganmu hanya jadi kenangan — bawa pulang foto-foto kerennya!",
    "gal.eyebrow": "Galeri",
    "gal.title": "Momen asli di <span>Nukuwera Cave Tubing</span>",
    "gal.sub": "Foto asli dari @nukuweradventure di Tegallalang, Ubud. Klik foto untuk memperbesar.",
    "gal.ig": "Lihat lebih banyak di Instagram @nukuweradventure",
    "gd.eyebrow": "Panduan Cave Tubing Ubud",
    "gd.title": "Kenapa <span>Cave Tubing Bali</span> jadi wisata Ubud paling tren",
    "gd.sub": "Semua yang perlu kamu tahu tentang Lazy Cave River Tubing di Sapat, Tegallalang sebelum berangkat.",
    "gd.h1": "Menyusuri 15 Goa Bersejarah Era Kolonial Jepang",
    "gd.p1": "Berbeda dari arung jeram biasa, Nukuwera Cave Tubing di Sapat, Tegallalang membawamu menyusuri saluran sungai mata air yang dipahat pada masa kolonial Jepang. Selama sekitar 45 menit di atas air, banmu akan meluncur melewati 15 terowongan — bergantian antara ngarai hutan penuh sulur hijau dan goa gelap yang memacu adrenalin.",
    "gd.h2": "Waktu Terbaik & Lokasi Strategis Dekat Ubud",
    "gd.p2": "Berjarak hanya 25 menit ke utara dari pusat Ubud dan dekat dengan Terasering Sawah Tegallalang, air sungai tetap sejuk sepanjang tahun. Sesi pagi (09:00 & 11:00) menghadirkan cahaya matahari menembus kanopi hutan yang estetik, sementara sesi siang (13:00 & 15:00) pas setelah jalan-jalan di sekitar Ubud.",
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
    "cmp.r3": "Ramah Anak",
    "cmp.r3a": "Usia 3+ (Tandem)",
    "cmp.r3b": "Umumnya 7+",
    "cmp.r4": "Durasi di Air",
    "cmp.r4a": "±45 menit",
    "cmp.r4b": "±2 jam",
    "cmp.r5": "Harga Online",
    "cmp.r5b": "IDR 350K–600K+",
    "cb.1t": "🌊 Cave Tubing",
    "cb.1d": "15 goa bersejarah, sungai hutan & termasuk makan siang.",
    "cb.2t": "🍃 Bali Jungle Swing",
    "cb.2d": "Ayunan di atas lembah hijau Tegallalang di lokasi yang sama.",
    "cb.3t": "🚴 Cycling & Trekking Desa",
    "cb.3d": "Tanya via WhatsApp untuk paket combo bersepeda atau trekking sawah.",
    "cb.4t": "🍽️ Pandawa Ubud Cafe",
    "cb.4d": "Santai menikmati makan siang khas Bali, kopi & view lembah.",
    "wu.eyebrow": "Kenapa Nukuwera",
    "wu.title": "Favorit para <span>petualang Bali</span>",
    "wu.sub": "Semua yang kamu butuhkan untuk hari cave tubing yang seru, aman, dan nyaman di Ubud.",
    "wu.1": "Rute goa yang unik — mengapung melewati 15 terowongan kolonial Jepang di tebing, pengalaman langka yang tak ada di tempat lain di Bali.",
    "wu.1t": "15 Goa Bersejarah",
    "wu.2": "Pemandu lokal berpengalaman, perlengkapan keselamatan lengkap, shuttle lokal, dan briefing jelas sebelum setiap sesi. Aman untuk keluarga dan anak-anak.",
    "wu.2t": "Utamakan Keselamatan",
    "wu.2s": "Perlengkapan & pemandu terlatih",
    "wu.3": "Kamar bilas, ruang ganti, loker, dan makan siang di Pandawa Ubud Cafe dengan pemandangan lembah — cukup bawa baju renang dan senyuman.",
    "wu.3t": "Fasilitas Lengkap",
    "wu.3s": "Termasuk makan siang",
    "bk.eyebrow": "Pesan Sekarang",
    "bk.title": "Siap coba <span>Cave Tubing Bali?</span>",
    "bk.sub": "Isi formulir dan kirim langsung ke tim kami via WhatsApp. Kami akan konfirmasi jadwal dan menjawab pertanyaanmu dengan cepat.",
    "bk.call": "Telepon kami",
    "form.title": "Formulir Booking",
    "form.sub": "Pilih bayar online untuk harga spesial IDR 250K / orang, atau bayar di lokasi.",
    "form.payOnline": "Bayar Online",
    "form.best": "Termurah",
    "form.payOnlineD": "IDR 250K / orang (Dewasa & Anak)",
    "form.payLoc": "Bayar di Lokasi",
    "form.payLocD": "IDR 350K / orang (Dewasa & Anak)",
    "form.name": "Nama lengkap",
    "form.date": "Tanggal tubing",
    "form.country": "Negara / Kota",
    "form.optional": "(opsional)",
    "form.time": "Jam mulai (WITA)",
    "form.photoS": "Foto Single",
    "form.photoT": "Foto Tandem",
    "form.msg": "Pesan",
    "form.n1": "Mohon datang minimal 15 menit sebelum jam mulai yang dipilih.",
    "form.n2": "Untuk booking online, mohon selesaikan pembayaran sebelum tiba di lokasi.",
    "form.submit": "Kirim Booking via WhatsApp",
    "form.redirect": "Kamu akan diarahkan ke WhatsApp dengan detail booking yang sudah terisi.",
    "loc.eyebrow": "Temukan Kami",
    "loc.title": "Cave Tubing di <span>Tegallalang, Ubud</span>",
    "loc.sub": "Di lembah hijau Sapat, Gianyar — hanya 25 menit perjalanan dari pusat Ubud.",
    "loc.addr": "Alamat",
    "loc.hours": "Jam buka & jadwal mulai",
    "loc.hoursD": "Setiap hari · 08:00 – 17:00 WITA. Jadwal mulai: 09:00 · 11:00 · 13:00 · 15:00 (datang 15 menit lebih awal)",
    "loc.dist": "Dari Ubud",
    "loc.distD": "± 25 menit berkendara ke utara dari pusat Ubud, dekat Terasering Tegallalang. Antar-jemput hotel tersedia sesuai permintaan.",
    "loc.dir": "Petunjuk Arah di Google Maps",
    "faq.title": "Cave Tubing Bali — <span>Perlu diketahui</span>",
    q0: "Apa itu Cave Tubing Bali dan kenapa lagi viral?",
    a0: "Cave Tubing Bali adalah petualangan sungai viral di mana kamu mengapung di atas ban melewati air mata air jernih dan 15 terowongan peninggalan kolonial Jepang di Sapat, Tegallalang dekat Ubud. Berbeda dari rafting yang ekstrem, cave tubing memadukan goa tersembunyi, hutan hijau, dan arus santai sehingga aman dan fotogenik untuk semua.",
    q1: "Berapa lama durasi cave tubing di Ubud?",
    a1: "Menyusuri sungai memakan waktu sekitar 45 menit sepanjang rute 1,5 km melewati 15 goa dan aliran hutan yang tenang. Siapkan total sekitar 2–3 jam termasuk shuttle, briefing, bilas, dan makan siang di Pandawa Ubud Cafe.",
    q2: "Apa yang perlu saya bawa?",
    a2: "Pakai baju renang atau pakaian cepat kering dan sandal gunung/air yang aman. Bawa baju ganti dan sunscreen. Loker, kamar bilas, dan handuk tersedia di lokasi, dan pouch HP anti air berguna jika ingin foto sendiri.",
    q3: "Apakah Cave Tubing Bali aman untuk anak dan yang tidak bisa berenang?",
    a3: "Ya! Keselamatan adalah prioritas kami — \"Let's have fun and stay safe\". Setiap tamu mendapat helm dan pelampung, briefing keselamatan, dan didampingi pemandu sepanjang perjalanan. Tidak perlu bisa berenang, dan anak kecil bisa naik tandem.",
    q4: "Berapa harga Cave Tubing Bali & bagaimana cara booking?",
    a4: "Gunakan formulir booking di atas atau chat kami via WhatsApp. Bayar online untuk harga flat spesial IDR 250.000 / orang (dewasa & anak), booking online dan bayar di lokasi IDR 350.000 / orang, atau walk-in dengan harga reguler (Dewasa IDR 675.000, Anak IDR 525.000).",
    q5: "Kenapa harga bayar online jauh lebih murah?",
    a5: "Karena dengan pembayaran online, kami sebagai pelaku usaha tidak dikenakan pajak pembayaran. Itulah sebabnya kami bisa memberi harga flat spesial IDR 250.000 / orang untuk dewasa dan anak, dibanding harga reguler di lokasi.",
    q6: "Jam berapa saja jadwal mulai harian?",
    a6: "Ada 4 jadwal mulai setiap hari: 09:00, 11:00, 13:00, dan 15:00 WITA. Mohon datang minimal 15 menit sebelum jam mulai.",
    "cta.title": "Goa tersembunyi sudah memanggil. <span>Kamu ikut?</span>",
    "cta.sub": "Bergabunglah dengan ratusan tamu yang bahagia dan rasakan wisata Cave Tubing Bali yang paling tren di Tegallalang, Ubud.",
    "cta.wa": "Chat via WhatsApp",
    "ft.about": "Wisata cave river tubing tren di Sapat, Tegallalang — 15 goa kolonial Jepang, ngarai hutan, swing & Pandawa Ubud Cafe dekat Ubud.",
    "ft.explore": "Jelajahi",
    "ft.info": "Info",
    "ft.contact": "Kontak",
  };

  /* ---------- i18n (supports ?lang=id|en for SEO hreflang!) ---------- */
  const EN = {};
  $$("[data-i18n]").forEach((el) => { EN[el.dataset.i18n] = el.textContent; });
  $$("[data-i18n-html]").forEach((el) => { EN[el.dataset.i18nHtml] = el.innerHTML; });

  const urlLang = new URLSearchParams(window.location.search).get("lang");
  let lang =
    urlLang === "id" || urlLang === "en"
      ? urlLang
      : localStorage.getItem("lang") || ((navigator.language || "").toLowerCase().startsWith("id") ? "id" : "en");

  const S = {
    en: {
      title: "Cave Tubing Bali — Nukuwera Ubud River Tubing | Online IDR 250K",
      summaryAdult: "Adult", summaryKid: "Kid", photoS: "Photo Single", photoT: "Photo Tandem",
      save: "You save with online payment", total: "Estimated total", best: "BEST VALUE",
      errName: "Please enter your name.", errDate: "Please choose a tubing date.", errPax: "Please add at least 1 guest.",
      waIntro: "Hello Nukuwera Adventure! I'd like to book Cave Tubing Bali.",
      waName: "Name", waDate: "Date", waTime: "Start time", waCountry: "Country", waPay: "Payment",
      waPayOnline: "Pay Online (IDR 250K/pax)", waPayLoc: "Pay on Location (IDR 350K/pax)",
      waMsg: "Message", waTotal: "Estimated total",
    },
    id: {
      title: "Cave Tubing Bali — Nukuwera Ubud River Tubing | Online IDR 250K",
      summaryAdult: "Dewasa", summaryKid: "Anak", photoS: "Foto Single", photoT: "Foto Tandem",
      save: "Hemat dengan bayar online", total: "Estimasi total", best: "TERMURAH",
      errName: "Mohon isi nama Anda.", errDate: "Mohon pilih tanggal tubing.", errPax: "Minimal 1 peserta.",
      waIntro: "Halo Nukuwera Adventure! Saya ingin booking Cave Tubing Bali.",
      waName: "Nama", waDate: "Tanggal", waTime: "Jam mulai", waCountry: "Negara/Kota", waPay: "Pembayaran",
      waPayOnline: "Bayar Online (IDR 250K/orang)", waPayLoc: "Bayar di Lokasi (IDR 350K/orang)",
      waMsg: "Pesan", waTotal: "Estimasi total",
    },
  };

  function applyLang(l) {
    lang = l;
    document.documentElement.lang = l;
    document.title = S[l].title;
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
    $$(".lang-switch button").forEach((b) => b.classList.toggle("active", b.dataset.lang === l));
    localStorage.setItem("lang", l);
    updateSummary();
  }

  $$(".lang-switch button").forEach((b) => b.addEventListener("click", () => applyLang(b.dataset.lang)));

  /* ---------- Header / nav ---------- */
  const header = $("#header");
  const onScroll = () => header.classList.toggle("scrolled", window.scrollY > 40);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const navLinks = $("#navLinks");
  const menuToggle = $("#menuToggle");
  const closeMenu = () => { navLinks.classList.remove("open"); menuToggle.setAttribute("aria-expanded", "false"); };
  menuToggle.addEventListener("click", () => {
    const open = navLinks.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", String(open));
  });
  $$("a", navLinks).forEach((a) => a.addEventListener("click", closeMenu));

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
  const items = $$("#galleryGrid .g-item");
  const lb = $("#lightbox"), lbImg = $("#lbImg"), lbCap = $("#lbCap");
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

  /* ---------- Booking form ---------- */
  const form = $("#bookingForm");
  const qty = { adult: 2, kid: 0, photoSingle: 0, photoTandem: 0 };
  const summary = $("#summary");
  const dateInput = $("#fDate");

  const t = new Date(); t.setMinutes(t.getMinutes() - t.getTimezoneOffset());
  dateInput.min = t.toISOString().slice(0, 10);

  const payment = () => (form.payment.value === "location" ? "location" : "online");

  function calc() {
    const p = CONFIG.prices[payment()];
    const w = CONFIG.prices.walkin;
    const lines = [
      { key: "summaryAdult", n: qty.adult, sub: qty.adult * p.adult },
      { key: "summaryKid", n: qty.kid, sub: qty.kid * p.kid },
      { key: "photoS", n: qty.photoSingle, sub: qty.photoSingle * CONFIG.prices.photoSingle },
      { key: "photoT", n: qty.photoTandem, sub: qty.photoTandem * CONFIG.prices.photoTandem },
    ];
    const total = lines.reduce((s, l) => s + l.sub, 0);
    const walkinTickets = qty.adult * w.adult + qty.kid * w.kid;
    const save = walkinTickets - (qty.adult * p.adult + qty.kid * p.kid);
    return { lines, total, save };
  }

  function updateSummary() {
    if (!summary) return;
    const s = S[lang];
    const { lines, total, save } = calc();
    const p = CONFIG.prices[payment()];
    $$(".qty").forEach((row) => {
      const item = row.dataset.item;
      $("output", row).textContent = qty[item];
      const unit = $(".js-unit-price", row);
      if (unit) unit.textContent = "· IDR " + p[item] / 1000 + "K";
    });
    summary.innerHTML =
      lines.map((l) => `<div class="row"><span>${s[l.key]} × ${l.n}</span><span>${fmt(l.sub)}</span></div>`).join("") +
      (save > 0 ? `<div class="row save-row"><span>${s.save}</span><span>${fmt(save)}</span></div>` : "") +
      `<div class="row total"><span>${s.total}</span><span>${fmt(total)}</span></div>`;
  }

  $$(".qty").forEach((row) => {
    $$("button", row).forEach((btn) => btn.addEventListener("click", () => {
      const item = row.dataset.item;
      qty[item] = Math.max(0, Math.min(50, qty[item] + Number(btn.dataset.step)));
      updateSummary();
    }));
  });
  $$('input[name="payment"]').forEach((r) => r.addEventListener("change", updateSummary));

  $$(".time-chip").forEach((c) => c.addEventListener("click", () => {
    $("#fTime").value = c.dataset.time;
    $("#booking").scrollIntoView({ behavior: "smooth" });
  }));
  $$("[data-preset]").forEach((b) => b.addEventListener("click", () => {
    if (b.dataset.preset === "kid" && qty.kid === 0) qty.kid = 1;
    if (b.dataset.preset === "adult" && qty.adult === 0) qty.adult = 1;
    updateSummary();
  }));

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const s = S[lang];
    const name = form.name.value.trim();
    const date = form.date.value;
    if (!name) { alert(s.errName); form.name.focus(); return; }
    if (!date) { alert(s.errDate); form.date.focus(); return; }
    if (qty.adult + qty.kid < 1) { alert(s.errPax); return; }

    const { lines, total } = calc();
    const timeLabel = $("#fTime").selectedOptions[0].textContent;
    const msg = [
      s.waIntro,
      "",
      `• ${s.waName}: ${name}`,
      `• ${s.waDate}: ${date}`,
      `• ${s.waTime}: ${timeLabel} WITA`,
      form.country.value.trim() ? `• ${s.waCountry}: ${form.country.value.trim()}` : null,
      `• ${s.waPay}: ${payment() === "online" ? s.waPayOnline : s.waPayLoc}`,
      "",
      ...lines.filter((l) => l.n > 0).map((l) => `- ${s[l.key]} × ${l.n} = ${fmt(l.sub)}`),
      "",
      `*${s.waTotal}: ${fmt(total)}*`,
      form.message.value.trim() ? `\n${s.waMsg}: ${form.message.value.trim()}` : null,
    ].filter((x) => x !== null).join("\n");

    window.open(`https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(msg)}`, "_blank", "noopener");
  });

  $("#year").textContent = new Date().getFullYear();
  applyLang(lang);
})();
