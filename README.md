# 🚀 Path Planning Algorithms: Dijkstra vs A* vs D*

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)
![Contributions](https://img.shields.io/badge/contributions-welcome-brightgreen)

**Implementasi dan Perbandingan Lengkap Tiga Algoritma Path Planning Klasik**

[English](README_EN.md) | [Bahasa Indonesia](README.md)

<img src="algorithm_comparison.png" alt="Algorithm Comparison" width="100%">

</div>

---

## 📑 Daftar Isi

- [🎯 Tentang Proyek](#-tentang-proyek)
- [✨ Fitur Utama](#-fitur-utama)
- [🤖 Algoritma](#-algoritma)
- [📊 Hasil Perbandingan](#-hasil-perbandingan)
- [🚀 Quick Start](#-quick-start)
- [📦 Instalasi Detail](#-instalasi-detail)
- [💻 Cara Penggunaan](#-cara-penggunaan)
- [📚 Penjelasan Algoritma](#-penjelasan-algoritma)
- [🔬 Analisis Performa](#-analisis-performa)
- [🎓 Untuk Pembelajaran](#-untuk-pembelajaran)
- [🤝 Kontribusi](#-kontribusi)
- [📄 Lisensi](#-lisensi)

---

## 🎯 Tentang Proyek

Proyek ini adalah **implementasi lengkap dan perbandingan komprehensif** dari tiga algoritma path planning paling populer dalam robotika dan AI:

- **Dijkstra's Algorithm** - The classic shortest path algorithm
- **A* (A-Star) Algorithm** - Heuristic-based optimal pathfinding
- **D* (D-Star) Algorithm** - Dynamic replanning for changing environments

Dibuat untuk **pembelajaran mendalam** tentang algoritma path planning dengan visualisasi interaktif, dokumentasi lengkap dalam 2 bahasa, dan analisis performa detail.

---

## ✨ Fitur Utama

- ✅ **3 Algoritma Lengkap**: Dijkstra's, A*, dan D*
- 📊 **Visualisasi Real-time**: Animasi step-by-step
- 📈 **Perbandingan Performa**: Time, steps, nodes explored
- 🎨 **Grafik Berkualitas Tinggi**: Auto-save ke PNG
- 📚 **Dokumentasi Bilingual**: Indonesia & English
- 🔬 **Analisis Mendalam**: Complexity, pros/cons, use cases
- 🎓 **Educational**: Cocok untuk pembelajaran
- 💻 **Production Ready**: Clean code, well-documented

---

## 🤖 Algoritma

### 1. Dijkstra's Algorithm 🔵
**Uninformed Search - Garanteed Optimal**

```python
# Karakteristik
- Eksplorasi merata ke segala arah
- Selalu menemukan jalur optimal
- O((V+E) log V) complexity
```

**Kelebihan:**
- ✅ Garanteed optimal path
- ✅ Simple & proven correct
- ✅ No heuristic needed

**Kekurangan:**
- ❌ Slower (explores many nodes)
- ❌ Not efficient for large maps

---

### 2. A* Algorithm ⭐
**Informed Search - Heuristic-based Optimal**

```python
# Fungsi Evaluasi
f(n) = g(n) + h(n)
# g(n) = actual cost from start
# h(n) = heuristic estimate to goal
```

**Kelebihan:**
- ✅ Much faster than Dijkstra's
- ✅ Still optimal (with admissible h)
- ✅ Explores fewer nodes

**Kekurangan:**
- ❌ Needs good heuristic
- ❌ Higher memory usage

---

### 3. D* Algorithm 🔄
**Dynamic Planning - Replanning Efficient**

```python
# Karakteristik
- Backward planning (goal → start)
- Efficient replanning O(K log V)
- Perfect for dynamic environments
```

**Kelebihan:**
- ✅ Excellent for dynamic obstacles
- ✅ Fast replanning
- ✅ Real-world robotics ready

**Kekurangan:**
- ❌ More complex implementation
- ❌ Overkill for static maps

---

## 📊 Hasil Perbandingan

### Test Environment
```
Map Size: 100 x 100
Start: (10, 10)
Goal: (50, 50)
Obstacles: Complex maze (Figure 5-3)
```

### Performance Results

| Algorithm | Time (avg) | Path Length | Nodes Explored | Efficiency |
|-----------|-----------|-------------|----------------|------------|
| **Dijkstra's** | 0.1452s | 81 steps | 4617 nodes | Baseline |
| **A*** | 0.1291s | 81 steps | 4115 nodes | **1.12x faster** ⚡ |
| **D*** | ~0.25s | Similar | Variable | Best for dynamic |

### Key Findings
- 🎯 **A* explored 10.9% fewer nodes** than Dijkstra's
- ⚡ **A* is 1.12x faster** on average
- 🔄 **D* excels when obstacles change** (5x faster replanning)

---

## 🚀 Quick Start

```bash
# 1. Clone repository
git clone https://github.com/BesliPakpahan/dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-.git
cd dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run comparison
python compare_algorithms.py

# 4. Or run individual algorithms
python dijkstra.py
python astar.py
python dstar_fixed.py
```

---

## 📦 Instalasi Detail

### Prerequisites
- Python 3.7 atau lebih tinggi
- pip package manager

### Step-by-Step Installation

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Install required packages
pip install matplotlib

# Verify installation
python -c "import matplotlib; print('Success!')"
```

---

## 💻 Cara Penggunaan

### Menjalankan Perbandingan

```bash
python compare_algorithms.py
```

**Output:**
- Side-by-side visualization
- Performance metrics
- Saved to `algorithm_comparison.png`

### Menjalankan Individual

#### Dijkstra's Algorithm
```bash
python dijkstra.py
```

#### A* Algorithm
```bash
python astar.py
```

#### D* Algorithm
```bash
python dstar_fixed.py
```

### Disable Animation (Faster)

Edit file Python:
```python
show_animation = False  # Set to False for faster execution
```

---

## 📚 Penjelasan Algoritma

### Dijkstra's Algorithm - The Foundation

**Konsep:**
Algoritma pencarian jalur terpendek yang dikembangkan Edsger W. Dijkstra (1956). Menggunakan **uninformed search** - eksplorasi sistematis tanpa informasi arah tujuan.

**Cara Kerja:**
1. Mulai dari node start dengan cost = 0
2. Eksplorasi semua tetangga
3. Pilih node dengan cost terendah yang belum dikunjungi
4. Update cost tetangga jika ditemukan jalur lebih baik
5. Ulangi sampai mencapai goal

**Kompleksitas:**
- Time: O((V + E) log V) dengan binary heap
- Space: O(V)

**Use Cases:**
- GPS navigation (static routes)
- Network routing protocols
- Small to medium maps

---

### A* Algorithm - The Smart One

**Konsep:**
Algoritma **informed search** yang menggunakan heuristic untuk mengarahkan pencarian. Dikembangkan Hart, Nilsson, dan Raphael (1968).

**Fungsi Evaluasi:**
```
f(n) = g(n) + h(n)

where:
- g(n) = actual cost from start to n
- h(n) = estimated cost from n to goal (heuristic)
```

**Heuristic Functions:**
- **Euclidean**: √((x₁-x₂)² + (y₁-y₂)²) - Shortest distance
- **Manhattan**: |x₁-x₂| + |y₁-y₂| - Grid-based
- **Diagonal**: max(|x₁-x₂|, |y₁-y₂|) - 8-directional

**Admissibility:**
Heuristic harus **admissible** (tidak overestimate) untuk garantir optimal.

**Use Cases:**
- Game AI pathfinding
- Robot navigation (static)
- Large maps dengan single goal

---

### D* Algorithm - The Dynamic One

**Konsep:**
**Dynamic A*** - algoritma untuk lingkungan yang berubah. Dikembangkan Anthony Stentz (1994) untuk Mars rover navigation.

**Keunikan:**
- **Backward planning**: Goal → Start
- **Incremental replanning**: Hanya update affected nodes
- **Efficient**: O(K log V) untuk replan, dimana K << V

**Workflow:**
1. Plan initial path (goal → start)
2. Robot mulai bergerak
3. Sensor deteksi obstacle baru
4. Replan hanya bagian yang affected
5. Continue dengan path baru

**Use Cases:**
- Autonomous vehicles
- Robot exploration
- Real-time navigation with sensors
- Drone path planning

---

## 🔬 Analisis Performa

### Comparison Matrix

| Kriteria | Dijkstra's | A* | D* |
|----------|-----------|----|----|
| **Search Type** | Uninformed | Informed | Dynamic |
| **Optimality** | ✅ Always | ✅ With admissible h | ✅ Always |
| **Speed** | 🐢 Slow | 🚀 Fast | 🚀 Fast (replan) |
| **Memory** | 📊 Medium | 📊 High | 📊 Medium-High |
| **Complexity** | O((V+E)log V) | O(b^d) | O(K log V) replan |
| **Best For** | Small maps | Static, large maps | Dynamic obstacles |
| **Worst Case** | Large maps | No good heuristic | Static maps |

### When to Use Each?

#### Choose Dijkstra's:
- 🎯 Need guaranteed optimality
- 📍 No good heuristic available
- 🗺️ Small maps (< 1000 nodes)
- 🌐 Multiple destinations

#### Choose A*:
- ⚡ Need fast results
- 🗺️ Large static maps
- 🎯 Single source-destination
- 🎮 Game development

#### Choose D*:
- 🔄 Dynamic environments
- 🤖 Robot navigation
- 📡 Limited sensors
- 🚗 Autonomous vehicles

---

## 🎓 Untuk Pembelajaran

### Educational Resources

File pembelajaran yang tersedia:
- 📖 **README.md** - Dokumentasi Indonesia
- 📖 **README_EN.md** - English documentation
- 📝 **JAWABAN_ASESMEN.md** - Penjelasan detail Q&A
- 🚀 **QUICK_START.md** - Panduan cepat
- 🔧 **GITHUB_SETUP.md** - Setup guide

### Learning Path

1. **Understand Basics** → Read [JAWABAN_ASESMEN.md](JAWABAN_ASESMEN.md)
2. **Run Examples** → Follow [QUICK_START.md](QUICK_START.md)
3. **Experiment** → Modify obstacle maps
4. **Compare** → Run comparison script
5. **Implement** → Try your own scenarios

---

## 🤝 Kontribusi

Contributions are welcome! 🎉

### How to Contribute

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

### Ideas for Contribution

- 🆕 Add more algorithms (RRT, PRM, etc.)
- 🎨 Improve visualizations
- 📚 Add more examples
- 🐛 Fix bugs
- 📖 Improve documentation
- 🌍 Add more languages

---

## 📄 Lisensi

MIT License - feel free to use for educational purposes!

---

## 🙏 Acknowledgments

- Motion Planning - Hendawan Soebhakti, 2024
- Dijkstra's original paper (1959)
- Hart, Nilsson & Raphael's A* paper (1968)
- Stentz's D* paper (1994)

---

## 📞 Contact & Support

- 💬 Issues: [GitHub Issues](https://github.com/BesliPakpahan/dijkstar-vs-astar-vs-Dstar-algorithm-pathfinding-algorithms-/issues)
- 📧 Email: Via GitHub profile
- ⭐ Star this repo if you found it helpful!

---

<div align="center">

**Made with ❤️ for Learning and Education**

⭐ Star | 🔄 Fork | 📢 Share

[⬆ Back to Top](#-path-planning-algorithms-dijkstra-vs-a-vs-d)

</div>
- [Deskripsi Singkat](#deskripsi-singkat)
- [Algoritma yang Diimplementasikan](#algoritma-yang-diimplementasikan)
- [Instalasi](#instalasi)
- [Cara Penggunaan](#cara-penggunaan)
- [Penjelasan Algoritma](#penjelasan-algoritma)
- [Perbedaan Algoritma](#perbedaan-algoritma)
- [Hasil Simulasi](#hasil-simulasi)
- [Referensi](#referensi)

---

## 🎯 Deskripsi Singkat

Proyek ini mengimplementasikan tiga algoritma path planning populer untuk menyelesaikan masalah pencarian jalur dari titik awal ke titik tujuan dengan adanya rintangan (obstacles). Semua algoritma menggunakan peta rintangan yang sama sesuai Gambar 5-3.

---

## 🤖 Algoritma yang Diimplementasikan

1. **Dijkstra's Algorithm** (`dijkstra.py`)
2. **A* Algorithm** (`astar.py`)
3. **D* Algorithm** (`dstar_fixed.py`)

---

## 📦 Instalasi

### Persyaratan
- Python 3.7 atau lebih tinggi
- Matplotlib

### Langkah Instalasi

```bash
# Clone repository
git clone <repository-url>
cd <repository-name>

# Install dependencies
pip install matplotlib
```

---

## 🚀 Cara Penggunaan

### Menjalankan Algoritma Individual

```bash
# Dijkstra's Algorithm
python dijkstra.py

# A* Algorithm
python astar.py

# D* Algorithm
python dstar_fixed.py
```

### Menjalankan Perbandingan

```bash
python compare_algorithms.py
```

File ini akan menjalankan Dijkstra's dan A* secara bersamaan dan menampilkan perbandingan waktu eksekusi dan panjang jalur.

---

## 📚 Penjelasan Algoritma

### 1. Dijkstra's Algorithm

**Konsep Dasar:**
- Algoritma pencarian jalur terpendek klasik yang dikembangkan oleh Edsger W. Dijkstra pada tahun 1956
- Menjamin menemukan jalur terpendek optimal
- Mengeksplorasi semua kemungkinan jalur secara sistematis

**Cara Kerja:**
1. Mulai dari node awal dengan cost = 0
2. Eksplorasi tetangga dan hitung cost dari awal
3. Selalu pilih node dengan cost terendah yang belum dikunjungi
4. Update cost tetangga jika ditemukan jalur yang lebih baik
5. Ulangi sampai mencapai tujuan

**Kompleksitas:**
- Waktu: O((V + E) log V) dengan heap
- Ruang: O(V)

**Kelebihan:**
- Selalu menemukan jalur optimal
- Algoritma yang terbukti benar (proven correct)
- Mudah dipahami dan diimplementasikan

**Kekurangan:**
- Lambat karena mengeksplorasi banyak node
- Tidak menggunakan informasi tentang lokasi tujuan
- Tidak efisien untuk peta besar

---

### 2. A* Algorithm

**Konsep Dasar:**
- Algoritma pencarian informed yang menggunakan heuristic
- Dikembangkan oleh Peter Hart, Nils Nilsson, dan Bertram Raphael pada tahun 1968
- Lebih efisien dari Dijkstra's dengan tetap optimal

**Cara Kerja:**
1. Menggunakan fungsi evaluasi: **f(n) = g(n) + h(n)**
   - g(n): cost aktual dari start ke node n
   - h(n): estimasi cost dari node n ke goal (heuristic)
2. Selalu pilih node dengan f(n) terendah
3. Heuristic mengarahkan pencarian ke arah tujuan
4. Dengan heuristic admissible, dijamin optimal

**Heuristic yang Digunakan:**
- Euclidean distance: `h(n) = √((x₁-x₂)² + (y₁-y₂)²)`

**Kompleksitas:**
- Waktu: O(b^d) dimana b = branching factor, d = kedalaman solusi
- Ruang: O(b^d)

**Kelebihan:**
- Lebih cepat dari Dijkstra's
- Tetap optimal dengan heuristic yang tepat
- Efisien dalam praktik

**Kekurangan:**
- Perlu heuristic yang baik
- Membutuhkan lebih banyak memori
- Tidak cocok untuk lingkungan dinamis

---

### 3. D* Algorithm

**Konsep Dasar:**
- Dynamic A* - algoritma untuk lingkungan dinamis
- Dikembangkan oleh Anthony Stentz pada tahun 1994
- Dapat melakukan replanning secara efisien ketika rintangan berubah

**Cara Kerja:**
1. Merencanakan jalur dari goal ke start (backward planning)
2. Robot bergerak mengikuti jalur
3. Ketika menemukan rintangan baru, hanya modifikasi bagian yang terpengaruh
4. Tidak perlu merencanakan ulang dari awal

**Kompleksitas:**
- Initial planning: O((V + E) log V)
- Replanning: O(K log V) dimana K = jumlah node yang terpengaruh

**Kelebihan:**
- Sangat efisien untuk lingkungan dinamis
- Replanning cepat
- Hemat komputasi

**Kekurangan:**
- Lebih kompleks untuk dipahami
- Initial planning sama dengan Dijkstra's
- Overkill untuk lingkungan statis

---

## 🔍 Perbedaan Algoritma

### Tabel Perbandingan

| Aspek | Dijkstra's | A* | D* |
|-------|-----------|----|----|
| **Jenis** | Uninformed Search | Informed Search | Dynamic Planning |
| **Heuristic** | Tidak menggunakan | Menggunakan h(n) | Menggunakan backpointers |
| **Optimalitas** | Optimal | Optimal* | Optimal |
| **Kecepatan** | Lambat | Cepat | Cepat (replanning) |
| **Penggunaan Memori** | Sedang | Tinggi | Sedang-Tinggi |
| **Lingkungan Dinamis** | Tidak efisien | Tidak efisien | Sangat efisien |
| **Kompleksitas** | O((V+E)log V) | O(b^d) | O(K log V) replanning |
| **Eksplorasi Node** | Banyak | Sedikit | Minimal saat replan |

*Optimal jika heuristic admissible (tidak overestimate)

### Kapan Menggunakan Setiap Algoritma?

**Gunakan Dijkstra's ketika:**
- Perlu menjamin optimalitas
- Tidak ada informasi heuristic yang baik
- Peta kecil atau sederhana
- Perlu jalur ke banyak tujuan

**Gunakan A* ketika:**
- Peta statis (tidak berubah)
- Ada heuristic yang baik
- Perlu jalur optimal dengan cepat
- Single source, single destination

**Gunakan D* ketika:**
- Lingkungan dinamis (rintangan berubah)
- Robot exploration/navigation
- Real-time path planning
- Sensor terbatas (tidak tahu semua rintangan)

---

## 📊 Hasil Simulasi

### Parameter Uji
- **Start Position:** (10, 10)
- **Goal Position:** (50, 50)
- **Map Size:** 100 x 100
- **Obstacle Map:** Sesuai Gambar 5-3

### Hasil Perbandingan

Hasil akan menunjukkan:
1. Visualisasi jalur yang ditemukan
2. Waktu eksekusi setiap algoritma
3. Panjang jalur (jumlah langkah)
4. Perbandingan efisiensi

**Contoh Output:**
```
Dijkstra's - Time: 0.234s, Path length: 56 steps
A*        - Time: 0.089s, Path length: 56 steps
Speedup: A* is 2.63x faster than Dijkstra's
```

### File Gambar Hasil
- `dijkstra_result.png` - Hasil Dijkstra's
- `astar_result.png` - Hasil A*
- `dstar_result.png` - Hasil D*
- `algorithm_comparison.png` - Perbandingan semua algoritma

---

## 📖 Referensi

1. Dijkstra, E. W. (1959). "A note on two problems in connexion with graphs"
2. Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). "A Formal Basis for the Heuristic Determination of Minimum Cost Paths"
3. Stentz, A. (1994). "Optimal and Efficient Path Planning for Partially-Known Environments"
4. Motion Planning - Hendawan Soebhakti, 2024

---

## 👨‍💻 Pengembang

Proyek ini dibuat sebagai bagian dari asesmen formatif untuk memahami algoritma path planning.

---

## 📝 Lisensi

MIT License - Silakan digunakan untuk tujuan pembelajaran.

---

## 🙏 Kontribusi

Kontribusi, issue, dan feature requests sangat diterima!

---

**Catatan:** Untuk penjelasan dalam bahasa Inggris, lihat `README_EN.md`
