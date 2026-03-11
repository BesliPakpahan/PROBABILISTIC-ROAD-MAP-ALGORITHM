# 📝 Jawaban Asesmen / Assessment Answers
## Probabilistic Road Map (PRM) Algorithm

<p align="center">
  <a href="#indo">🇮🇩 Bahasa Indonesia</a> &nbsp;|&nbsp;
  <a href="#english">🇬🇧 English</a>
</p>

---

<a id="indo"></a>
# 🇮🇩 BAHASA INDONESIA

---

## Pertanyaan 1 — Tambahan Obstacle

> Tambahkan obstacle tambahan pada program PRM

### Jawaban

Dua obstacle tambahan ditambahkan pada fungsi `main()` di file `probabilistic_road_map_extra_obstacle.py`:

```python
# Obstacle tambahan
for i in range(0, 21):
    ox.append(i)
    oy.append(30)      # Dinding horizontal di y=30, x=0 sampai x=20

for i in range(-10, 11):
    ox.append(i)
    oy.append(10)      # Dinding horizontal di y=10, x=-10 sampai x=10
```

**Penjelasan obstacle tambahan:**

| Obstacle | Posisi | Efek |
|----------|--------|------|
| Dinding horizontal atas | `y=30`, `x=0..20` | Memblokir jalur tengah-kiri area, robot harus memutar |
| Dinding horizontal bawah | `y=10`, `x=-10..10` | Mempersempit area sekitar titik start `(-5, -5)` |

Kedua obstacle ini memperkaya kompleksitas lingkungan sehingga algoritma PRM harus menemukan lintasan yang lebih kreatif melalui celah-celah sempit yang tersisa.

---

## Pertanyaan 2 — Perbedaan PRM, Dijkstra, A\*, dan D\*

### Jawaban

| Aspek | PRM | Dijkstra | A\* | D\* |
|-------|-----|----------|-----|-----|
| **Kategori** | Sampling-based | Graph search | Informed search | Dynamic replanning |
| **Ruang Kerja** | Ruang kontinu | Graf diskret | Graf diskret | Graf diskret |
| **Heuristik** | Tidak | Tidak | Ya (jarak ke goal) | Ya (berbasis biaya) |
| **Lingkungan** | Statik (preprocessing) | Statik | Statik | Dinamis (obstacle berubah) |
| **Kelengkapan** | Probabilistically complete | Complete | Complete | Complete |
| **Optimalitas** | Tidak dijamin | Optimal | Optimal (heuristik admissible) | Optimal secara lokal |
| **Fase** | Preprocessing + Query | Satu fase | Satu fase | Satu fase + update |

**Penjelasan detail:**

- **PRM (Probabilistic Road Map):** Membangun **graf jalan (road map)** dari titik-titik sampel acak sebelum pencarian dilakukan. Sangat efisien untuk multiple query di lingkungan yang sama. Tidak bekerja langsung di grid, melainkan di ruang kontinu.

- **Dijkstra:** Algoritma pencarian graph yang menjamin lintasan optimal dengan memperluas node berdasarkan **biaya kumulatif minimum**. Tidak memiliki heuristik, sehingga mengeksplorasi semua arah secara merata — efisien tetapi tidak terarah.

- **A\* (A-Star):** Pengembangan Dijkstra dengan tambahan **fungsi heuristik h(n)** yang mengestimasi jarak ke goal. Menggabungkan biaya aktual `g(n)` dan estimasi `h(n)`, sehingga pencarian lebih terarah dan umumnya lebih cepat dari Dijkstra.

- **D\* (Dynamic A\*):** Dirancang untuk lingkungan **dinamis** di mana obstacle dapat muncul/menghilang saat robot bergerak. D\* dapat memperbarui lintasan secara efisien tanpa harus mengulang pencarian dari awal.

---

## Pertanyaan 3 — Langkah Utama PRM dan Pembangunan Graf

### Jawaban

Algoritma PRM terdiri dari dua fase utama:

### Fase 1: Preprocessing — Membangun Road Map

