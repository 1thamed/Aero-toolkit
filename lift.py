# Lift calculator: L = 0.5 * rho * v^2 * S * CL
import matplotlib.pyplot as plt
from atmosphere import atmosphere

def lift(rho, v, S, CL):
    return 0.5 * rho * v**2 * S * CL

S = 16.2      # wing area (m²), roughly a Cessna 172
CL = 0.5      # lift coefficient (cruise)

speeds = range(20, 81, 5)  # speeds from 20 to 80 m/s

for h in [0, 3000, 6000]:
    _, _, rho = atmosphere(h)
    lifts = [lift(rho, v, S, CL) / 1000 for v in speeds]  # in kN
    plt.plot(speeds, lifts, label=f"{h} m")

plt.xlabel("Airspeed (m/s)")
plt.ylabel("Lift (kN)")
plt.title("Lift vs airspeed at different altitudes")
plt.legend()
plt.grid(True)
plt.savefig("lift_plot.png")
print("Saved lift_plot.png")
