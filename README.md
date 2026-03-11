# 🗺️ Probabilistic Road Map (PRM) Algorithm

<p align="center">
  <img src="https://img.shields.io/badge/python-3.7%2B-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/status-active-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/contributions-welcome-orange?style=for-the-badge" />
</p>

<p align="center">
  <b>Implementasi Algoritma PRM untuk Path Planning Robot &nbsp;|&nbsp; PRM Algorithm Implementation for Robot Path Planning</b>
</p>

<p align="center">
  <a href="#bahasa-indonesia">🇮🇩 Bahasa Indonesia</a> &nbsp;|&nbsp;
  <a href="#english">🇬🇧 English</a>
</p>

---

## 🎬 Simulation Results / Hasil Simulasi

### Without Extra Obstacles / Tanpa Obstacle Tambahan

<p align="center">
  <img src="outputs/prm_without_extra_obstacle.gif" width="500" alt="PRM Without Extra Obstacles - Animation"/>
</p>
<p align="center">
  <img src="outputs/prm_without_extra_obstacle.png" width="500" alt="PRM Without Extra Obstacles - Final Path"/>
</p>

### With Extra Obstacles / Dengan Obstacle Tambahan

<p align="center">
  <img src="outputs/prm_with_extra_obstacle.gif" width="500" alt="PRM With Extra Obstacles - Animation"/>
</p>
<p align="center">
  <img src="outputs/prm_with_extra_obstacle.png" width="500" alt="PRM With Extra Obstacles - Final Path"/>
</p>

---

<a id="bahasa-indonesia"></a>
## 🇮🇩 Bahasa Indonesia

### 📖 Tentang Proyek

Proyek ini mengimplementasikan algoritma **Probabilistic Road Map (PRM)** — sebuah metode perencanaan lintasan (*path planning*) berbasis sampling untuk robot di lingkungan 2D. PRM bekerja dengan menyebar titik-titik sampel secara acak di ruang konfigurasi bebas hambatan, lalu menghubungkan titik-titik tersebut menjadi sebuah graf yang kemudian dicari menggunakan Dijkstra untuk menemukan lintasan terpendek.

### ✨ Fitur Utama

- ✅ Implementasi lengkap algoritma PRM
- ✅ Dua skenario simulasi: tanpa obstacle tambahan & dengan obstacle tambahan
- ✅ Visualisasi animasi proses pencarian lintasan (GIF & MP4)
- ✅ Gambar statis hasil akhir simulasi
- ✅ Kode bersih, terstruktur, dan terdokumentasi

### 🗂️ Struktur File

```
├── probabilistic_road_map.py               # PRM tanpa obstacle tambahan
├── probabilistic_road_map_extra_obstacle.py # PRM dengan obstacle tambahan
├── generate_prm_outputs.py                 # Script pembuat gambar, video & GIF
├── outputs/
│   ├── prm_without_extra_obstacle.png      # Gambar tanpa obstacle tambahan
│   ├── prm_without_extra_obstacle.gif      # Animasi tanpa obstacle tambahan
│   ├── prm_without_extra_obstacle.mp4      # Video tanpa obstacle tambahan
│   ├── prm_with_extra_obstacle.png         # Gambar dengan obstacle tambahan
│   ├── prm_with_extra_obstacle.gif         # Animasi dengan obstacle tambahan
│   └── prm_with_extra_obstacle.mp4         # Video dengan obstacle tambahan
└── JAWABAN_ASESMEN.md                      # Jawaban pertanyaan asesmen (Q1–Q5)
```

### 🚀 Cara Menjalankan

**1. Install dependensi:**
```bash
pip install numpy matplotlib scipy pillow
```

**2. Jalankan simulasi interaktif:**
```bash
# Tanpa obstacle tambahan
python probabilistic_road_map.py

# Dengan obstacle tambahan
python probabilistic_road_map_extra_obstacle.py
```

**3. Hasilkan semua gambar, video, dan GIF sekaligus:**
```bash
python generate_prm_outputs.py
```

### 🗺️ Konfigurasi Lingkungan

| Parameter | Nilai |
|-----------|-------|
| Titik Start | `(-5, -5)` |
| Titik Goal | `(50, 50)` |
| Jumlah Sampel | `500` titik |
| Koneksi per Node | `10` tetangga terdekat |
| Panjang Edge Maksimum | `30.0 m` |
| Radius Robot | `1.0 m` |

#### Obstacle Standar (kedua skenario)
| Obstacle | Koordinat |
|----------|-----------|
| Dinding bawah | `y=-10`, `x=-10` hingga `x=59` |
| Dinding kanan | `x=60`, `y=-10` hingga `y=59` |
| Dinding atas | `y=60`, `x=-10` hingga `x=60` |
| Dinding kiri | `x=-10`, `y=-10` hingga `y=60` |
| Dinding vertikal kiri (dalam) | `x=20`, `y=-10` hingga `y=39` |
| Dinding vertikal kanan (dalam) | `x=40`, `y=20` hingga `y=60` |

#### Obstacle Tambahan (skenario 2)
| Obstacle | Koordinat |
|----------|-----------|
| Dinding horizontal bawah | `y=10`, `x=-10` hingga `x=10` |
| Dinding horizontal atas | `y=30`, `x=0` hingga `x=20` |