**Langkah 1 — Sampling (Pengambilan Sampel)**
```
- Bangkitkan N titik sampel secara acak (uniform random) 
  dalam batas ruang kerja (workspace).
- Uji setiap titik: apakah berada di ruang bebas hambatan?
- Titik yang valid (tidak bertabrakan) disimpan sebagai node.
- Implementasi dalam kode: fungsi sample_points()
```

**Langkah 2 — Connection (Pembangunan Koneksi/Graf)**
```
- Untuk setiap node, cari K tetangga terdekat menggunakan KD-Tree.
- Uji setiap calon koneksi: apakah lintasan lurus antara dua node
  bebas dari tabrakan? (fungsi is_collision())
- Jika bebas tabrakan DAN panjang edge ≤ MAX_EDGE_LEN:
  → tambahkan edge ke dalam road map.
- Setiap node memiliki maksimum N_KNN = 10 koneksi.
- Implementasi dalam kode: fungsi generate_road_map()
```

### Cara PRM Membangun Graf Representasi

```
Titik-titik sampel  →  Node dalam graf
Koneksi valid       →  Edge dalam graf (berbobot = jarak Euclidean)

        s1──────s3
       /    \   |  \
     s2      s4────s5
      \      /
       s6──s7
```

Graf yang dibangun merepresentasikan **semua jalur yang layak** (feasible paths) di lingkungan. Robot tidak perlu jalur lurus langsung; ia dapat mengikuti jalur zig-zag melalui node-node sampel.

### Fase 2: Query — Mencari Lintasan

**Langkah 3 — Query**
```
- Tambahkan titik start dan goal sebagai node sementara ke dalam graf.
- Hubungkan ke node terdekat yang memiliki koneksi bebas tabrakan.
```

**Langkah 4 — Search (Dijkstra)**
```
- Jalankan algoritma Dijkstra pada road map untuk mencari 
  lintasan berbiaya minimum dari start ke goal.
```

**Langkah 5 — Path Extraction**
```
- Rekonstruksi lintasan dengan menelusuri parent_index 
  dari goal kembali ke start.
```

---

## Pertanyaan 4 — Pentingnya Validasi Koneksi dalam PRM

### Jawaban

### Mengapa Validasi Koneksi Penting?

Validasi koneksi adalah **inti keamanan** algoritma PRM. Tanpa validasi, robot akan merencanakan jalur yang menembus obstacle — sesuatu yang secara fisik mustahil dan berbahaya.

**Masalah yang dicegah oleh validasi:**
1. **Tabrakan langsung** — Robot menabrak obstacle jika berjalan lurus dari node A ke node B.
2. **Koneksi palsu** — Graf yang tidak divalidasi akan berisi edge-edge yang tidak dapat dilintasi secara fisik.
3. **Path tidak aman** — Lintasan final yang menggesek tepi obstacle bisa berbahaya untuk robot nyata.

### Bagaimana Algoritma Memastikan Koneksi Aman?

Fungsi `is_collision()` menggunakan teknik **ray casting (penelusuran sinar)** sepanjang calon edge:

```python
def is_collision(sx, sy, gx, gy, rr, obstacle_kd_tree):
    # 1. Tolak edge yang terlalu panjang
    if math.hypot(gx-sx, gy-sy) >= MAX_EDGE_LEN:
        return True

    # 2. Sampling sepanjang garis lurus (step = robot_radius)
    n_step = round(d / rr)
    for i in range(n_step):
        dist, _ = obstacle_kd_tree.query([x, y])
        if dist <= rr:
            return True  # ada tabrakan → tolak edge ini
        x += rr * cos(yaw)
        y += rr * sin(yaw)

    # 3. Cek titik akhir (goal node)
    dist, _ = obstacle_kd_tree.query([gx, gy])
    return dist <= rr
```

**Mekanisme keamanan bertingkat:**

| Cek | Tujuan |
|-----|--------|
| `d >= MAX_EDGE_LEN` | Hindari edge terlalu panjang (jarang akurat) |
| KD-Tree query per langkah | Deteksi obstacle di sepanjang jalur |
| `dist <= robot_radius` | Pastikan clearance minimal sesuai ukuran robot |
| Cek titik goal | Validasi titik akhir edge tidak di dalam obstacle |

