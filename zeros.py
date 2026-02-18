import numpy

# 1. Membaca input dimensi (misal: 3 3 3)
# Mengubahnya menjadi list of integers
nums = list(map(int, input().split()))

# 2. Cetak array numpy.zeros dengan tipe data int
# Kita masukkan list 'nums' sebagai tuple dimensi
print(numpy.zeros(nums, dtype=int))

# 3. Cetak array numpy.ones dengan tipe data int
print(numpy.ones(nums, dtype=int))
