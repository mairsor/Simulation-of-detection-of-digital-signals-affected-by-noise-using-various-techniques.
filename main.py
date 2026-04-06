import numpy as np
import matplotlib.pyplot as plt
import math as m

N = 2000 #Número de muestras tomadas

bits = np.random.randint(0,2,N)

signal = 2*bits-1


plt.plot(np.random.randn(len(signal))*signal, color = 'green') #signal[:12]
plt.title("Señal BPSK")
plt.xlabel("N")
plt.ylabel("Bit")
#plt.xticks(np.arange(0,11,1))
#plt.yticks(np.arange(0, 2, 1))
#plt.xlim(0, 11)
#plt.ylim(-2, 2)
plt.grid()
plt.show()


def add_awgn(signal, snr_db):
    snr = 10**(snr_db/10) #Recordar, snr_db = 10log(snr)
    signal_power = np.mean(signal**2) #Potencia promedio de una señal discreta

    #Recordar: SNR = Pseñal/Pruido --> Pruido = Pseñal/SNR
    noise_power = signal_power/snr