**Mengapa pakai KD-Tree?**
KD-Tree memungkinkan pencarian tetangga terdekat dalam O(log n), jauh lebih efisien dari pencarian linear O(n). Karena validasi dilakukan untuk ribuan calon edge, efisiensi ini sangat krusial.

---

## Pertanyaan 5 — Simulasi PRM dalam Situasi Praktis dan Peningkatan Kualitas

### Jawaban

### Apa yang Dipelajari dari Hasil Simulasi?

**Dari animasi simulasi, kita dapat mengamati:**

1. **Fase sampling** — Titik-titik biru (`.b`) tersebar merata di seluruh ruang bebas hambatan. Kepadatan sampel mempengaruhi kualitas road map.

2. **Fase eksplorasi** — Tanda `xg` (hijau) menunjukkan node-node yang dikunjungi Dijkstra. Kita dapat melihat bagaimana pencarian menyebar dari start menuju goal.

3. **Lintasan akhir** — Garis merah (`-r`) menunjukkan lintasan terpendek yang ditemukan. Lintasan ini biasanya tidak halus karena terdiri dari segmen-segmen lurus antara titik sampel.

**Keterbatasan yang terlihat dari simulasi:**

| Masalah | Penyebab | Dampak |
|---------|----------|--------|
| Lintasan tidak halus | Jalur adalah poligon antar node | Robot harus berhenti di setiap node |
| Gagal melewati celah sempit | Sampel tidak cukup di area sempit | Perlu N_SAMPLE lebih besar |
| Variabilitas antar run | Sampling acak | Kualitas lintasan bervariasi |

### Cara Meningkatkan Efisiensi dan Kualitas Lintasan

**A. Peningkatan Efisiensi:**

| Teknik | Cara | Dampak |
|--------|------|--------|
| **Lazy PRM** | Tunda validasi edge hingga dibutuhkan | Query pertama lebih cepat |
| **Bidirectional PRM** | Bangun road map dari start DAN goal | Lebih cepat bertemu di tengah |
| **Gaussian Sampling** | Fokus sampling di dekat obstacle | Lebih banyak sampel di area kritis |
| **Obstacle-based sampling** | Tambah sampel di sekitar obstacle boundary | Meningkatkan kelolosan di celah sempit |

**B. Peningkatan Kualitas Lintasan:**

| Teknik | Cara | Dampak |
|--------|------|--------|
| **Path Smoothing** | Kurangi waypoint yang tidak perlu (shortcutting) | Lintasan lebih pendek & halus |
| **Spline Interpolation** | Hubungkan waypoint dengan kurva Bezier/B-spline | Gerakan robot lebih mulus |
| **Increase N_SAMPLE** | Tambah jumlah titik sampel | Lebih banyak opsi jalur tersedia |
| **Adaptive Sampling** | Fokus sampel di area yang sulit | Lebih efisien daripada uniform |
| **Post-processing** | Jalankan local planner antar waypoint | Eliminasi sudut tajam |

**C. Relevansi Praktis:**

PRM sangat berguna untuk:
- Robot manipulator dengan banyak derajat kebebasan (high-DOF)
- Lingkungan yang tidak berubah (warehouse, gudang otomatis)
- Skenario multi-query (banyak permintaan lintasan di lingkungan yang sama)

Batasan PRM:
- Tidak cocok untuk lingkungan dinamis (gunakan D* atau RRT*)
- Memerlukan waktu preprocessing yang signifikan
- Kualitas bergantung pada distribusi sampling

---

---

<a id="english"></a>
# 🇬🇧 ENGLISH

---

## Question 1 — Additional Obstacles

> Add extra obstacles to the PRM program

### Answer

Two extra obstacles were added to the `main()` function in `probabilistic_road_map_extra_obstacle.py`:

```python
# Extra obstacles
for i in range(0, 21):
    ox.append(i)
    oy.append(30)      # Horizontal wall at y=30, x=0 to x=20

for i in range(-10, 11):
    ox.append(i)
    oy.append(10)      # Horizontal wall at y=10, x=-10 to x=10
```

