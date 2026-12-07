import numpy as np

# Siapkan tempat duduk untuk 3 nilai siswa (awal: [0., 0., 0.])
nilai_siswa = np.zeros(3,dtype=int)

print("zeroes",nilai_siswa)
# Masukkan nilai siswa berdasarkan nomor urut (indeks)
nilai_siswa[0] = 85.0 # Siswa 1
nilai_siswa[1] = 90.0 # Siswa 2
nilai_siswa[2] = 78.5 # Siswa 3

print("Daftar Nilai Akhir:", nilai_siswa)
print("cek",nilai_siswa.shape)