import numpy as np
import csaps
import matplotlib.pyplot as plt

x_meses = np.array([0, 0.5, 1, 2, 3, 6, 12])
y_cd4 = np.array([600, 30, 45, 30, 50, 10, 20])
y_cd8 = np.array([280, 60, 90, 80, 90, 60, 50])


x = np.linspace(0, 12, 120)

smooth_val = 0.9
y_cd4_smooth = csaps.csaps(x_meses, y_cd4, x, smooth=smooth_val)
y_cd8_smooth = csaps.csaps(x_meses, y_cd8, x, smooth=smooth_val)

plt.plot(x_meses, y_cd4, 'ro', label='CD4+ Original')
plt.plot(x, y_cd4_smooth, 'r-', alpha=0.7, label='CD4+ CSAPS')

# Plot CD8+
plt.plot(x_meses, y_cd8, 'bs', label='CD8+ Original')
plt.plot(x, y_cd8_smooth, 'b-', alpha=0.7, label='CD8+ CSAPS')

plt.title('Células T CD4+ e CD8+ - Tratamento com Fingolimode')
plt.xlabel('Tempo (Meses)')
plt.ylabel('Contagem de Células')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()