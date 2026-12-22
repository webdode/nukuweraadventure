# Nukuwera Cave Tubing Bali — www.nukuweraadventure.com

Website resmi bertema **Cave Tubing Bali** untuk **Nukuwera Adventure** (`@nukuweradventure`), berlokasi di Sapat, Tegallalang, dekat Ubud, Bali.

- **Domain utama (Canonical SEO):** `https://www.nukuweraadventure.com/`
- **Semua foto & logo** diunduh langsung dari Instagram `@nukuweradventure` dan dikonversi ke format **WebP** optimal.
- **Harga sesuai banner resmi Nukuwera:**

| Aktivitas | Halaman | Harga / orang |
|---|---|---|
| Cave Tubing (15 Goa) — Booking Online | `/` | IDR 250.000 |
| Cave Tubing (15 Goa) — Bayar di Tempat (publish) | `/` | IDR 600.000 |
| Jungle View Swing | `/swing/` | IDR 290.000 |
| Village Cycling | `/cycling/` | IDR 650.000 |
| Village Trekking | `/trekking/` | IDR 400.000 |

- Inklusi Cave Tubing: perlengkapan river tubing, sabun & loker, guide assistant, makan siang di Pandawa Ubud Cafe. Trip setiap hari 10.00 – 17.00 WITA.
- Halaman Swing/Cycling/Trekking dibuat oleh `tools/build_activity_pages.py` (edit teks/harga di sana lalu jalankan `python3 tools/build_activity_pages.py`).

- **Kontak resmi** (terverifikasi dari Linktree `@nukuweradventure`):
  - WhatsApp: `+62 818-0445-5858`
  - Google Maps: `https://goo.gl/maps/nNQYxbjagBYTRiNw6`
  - Instagram: `@nukuweradventure` & `@pandawaubudcafe`

## Optimasi SEO — Tren Cave Tubing Bali (Terpusat di `www.nukuweraadventure.com`)

1. **Konsolidasi Canonical ke `www`:** Semua tag `canonical`, `hreflang` (EN & ID), Open Graph, Twitter Card, JSON-LD, `robots.txt`, dan `sitemap.xml` mengarah ke `https://www.nukuweraadventure.com/`.
2. **Redirect 301 Non-WWW → WWW + Anti-Duplikat `.pages.dev`:**
   - [functions/_middleware.js](functions/_middleware.js) otomatis melakukan redirect **HTTP 301** dari `nukuweraadventure.com` (HTTP/HTTPS) ke `https://www.nukuweraadventure.com` (path & query string tetap terjaga), sekaligus memberi header `X-Robots-Tag: noindex, nofollow` pada URL `*.pages.dev` agar Google hanya mengindeks domain `www.nukuweraadventure.com`.
3. **Structured Data (JSON-LD `@graph`):** `WebSite`, `TouristAttraction` / `SportsActivityLocation` / `LocalBusiness`, `OfferCatalog`, `FAQPage`, dan `BreadcrumbList`.
4. **Editorial SEO & Perbandingan:** Bagian *Ubud Cave Tubing Guide* lengkap dengan kisah 15 goa kolonial Jepang, tabel perbandingan *Cave Tubing vs. Rafting*, serta aktivitas combo (Jungle Swing, Cycling/Trekking, Pandawa Ubud Cafe).
5. **Image SEO & Core Web Vitals:** 100% WebP, nama file deskriptif, `width`/`height` eksplisit, dan `<image:image>` pada `sitemap.xml`.

## Struktur File

```
index.html
robots.txt
sitemap.xml
site.webmanifest
_headers
functions/_middleware.js # Redirect 301 non-www -> www & noindex *.pages.dev
assets/css/style.css
assets/js/main.js
assets/img/*.webp        # 19 foto & logo asli dari IG @nukuweradventure
tools/convert_to_webp.py
```

## Panduan Hosting: Dewaweb + GitHub + Cloudflare Pages (Redirect Non-WWW → WWW)

### 1. Push ke GitHub
```bash
cd nukuwer-tubing
git init && git add . && git commit -m "Website Nukuwera Cave Tubing Bali"
git branch -M main
git remote add origin https://github.com/USERNAME/nukuwera-tubing.git
git push -u origin main
```

### 2. Deploy di Cloudflare Pages
1. Buka Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Pilih repository GitHub Anda.
3. Pengaturan build:
   - Framework preset: **None**
   - Build command: *(kosongkan)*
   - Build output directory: `/`
4. Klik **Save and Deploy**.

### 3. Sambungkan Domain Dewaweb ke Cloudflare
1. Di Cloudflare Dashboard → klik **Add a domain** → masukkan `nukuweraadventure.com` → pilih paket **Free**.
2. Cloudflare akan menampilkan 2 **Nameserver** (contoh: `ada.ns.cloudflare.com` & `bob.ns.cloudflare.com`).
3. Login ke **Client Area Dewaweb** → **Domains** → pilih `nukuweraadventure.com` → **Nameservers** → pilih **Use custom nameservers** → masukkan 2 nameserver Cloudflare tadi → **Change Nameservers**.
4. Tunggu propagasi (biasanya 15 menit – 2 jam) sampai status domain di Cloudflare menjadi **Active**.

### 4. Pasang Custom Domain & Redirect 301 Non-WWW → WWW
Pilih **salah satu** (Cara 1 adalah standar resmi Cloudflare dan paling cepat di Edge):

#### Cara 1 (Direkomendasikan): Custom Domain `www` + Cloudflare Redirect Rule
1. Di Cloudflare Pages → buka project Anda → tab **Custom domains** → **Set up a custom domain** → masukkan `www.nukuweraadventure.com` → **Activate domain** (Cloudflare otomatis membuat CNAME `www`).
2. Buka menu domain `nukuweraadventure.com` → **DNS** → **Records** → tambah record dummy untuk non-www:
   - Type: `A`
   - Name: `@`
   - IPv4 address: `192.0.2.1`
   - Proxy status: **Proxied (awan oranye)** → **Save**.
3. Buka **Rules** → **Overview** (atau **Redirect Rules**) → **Create rule**:
   - Rule name: `Redirect non-www to www`
   - When incoming requests match: **Custom filter expression** → Field: `Hostname` | Operator: `equals` | Value: `nukuweraadventure.com`
   - URL redirect: Type **Dynamic** → Expression:
     `concat("https://www.nukuweraadventure.com", http.request.uri.path)`
   - Status code: **301**
   - Centang **Preserve query string** → **Deploy**.
4. Di menu **SSL/TLS** → **Edge Certificates** → aktifkan **Always Use HTTPS**.

#### Cara 2 (Alternatif via Custom Domain ganda + `_middleware.js`)
Jika Anda menghubungkan **kedua** domain (`www.nukuweraadventure.com` **dan** `nukuweraadventure.com`) di tab **Custom domains** Cloudflare Pages, file `functions/_middleware.js` yang sudah ada di repo ini otomatis menangani redirect **301** dari `nukuweraadventure.com` ke `https://www.nukuweraadventure.com`!

### 5. Verifikasi Redirect & Google Search Console
- Cek di terminal:
  ```bash
  curl -I https://nukuweraadventure.com
  ```
  Pastikan muncul `301` dan `location: https://www.nukuweraadventure.com/`.
- Daftarkan properti **`https://www.nukuweraadventure.com/`** di **Google Search Console**, lalu kirim sitemap:
  `https://www.nukuweraadventure.com/sitemap.xml`