**Extra obstacle description:**

| Obstacle | Position | Effect |
|----------|----------|--------|
| Upper horizontal wall | `y=30`, `x=0..20` | Blocks the mid-left area, forcing the robot to navigate around |
| Lower horizontal wall | `y=10`, `x=-10..10` | Narrows the area near start `(-5, -5)` |

Both obstacles increase the environment complexity, requiring the PRM algorithm to find a more creative path through the remaining narrow gaps.

---

## Question 2 — Differences between PRM, Dijkstra, A\*, and D\*

### Answer

| Aspect | PRM | Dijkstra | A\* | D\* |
|--------|-----|----------|-----|-----|
| **Category** | Sampling-based | Graph search | Informed search | Dynamic replanning |
| **Workspace** | Continuous space | Discrete graph | Discrete graph | Discrete graph |
| **Heuristic** | No | No | Yes (distance to goal) | Yes (cost-based) |
| **Environment** | Static (preprocessing) | Static | Static | Dynamic (changing obstacles) |
| **Completeness** | Probabilistically complete | Complete | Complete | Complete |
| **Optimality** | Not guaranteed | Optimal | Optimal (admissible heuristic) | Locally optimal |
| **Phases** | Preprocessing + Query | Single phase | Single phase | Single phase + update |

**Detailed explanations:**

- **PRM (Probabilistic Road Map):** Builds a **road map graph** from randomly sampled points before any search is performed. Very efficient for multiple queries in the same environment. Works in continuous space rather than on a grid.

- **Dijkstra:** A graph search algorithm that guarantees an optimal path by expanding nodes in order of **minimum cumulative cost**. Has no heuristic, so it explores all directions uniformly — complete but undirected.

- **A\* (A-Star):** An extension of Dijkstra with an added **heuristic function h(n)** that estimates the remaining distance to the goal. Combines actual cost `g(n)` and estimate `h(n)`, making the search more directed and generally faster than Dijkstra.

- **D\* (Dynamic A\*):** Designed for **dynamic environments** where obstacles can appear or disappear while the robot is moving. D\* can efficiently update the path without restarting the search from scratch.

---

## Question 3 — Main Steps of PRM and Road Map Construction

### Answer

The PRM algorithm consists of two main phases:

### Phase 1: Preprocessing — Building the Road Map

**Step 1 — Sampling**
```
- Generate N sample points uniformly at random within workspace bounds.
- Test each point: is it in the collision-free configuration space?
- Valid points (no collision) are stored as nodes.
- Code implementation: sample_points() function
```

**Step 2 — Connection (Graph Construction)**
```
- For each node, find K nearest neighbours using a KD-Tree.
- Test each candidate connection: is the straight-line path between 
  two nodes collision-free? (is_collision() function)
- If collision-free AND edge length ≤ MAX_EDGE_LEN:
  → add the edge to the road map.
- Each node has at most N_KNN = 10 connections.
- Code implementation: generate_road_map() function
```

### How PRM Builds the Graph Representation

```
Sample points  →  Nodes in the graph
Valid edges    →  Weighted edges (weight = Euclidean distance)

         s1──────s3
        /    \   |  \
      s2      s4────s5
       \      /
        s6──s7
```

The constructed graph represents **all feasible paths** in the environment. The robot does not need a direct straight-line path; it follows waypoints through the sampled nodes.

### Phase 2: Query — Finding a Path

**Step 3 — Query**
```
- Add start and goal as temporary nodes to the graph.
- Connect them to the nearest nodes with collision-free edges.
```

**Step 4 — Search (Dijkstra)**
```
- Run Dijkstra's algorithm on the road map to find the 
  minimum-cost path from start to goal.
```

**Step 5 — Path Extraction**
```
- Reconstruct the path by tracing back parent_index 
  from the goal node to the start node.
```

---

## Question 4 — Importance of Connection Validation in PRM

### Answer

### Why Is Connection Validation Important?

Connection validation is the **safety core** of the PRM algorithm. Without it, the robot would plan paths that pass through obstacles — physically impossible and dangerous.

