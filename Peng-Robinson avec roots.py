import numpy as np
# Les données (Composant;Ammonia): 
T = 313.15         # K
R = 8.314         # J/mol/K
P = 7*10**5         # Pa
Pc = 1.1353*10**7   # Pa
Tc = 405.4     # K
w = 0.256      # facteur d'acentricité
Tr = T / Tc     # Température réduite
ac = 0.45724 * (R**2 * Tc**2 / Pc)      
b = 0.07780 * (R * Tc / Pc)           
k = 0.37464 + 1.54226*w - 0.26992*w**2            
alpha = (1 + k*(1 - np.sqrt(Tr)))**2       
at = ac * alpha         
# Paramètres de Peng-Robinson:
A = P              
B = P*b - R*T
C = at - (3*P*b**2) - (2*R*T*b)
D = (P*b**3) + (R*T*b**2) - (at*b)
#Les racines:
coefficients = [A, B, C, D]
Racines=np.roots(coefficients)
print(Racines)
