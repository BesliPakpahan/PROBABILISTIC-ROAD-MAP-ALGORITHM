# 🚀 Quick Start Guide

## Panduan Cepat Memulai / Quick Start

---

## 🇮🇩 Bahasa Indonesia

### 1. Instalasi

```bash
# Install dependensi
pip install -r requirements.txt
```

### 2. Jalankan Program

```bash
# Jalankan masing-masing algoritma
python dijkstra.py       # Algoritma Dijkstra
python astar.py          # Algoritma A*
python dstar_fixed.py    # Algoritma D*

# Atau jalankan perbandingan
python compare_algorithms.py
```

### 3. Hasil

Program akan:
- ✅ Menampilkan visualisasi path planning
- ✅ Menyimpan gambar hasil di file PNG
- ✅ Menampilkan waktu eksekusi dan panjang jalur

### 4. File Hasil

Setelah menjalankan program, Anda akan mendapat:
- `dijkstra_result.png` - Hasil Dijkstra's
- `astar_result.png` - Hasil A*
- `dstar_result.png` - Hasil D*
- `algorithm_comparison.png` - Perbandingan

---

## 🇬🇧 English

### 1. Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### 2. Run Programs

```bash
# Run individual algorithms
python dijkstra.py       # Dijkstra's Algorithm
python astar.py          # A* Algorithm
python dstar_fixed.py    # D* Algorithm

# Or run comparison
python compare_algorithms.py
```

### 3. Results

The programs will:
- ✅ Display path planning visualization
- ✅ Save result images to PNG files
- ✅ Show execution time and path length

### 4. Output Files

After running the programs, you will get:
- `dijkstra_result.png` - Dijkstra's result
- `astar_result.png` - A* result
- `dstar_result.png` - D* result
- `algorithm_comparison.png` - Comparison

---

## 📂 Struktur File / File Structure

```
Dstar Algorithm/
│
├── dijkstra.py              # Dijkstra's algorithm implementation
├── astar.py                 # A* algorithm implementation
├── dstar_fixed.py           # D* algorithm implementation (fixed)
├── dstar.py                 # Original D* (has errors)
├── compare_algorithms.py    # Comparison script
│
├── README.md                # Dokumentasi Indonesia
├── README_EN.md             # English documentation
├── JAWABAN_ASESMEN.md       # Jawaban lengkap asesmen formatif
├── GITHUB_SETUP.md          # Panduan upload ke GitHub
├── QUICK_START.md           # Panduan cepat (file ini)
│
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
│
└── [hasil gambar .png]     # Result images (after running)
```

---

## 🎓 Untuk Asesmen Formatif

### Pertanyaan 1: Simulasi Algoritma
✅ Semua algoritma sudah diimplementasikan dengan peta yang sama

### Pertanyaan 2: Perbedaan Algoritma
✅ Lihat `JAWABAN_ASESMEN.md` untuk penjelasan lengkap

---

## ⚡ Tips

1. **Animasi lambat?** Edit `show_animation = False` di file .py
2. **Gambar tidak tersimpan?** Pastikan matplotlib terinstall dengan benar
3. **Error saat run?** Pastikan Python 3.7+ dan matplotlib sudah terinstall

---

## 📞 Need Help?

Baca dokumentasi lengkap di:
- `README.md` (Bahasa Indonesia)
- `README_EN.md` (English)
- `JAWABAN_ASESMEN.md` (Penjelasan detail algoritma)

---

**Happy Learning! 🎉**
