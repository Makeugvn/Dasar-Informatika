#KonversiFkeC_2.py
import sys
print('''Konversi Suhu derF ke derC
--------------------------
''')
suhuF = float(sys.argv[1])
suhuC = 5/9 * (suhuF-32)
print("Suhu %g derF = %g derC" %(suhuF, suhuC))