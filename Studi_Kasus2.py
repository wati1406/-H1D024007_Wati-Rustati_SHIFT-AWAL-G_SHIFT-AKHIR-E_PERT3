import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

informasi = ctrl.Antecedent(np.arange(0,101,1),'informasi')
persyaratan = ctrl.Antecedent(np.arange(0,101,1),'persyaratan')
petugas = ctrl.Antecedent(np.arange(0,101,1),'petugas')
sarpras = ctrl.Antecedent(np.arange(0,101,1),'sarpras')
pelayanan = ctrl.Consequent(np.arange(0, 401, 1), 'pelayanan')

# Kejelasan Informasi
informasi['tidak-memuaskan'] = fuzz.trapmf(informasi.universe, [0, 0, 60, 75])
informasi['cukup-memuaskan'] = fuzz.trimf(informasi.universe, [60, 75, 90])
informasi['memuaskan'] = fuzz.trapmf(informasi.universe, [75, 90, 100, 100])

# Kejelasan Persyaratan
persyaratan['tidak-memuaskan'] = fuzz.trapmf(persyaratan.universe, [0, 0, 60, 75])
persyaratan['cukup-memuaskan'] = fuzz.trimf(persyaratan.universe, [60, 75, 90])
persyaratan['memuaskan'] = fuzz.trapmf(persyaratan.universe, [75, 90, 100, 100])

# Kemampuan Petugas
petugas['tidak-memuaskan'] = fuzz.trapmf(petugas.universe, [0, 0, 60, 75])
petugas['cukup-memuaskan'] = fuzz.trimf(petugas.universe, [60, 75, 90])
petugas['memuaskan'] = fuzz.trapmf(petugas.universe, [75, 90, 100, 100])

# Ketersediaan Sarpras
sarpras['tidak-memuaskan'] = fuzz.trapmf(sarpras.universe, [0, 0, 60, 75])
sarpras['cukup-memuaskan'] = fuzz.trimf(sarpras.universe, [60, 75, 90])
sarpras['memuaskan'] = fuzz.trapmf(sarpras.universe, [75, 90, 100, 100])

# Kepuasan Pelayanan 
pelayanan['tidak-memuaskan'] = fuzz.trapmf(pelayanan.universe, [0, 0, 50, 75])
pelayanan['kurang-memuaskan'] = fuzz.trimf(pelayanan.universe, [50, 100, 150])
pelayanan['cukup-memuaskan'] = fuzz.trimf(pelayanan.universe, [100, 200, 275])
pelayanan['memuaskan'] = fuzz.trimf(pelayanan.universe, [250, 300, 350])
pelayanan['sangat-memuaskan'] = fuzz.trapmf(pelayanan.universe, [325, 350, 400, 400])

# RULE 
rule1 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['kurang-memuaskan'])
rule2 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule3 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['cukup-memuaskan'])
rule4 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule5 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule6 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['cukup-memuaskan'])
rule7 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule8 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule9 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])

rule10 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule11 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule12 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['cukup-memuaskan'])
rule13 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule14 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule15 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule16 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule17 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule18 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])

rule19 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule20 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule21 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule22 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule23 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule24 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule25 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule26 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule27 = ctrl.Rule(informasi['tidak-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])

rule28 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule29 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule30 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['cukup-memuaskan'])
rule31 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule32 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule33 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule34 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule35 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule36 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])

rule37 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule38 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule39 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule40 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule41 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule42 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule43 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule44 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule45 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])
rule46 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule47 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule48 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule49 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule50 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule51 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])
rule52 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule53 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['sangat-memuaskan'])
rule54 = ctrl.Rule(informasi['cukup-memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])

rule55 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule56 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['cukup-memuaskan'])
rule57 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule58 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule59 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule60 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule61 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule62 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule63 = ctrl.Rule(informasi['memuaskan'] & persyaratan['tidak-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])

rule64 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['cukup-memuaskan'])
rule65 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule66 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['memuaskan'])
rule67 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule68 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule69 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])
rule70 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule71 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['sangat-memuaskan'])
rule72 = ctrl.Rule(informasi['memuaskan'] & persyaratan['cukup-memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])

rule73 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule74 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['memuaskan'])
rule75 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['tidak-memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])
rule76 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['memuaskan'])
rule77 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['sangat-memuaskan'])
rule78 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['cukup-memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])
rule79 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['tidak-memuaskan'], pelayanan['sangat-memuaskan'])
rule80 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['cukup-memuaskan'], pelayanan['sangat-memuaskan'])
rule81 = ctrl.Rule(informasi['memuaskan'] & persyaratan['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], pelayanan['sangat-memuaskan'])

# Simulasi
kepuasan_pelayanan = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9,
    rule10, rule11, rule12, rule13, rule14, rule15, rule16, rule17, rule18,
    rule19, rule20, rule21, rule22, rule23, rule24, rule25, rule26, rule27,
    rule28, rule29, rule30, rule31, rule32, rule33, rule34, rule35, rule36,
    rule37, rule38, rule39, rule40, rule41, rule42, rule43, rule44, rule45,
    rule46, rule47, rule48, rule49, rule50, rule51, rule52, rule53, rule54,
    rule55, rule56, rule57, rule58, rule59, rule60, rule61, rule62, rule63,
    rule64, rule65, rule66, rule67, rule68, rule69, rule70, rule71, rule72,
    rule73, rule74, rule75, rule76, rule77, rule78, rule79, rule80, rule81
])
simulasi = ctrl.ControlSystemSimulation(kepuasan_pelayanan)

# Input Pengujian
simulasi.input['informasi'] = 80
simulasi.input['persyaratan'] = 60
simulasi.input['petugas'] = 50
simulasi.input['sarpras'] = 90

# Komputasi & Output
simulasi.compute()
print(f"Berapa kepuasan pelayanan: {simulasi.output['pelayanan']} unit")



# Input variables
informasi.view()
persyaratan.view()
petugas.view()
sarpras.view()

# Output variable + hasil simulasi
pelayanan.view(sim=simulasi)

plt.show()