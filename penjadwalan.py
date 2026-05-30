import random

# Data Master
teachers = ['Guru A', 'Guru B', 'Guru C']
subjects = ['Matematika', 'Fisika', 'Kimia']
classes = ['Kelas 1', 'Kelas 2', 'Kelas 3']
timeslots = ['Senin P1', 'Senin P2', 'Selasa P1', 'Selasa P2']

# Jumlah sesi yang harus dijadwalkan (misal: 6 sesi)
NUM_SESSIONS = 6

# 1. Representasi Kromosom: Satu individu adalah satu paket JADWAL PENUH (kumpulan sesi)
def create_individual():
    chromosome = []
    for _ in range(NUM_SESSIONS):
        session = [
            random.choice(teachers),
            random.choice(subjects),
            random.choice(classes),
            random.choice(timeslots)
        ]
        chromosome.append(session)
    return chromosome

# 2. Fungsi Fitness: Menghitung jumlah konflik dalam satu paket jadwal
def fitness(individual):
    conflicts = 0
    # Cek setiap pasang sesi di dalam jadwal tersebut
    for i in range(len(individual)):
        for j in range(i + 1, len(individual)):
            waktu_sama = (individual[i][3] == individual[j][3])
            
            if waktu_sama:
                # Bentrok 1: Kelas yang sama di waktu yang sama
                if individual[i][2] == individual[j][2]:
                    conflicts += 1
                # Bentrok 2: Guru yang sama di waktu yang sama
                if individual[i][0] == individual[j][0]:
                    conflicts += 1
    return conflicts

# 3. Seleksi: Memilih 2 induk terbaik dari populasi saat ini
def selection(population):
    # Urutkan berdasarkan fitness terkecil (semakin sedikit bentrok, semakin bagus)
    sorted_population = sorted(population, key=lambda ind: fitness(ind))
    return sorted_population[0], sorted_population[1]

# 4. Crossover: Menggabungkan potongan jadwal dari dua induk
def crossover(parent1, parent2):
    crossover_point = random.randint(1, NUM_SESSIONS - 1)
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    return child1, child2

# 5. Mutasi: Mengubah detail acak pada salah satu sesi jadwal
def mutate(individual, mutation_rate=0.3):
    if random.random() < mutation_rate:
        # Pilih sesi mana yang mau dimutasi
        session_idx = random.randint(0, NUM_SESSIONS - 1)
        # Pilih bagian mana yang mau diubah (0: guru, 1: mapel, 2: kelas, 3: waktu)
        mutation_point = random.randint(0, 3)
        
        if mutation_point == 0:
            individual[session_idx][0] = random.choice(teachers)
        elif mutation_point == 1:
            individual[session_idx][1] = random.choice(subjects)
        elif mutation_point == 2:
            individual[session_idx][2] = random.choice(classes)
        else:
            individual[session_idx][3] = random.choice(timeslots)
    return individual

# 6. Alur Utama Algoritma Genetika
def genetic_algorithm():
    population_size = 20
    generations = 100
    
    # Inisialisasi populasi awal
    population = [create_individual() for _ in range(population_size)]
    
    best_overall_individual = None
    best_overall_fitness = float('inf')

    print("--- MEMULAI PROSES EVOLUSI ---")
    for generation in range(generations):
        new_population = []

        # Membuat generasi baru
        for _ in range(population_size // 2):
            parent1, parent2 = selection(population)
            child1, child2 = crossover(parent1, parent2)
            new_population.extend([mutate(child1), mutate(child2)])
        
        population = new_population
        
        # Cari individu terbaik di generasi ini
        current_best = min(population, key=lambda ind: fitness(ind))
        current_fitness = fitness(current_best)
        
        if current_fitness < best_overall_fitness:
            best_overall_fitness = current_fitness
            best_overall_individual = current_best
            
        print(f"Generasi {generation + 1}: Fitness Terbaik = {current_fitness}")
        
        # Berhenti jika sudah menemukan solusi tanpa bentrok (Fitness = 0)
        if best_overall_fitness == 0:
            print(f"\nSolusi optimal ditemukan pada generasi ke-{generation + 1}!")
            break

    # Cetak Hasil Akhir Jadwal
    print("\n================ JADWAL AKHIR TERBAIK ================")
    print(f"Total Bentrok (Fitness): {best_overall_fitness}\n")
    for idx, session in enumerate(best_overall_individual):
        print(f"Sesi {idx+1}: {session[2]} | {session[1]} | Diperiksa oleh: {session[0]} | Waktu: {session[3]}")
    print("======================================================")

# Jalankan fungsi utama
if __name__ == "__main__":
    genetic_algorithm()