**Problems prevented by validation:**
1. **Direct collision** — The robot would crash into an obstacle if it travels straight from node A to node B.
2. **Invalid edges** — An unvalidated graph contains edges that cannot be physically traversed.
3. **Unsafe paths** — A path that grazes obstacle edges could be dangerous for a real robot.

### How Does the Algorithm Ensure Safe Connections?

The `is_collision()` function uses **ray casting** along the candidate edge:

```python
def is_collision(sx, sy, gx, gy, rr, obstacle_kd_tree):
    # 1. Reject edges that are too long
    if math.hypot(gx-sx, gy-sy) >= MAX_EDGE_LEN:
        return True

    # 2. Sample along the straight line (step = robot_radius)
    n_step = round(d / rr)
    for i in range(n_step):
        dist, _ = obstacle_kd_tree.query([x, y])
        if dist <= rr:
            return True  # collision detected → reject this edge
        x += rr * cos(yaw)
        y += rr * sin(yaw)

    # 3. Check the final endpoint (goal node)
    dist, _ = obstacle_kd_tree.query([gx, gy])
    return dist <= rr
```

**Layered safety mechanisms:**

| Check | Purpose |
|-------|---------|
| `d >= MAX_EDGE_LEN` | Reject excessively long edges (low accuracy) |
| KD-Tree query per step | Detect obstacles along the entire path |
| `dist <= robot_radius` | Ensure minimum clearance equal to robot size |
| Goal point check | Validate that the edge endpoint is not inside an obstacle |

**Why use a KD-Tree?**
A KD-Tree enables nearest-neighbour search in O(log n), far more efficient than linear search O(n). Since validation is performed for thousands of candidate edges, this efficiency is critical.

---

## Question 5 — PRM Simulation Results in Practical Situations and Improvement Methods

### Answer

### What Can We Learn from Simulation Results?

**From the simulation animation, we can observe:**

1. **Sampling phase** — Blue dots (`.b`) are distributed across the entire collision-free space. Sample density directly affects road map quality.

2. **Exploration phase** — Green `xg` markers show the nodes visited by Dijkstra. We can see how the search expands from start toward the goal.

3. **Final path** — The red line (`-r`) shows the shortest path found. The path appears jagged because it consists of straight segments between sampled points.

**Limitations visible from simulation:**

| Problem | Cause | Impact |
|---------|-------|--------|
| Non-smooth path | Path is a polygon between nodes | Robot must turn sharply at each node |
| Failure in narrow passages | Insufficient samples in narrow areas | Requires larger N_SAMPLE |
| Run-to-run variability | Random sampling | Path quality varies between runs |

### How to Improve Efficiency and Path Quality

**A. Efficiency Improvements:**

| Technique | How | Impact |
|-----------|-----|--------|
| **Lazy PRM** | Delay edge validation until needed | Faster first query |
| **Bidirectional PRM** | Build road map from both start AND goal | Meet in the middle faster |
| **Gaussian Sampling** | Focus sampling near obstacles | More samples in critical areas |
| **Obstacle-based sampling** | Add samples near obstacle boundaries | Better passage through narrow gaps |

**B. Path Quality Improvements:**

| Technique | How | Impact |
|-----------|-----|--------|
| **Path Smoothing** | Remove unnecessary waypoints (shortcutting) | Shorter and smoother path |
| **Spline Interpolation** | Connect waypoints with Bezier/B-spline curves | Smoother robot motion |
| **Increase N_SAMPLE** | Add more sample points | More path options available |
| **Adaptive Sampling** | Focus samples in difficult areas | More efficient than uniform |
| **Post-processing** | Run local planner between waypoints | Eliminate sharp turns |

**C. Practical Relevance:**

PRM is well-suited for:
- High-DOF robot manipulators (many degrees of freedom)
- Static environments (warehouses, automated facilities)
- Multi-query scenarios (many path requests in the same environment)

PRM limitations:
- Not suitable for dynamic environments (use D\* or RRT\* instead)
- Requires significant preprocessing time
- Quality depends on sampling distribution
