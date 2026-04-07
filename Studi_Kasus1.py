import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# DEFINE UNIVERSES (SEMESTA PEMBICARAAN)
terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 1), 'profit')
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

# MEMBERSHIP FUNCTIONS
# TERJUAL
terjual['rendah']  = fuzz.trapmf(terjual.universe, [0, 0, 20, 40])
terjual['sedang']  = fuzz.trimf(terjual.universe, [30, 50, 70])
terjual['tinggi']  = fuzz.trapmf(terjual.universe, [60, 80, 100, 100])

# PERMINTAAN
permintaan['rendah']  = fuzz.trapmf(permintaan.universe, [0, 0, 50, 100])
permintaan['sedang']  = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi']  = fuzz.trapmf(permintaan.universe, [200, 250, 300, 300])

# HARGA
harga['murah']   = fuzz.trapmf(harga.universe, [0, 0, 20000, 40000])
harga['sedang']  = fuzz.trimf(harga.universe, [30000, 55000, 80000])
harga['mahal']   = fuzz.trapmf(harga.universe, [60000, 80000, 100000, 100000])

# PROFIT
profit['rendah'] = fuzz.trapmf(profit.universe, [0, 0, 1000000, 1500000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 2500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [1500000, 2500000, 4000000, 4000000])

# STOK
stok['sedang'] = fuzz.trapmf(stok.universe, [0, 100, 500, 900])
stok['banyak'] = fuzz.trapmf(stok.universe, [600, 800, 1000, 1000])

# FUZZY RULE
rule1 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# SIMULATION
sistem_stok = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
simulasi = ctrl.ControlSystemSimulation(sistem_stok)

simulasi.input['terjual'] = 80
simulasi.input['permintaan'] = 255
simulasi.input['harga'] = 25000
simulasi.input['profit'] = 3500000

simulasi.compute()
hasil_stok = simulasi.output['stok']
print(f"=== HASIL PERHITUNGAN ===")
print(f"Jumlah Stok Makanan Optimal : {hasil_stok:.2f} unit\n")

# VISUALISASI SEMUA GRAFIK 
plt.ion()
plt.rcParams['figure.figsize'] = (12, 8)

# Barang Terjual
terjual.view()
plt.title('Barang Terjual')

# Permintaan
permintaan.view()
plt.title('Permintaan')

# Harga
harga.view()
plt.title('Harga per Item')

# Profit
profit.view()
plt.title('Profit')

# Stok (MF)
stok.view()
plt.title('Stok Makanan')

# Hasil defuzzifikasi
stok.view(sim=simulasi)
plt.title('Hasil Stok Makanan')

# secara bersamaan 
plt.show(block=True)