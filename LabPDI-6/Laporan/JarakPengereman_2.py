# JarakPengereman_2.py
import sys

g = 9.8        #m/s^2
list_v = []    #membuat list kosong untuk nilai v yang akan diinput
list_mu = []   #membuat list kosong untuk nilai mu yang akan diinput
list_d = []    #membuat list kosong untuk nilai d

try : 
    cari = int(sys.argv[1])    #input dari user untuk banyaknya jarak pengereman yang ingin dicari
    #menggunakan perulangan untuk menginput nilai v0 dan mu, juga mencari nilai d dari input yang diberikan
    for i in range(cari):
        v0 = float(sys.argv[2*i + 2])              #input v0
        v0_konversi = v0 * 1000 / 3600             #konversi v0 km/jam ------> m/s
        mu = float(sys.argv[2*i + 3])              #input mu
        d = 1/2 * ((v0_konversi ** 2) / (mu * g))  #mencari nilai d
        list_v.append(v0_konversi) 
        list_mu.append(mu)
        list_d.append(d)
except ValueError:
    print("Masukan input yang benar!!!")
except ZeroDivisionError:
    print("Nilai μ tidak boleh 0")
except IndexError:
    print("Input belum lengkap")
    
for i in range(len(list_v)):
    print("Dengan v0 = %g m/s dan μ = %g, maka d = %g m" %(list_v[i], list_mu[i], list_d[i]))