### 🔁 Cara Kerja Algoritma PRM

```
Fase Preprocessing (dilakukan sekali):
┌─────────────────────────────────────────────────────────┐
│  1. SAMPLING   → Sebar N titik sampel secara acak       │
│                  di ruang bebas hambatan                 │
│  2. CONNECTION → Hubungkan titik-titik yang saling      │
│                  "terlihat" (tidak ada tabrakan)         │
│                  untuk membangun graf jalan (road map)   │
└─────────────────────────────────────────────────────────┘

Fase Query (untuk setiap permintaan path):
┌─────────────────────────────────────────────────────────┐
│  3. QUERY      → Tambahkan titik start & goal ke graf   │
│  4. SEARCH     → Gunakan Dijkstra untuk mencari         │
│                  lintasan terpendek                      │
│  5. OUTPUT     → Kembalikan lintasan start → goal       │
└─────────────────────────────────────────────────────────┘
```

---

<a id="english"></a>
## 🇬🇧 English

### 📖 About This Project

This project implements the **Probabilistic Road Map (PRM)** algorithm — a sampling-based path planning method for robots in a 2D environment. PRM randomly scatters sample points in the collision-free configuration space, connects them into a graph based on visibility, and searches the graph using Dijkstra's algorithm to find the shortest path.

### ✨ Key Features

- ✅ Full PRM algorithm implementation
- ✅ Two simulation scenarios: without extra obstacles & with extra obstacles
- ✅ Animated visualisation of the search process (GIF & MP4 video)
- ✅ Static final-path images
- ✅ Clean, structured, and documented code

### 🗂️ File Structure

```
├── probabilistic_road_map.py               # PRM without extra obstacles
├── probabilistic_road_map_extra_obstacle.py # PRM with extra obstacles
├── generate_prm_outputs.py                 # Script to generate images, video & GIF
├── outputs/
│   ├── prm_without_extra_obstacle.png
│   ├── prm_without_extra_obstacle.gif
│   ├── prm_without_extra_obstacle.mp4
│   ├── prm_with_extra_obstacle.png
│   ├── prm_with_extra_obstacle.gif
│   └── prm_with_extra_obstacle.mp4
└── JAWABAN_ASESMEN.md                      # Assessment answers (Q1–Q5)
```

### 🚀 How to Run

**1. Install dependencies:**
```bash
pip install numpy matplotlib scipy pillow
```

**2. Run interactive simulation:**
```bash
# Without extra obstacles
python probabilistic_road_map.py

# With extra obstacles
python probabilistic_road_map_extra_obstacle.py
```

**3. Generate all images, videos, and GIFs at once:**
```bash
python generate_prm_outputs.py
```

### 🗺️ Environment Configuration

| Parameter | Value |
|-----------|-------|
| Start Position | `(-5, -5)` |
| Goal Position | `(50, 50)` |
| Sample Count | `500` points |
| Connections per Node | `10` nearest neighbours |
| Max Edge Length | `30.0 m` |
| Robot Radius | `1.0 m` |

#### Standard Obstacles (both scenarios)
| Obstacle | Coordinates |
|----------|-------------|
| Bottom wall | `y=-10`, `x=-10` to `x=59` |
| Right wall | `x=60`, `y=-10` to `y=59` |
| Top wall | `y=60`, `x=-10` to `x=60` |
| Left wall | `x=-10`, `y=-10` to `y=60` |
| Left inner vertical wall | `x=20`, `y=-10` to `y=39` |
| Right inner vertical wall | `x=40`, `y=20` to `y=60` |

#### Extra Obstacles (scenario 2)
| Obstacle | Coordinates |
|----------|-------------|
| Lower horizontal wall | `y=10`, `x=-10` to `x=10` |
| Upper horizontal wall | `y=30`, `x=0` to `x=20` |

### 🔁 How PRM Works

```
Preprocessing Phase (done once):
┌─────────────────────────────────────────────────────────┐
│  1. SAMPLING   → Scatter N random sample points in      │
│                  the collision-free configuration space  │
│  2. CONNECTION → Connect points that have a clear line  │
│                  of sight (no obstacle collision) to     │
│                  build the road map graph               │
└─────────────────────────────────────────────────────────┘

Query Phase (for each path request):
┌─────────────────────────────────────────────────────────┐
│  3. QUERY      → Add start & goal nodes to the graph   │
│  4. SEARCH     → Use Dijkstra to find the shortest path │
│  5. OUTPUT     → Return the path from start to goal    │
└─────────────────────────────────────────────────────────┘
```

### 📊 Algorithm Complexity

| Phase | Time Complexity |
|-------|----------------|
| Sampling | O(n) |
| Road Map Construction | O(n² log n) |
| Dijkstra Search | O((n + e) log n) |

where `n` = number of sample points and `e` = number of edges in the road map.

---

## 📚 Assessment Answers / Jawaban Asesmen

See [JAWABAN_ASESMEN.md](JAWABAN_ASESMEN.md) for full bilingual answers to assessment questions 1–5.

---

## 📄 License

This project is licensed under the MIT License.

---

<p align="center">
  Motion Planning — PRM Algorithm Implementation &nbsp;|&nbsp; 2024
</p>
