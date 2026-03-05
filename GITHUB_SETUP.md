# Panduan Upload ke GitHub / GitHub Upload Guide

## 🇮🇩 Bahasa Indonesia

### Langkah-langkah Upload ke GitHub

#### 1. Persiapan Repository Lokal

```bash
# Navigasi ke direktori project
cd "/home/bes/Music/Dstar Algorithm"

# Inisialisasi Git repository
git init

# Tambahkan semua file ke staging
git add .

# Commit perubahan
git commit -m "Initial commit: Implementasi Dijkstra's, A*, dan D* algorithms"
```

#### 2. Buat Repository di GitHub

1. Buka [GitHub](https://github.com)
2. Login ke akun Anda
3. Klik tombol **"+"** di pojok kanan atas, pilih **"New repository"**
4. Isi informasi repository:
   - **Repository name:** `path-planning-algorithms`
   - **Description:** `Implementasi dan perbandingan algoritma Dijkstra's, A*, dan D* untuk path planning`
   - **Public** atau **Private** (pilih sesuai kebutuhan)
   - **JANGAN** centang "Initialize this repository with a README" (karena sudah ada README.md)
5. Klik **"Create repository"**

#### 3. Hubungkan Repository Lokal dengan GitHub

```bash
# Ganti <username> dengan username GitHub Anda
git remote add origin https://github.com/<username>/path-planning-algorithms.git

# Verifikasi remote
git remote -v
```

#### 4. Push ke GitHub

```bash
# Push ke branch main
git branch -M main
git push -u origin main
```

#### 5. Jalankan Program dan Generate Gambar

```bash
# Install matplotlib jika belum
pip install matplotlib

# Jalankan setiap algoritma untuk generate gambar
python dijkstra.py
python astar.py
python dstar_fixed.py
python compare_algorithms.py
```

#### 6. Upload Gambar Hasil Simulasi

```bash
# Tambahkan gambar hasil ke git
git add *.png

# Commit gambar
git commit -m "Add simulation result images"

# Push ke GitHub
git push
```

#### 7. Verifikasi Upload

1. Buka repository di GitHub: `https://github.com/<username>/path-planning-algorithms`
2. Pastikan semua file sudah terupload
3. Check README.md tampil dengan baik
4. Verifikasi gambar-gambar hasil simulasi

---

## 🇬🇧 English

### Steps to Upload to GitHub

#### 1. Prepare Local Repository

```bash
# Navigate to project directory
cd "/home/bes/Music/Dstar Algorithm"

# Initialize Git repository
git init

# Add all files to staging
git add .

# Commit changes
git commit -m "Initial commit: Implementation of Dijkstra's, A*, and D* algorithms"
```

#### 2. Create Repository on GitHub

1. Go to [GitHub](https://github.com)
2. Login to your account
3. Click **"+"** button in top right corner, select **"New repository"**
4. Fill in repository information:
   - **Repository name:** `path-planning-algorithms`
   - **Description:** `Implementation and comparison of Dijkstra's, A*, and D* algorithms for path planning`
   - **Public** or **Private** (choose as needed)
   - **DO NOT** check "Initialize this repository with a README" (we already have README.md)
5. Click **"Create repository"**

#### 3. Connect Local Repository with GitHub

```bash
# Replace <username> with your GitHub username
git remote add origin https://github.com/<username>/path-planning-algorithms.git

# Verify remote
git remote -v
```

#### 4. Push to GitHub

```bash
# Push to main branch
git branch -M main
git push -u origin main
```

#### 5. Run Programs and Generate Images

```bash
# Install matplotlib if not already installed
pip install matplotlib

# Run each algorithm to generate images
python dijkstra.py
python astar.py
python dstar_fixed.py
python compare_algorithms.py
```

#### 6. Upload Simulation Result Images

```bash
# Add result images to git
git add *.png

# Commit images
git commit -m "Add simulation result images"

# Push to GitHub
git push
```

#### 7. Verify Upload

1. Open repository on GitHub: `https://github.com/<username>/path-planning-algorithms`
2. Ensure all files are uploaded
3. Check that README.md displays correctly
4. Verify simulation result images

---

## 📝 Troubleshooting

### Masalah: Authentication Error

**Solusi:**
```bash
# Gunakan Personal Access Token (PAT)
# 1. Buat PAT di GitHub: Settings > Developer settings > Personal access tokens
# 2. Gunakan PAT sebagai password saat push
```

### Masalah: File Terlalu Besar

**Solusi:**
```bash
# Pastikan .gitignore sudah benar
# Hapus file besar dari git cache
git rm --cached <file-name>
git commit -m "Remove large file"
```

---

## 🎯 Checklist Upload

- [ ] Git repository diinisialisasi
- [ ] Remote GitHub sudah ditambahkan
- [ ] Semua file .py sudah dicommit
- [ ] README.md sudah dicommit
- [ ] README_EN.md sudah dicommit
- [ ] .gitignore sudah dibuat
- [ ] Program sudah dijalankan
- [ ] Gambar hasil simulasi sudah digenerate
- [ ] Gambar sudah diupload ke GitHub
- [ ] Repository sudah public/accessible
- [ ] README tampil dengan baik di GitHub

---

## 📌 Catatan Penting / Important Notes

- Pastikan tidak mengupload file `__pycache__/` atau `.pyc`
- File `.gitignore` akan mengatur file mana yang tidak perlu diupload
- Gambar hasil simulasi sebaiknya di-commit agar terlihat di README
- Ukuran file gambar sebaiknya tidak terlalu besar (< 1MB per file)

---

**Happy Coding! 🚀**
