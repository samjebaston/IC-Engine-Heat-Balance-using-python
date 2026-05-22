print("Given parameters:")
print()
print("Circumference of the brake drum in mm, C=900mm")
C=900
print("Drum diameter in mm,d=300mm")
d=300
print("Thickness of belt in mm,t=15mm")
t=15
print("Effective radius,Re")
Re=((d/2)+t)
print("Specific gravity of fuel,S=0.86")
s=0.868
print("Calorific value of fuel in kJ/kg,cv=43626")
cv=43626
print("Specific heat of water in kJ/kg degree Celsius,Cw=4.186")
Cw=4.186
print("specific heat of exhaust gas in kJ/kg-K degree Celsius,Cfg=1.006")
Cfg=1.006
print("Density of water in kg/m3,Pw=1000")
Pw=1000
print("Density of air in kg/m3,Pa=1.293")
Pa=1.293
print("coefficient of discharge of orifice,Cd=0.65")
Cd=0.65

print()
print("Enter the readings taken from the experiment:")
print()

# Input variables
W=int(input("Load(kg):"))
N=int(input("Speed(rpm):"))
T=float(input("Time for 10ml of fuel consumption in seconds:"))
T1=int(input("Ambient temperature in degree Celsius:"))
T2=int(input("Engine water temperature inlet in degree Celsius:"))
T6=int(input("Engine water temperature outlet in degree Celsius:"))
T4=int(input("Exhaust gas temperature in degree Celsius:"))
h1=float(input("Height of the orifice in cm:"))
h2=float(input("Height of the water column in cm:"))

print()
#calculating the torrque T
Tor=((W*Re*9.81)/1000)
print("Torque in Nm, T=",Tor)

#calculating Brake power 
BP=((2*3.14*N*Tor)/(60*1000))
print("Brake power in kW, BP=",BP)

#calculating the Total fuel consumption
TFC=((10*s*3600)/(T*1000))
print("Total fuel consumption in kg/hr, TFC=",TFC)

mf=TFC
#mass of cooling water circulated in kg/s through the cooling jacket 
mw=68 
#calculating the heat energy available from the burnt fuel 
Qs=mf*cv 
print("Heat energy supplied in kJ/hr, Qs=",Qs)

#Heat enery equivalent to output BP 
Qb=(BP*3600) 
print("Heat energy equivalent to output in kJ/hr, Qb=",Qb) 

#Heat energy lost to engine cooling water 
Qw=(mw*Cw*(T6-T2)) 
print("Heat energy lost to engine cooling water in kJ/hr, Qw=",Qw) 
import math
#calculation of area of orifice 
Ao=((3.14/4)*((0.015)**2)) 
print("Area of orifice in m2, Ao=",Ao) 

#calculation of height of water column in cm
hw=((h1-h2)/100) 
print("Height of water column in m, hw=",hw) 

#mass of air consumed in kg/s 
mair=(Cd*Ao*Pa*((2*9.81*(Pw/Pa)*hw)**0.5)*3600)
print("Mass of air consumed in kg/hr, mair=",mair) 

mfg=(mf+mair) 

#Heat energy carried away by exhaust gases 
Qeg=(mfg*Cfg*(T4-T2))  
print("Heat energy carried away by exhaust gases in kJ/hr, Qeg=",Qeg)  

#unaccounted heat energy losses  
QunAc=(Qs-(Qb+Qw+Qeg)) 
print("Unaccounted heat energy losses in kJ/hr, Qun=",QunAc) 

print()
print("result in table format:")
print()

from tabulate import tabulate 
Rowsandcolumns = [
    ("Torque (N·m)",                    Tor),
    ("Brake power (kW)",               BP),
    ("Total fuel consumption (kg/h)",  TFC),
    ("Heat supplied Qs (kJ/h)",        Qs),
    ("Heat equivalent to BP Qb (kJ/h)",Qb),
    ("Cooling‑water loss Qw (kJ/h)",   Qw),
    ("Exhaust‑gas loss Qeg (kJ/h)",    Qeg),
    ("Unaccounted losses Qun (kJ/h)",  QunAc),
]

print(tabulate(Rowsandcolumns, headers=["Parameter", "Value"], tablefmt="grid")) 

percentage = lambda value, total: (value / total) * 100

# heat analysis
heat_analysis = [
    ("Heat Supplied (Qs)", Qs, percentage(Qs, Qs)),
    ("Brake Power (Qb)", Qb, percentage(Qb, Qs)),
    ("Cooling Water (Qw)", Qw, percentage(Qw, Qs)),
    ("Exhaust Gases (Qeg)", Qeg, percentage(Qeg, Qs)),
    ("Unaccounted Heat (QunAc)", QunAc, percentage(QunAc, Qs))
]
print(tabulate(heat_analysis, headers=["Heat Analysis", "Value (kJ/h)", "Percentage (%)"], tablefmt="grid"))