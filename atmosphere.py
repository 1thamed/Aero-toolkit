# International Standard Atmosphere (troposphere, 0-11 km)

def atmosphere(altitude_m):
    T0 = 288.15     # sea-level temperature (K)
    P0 = 101325     # sea-level pressure (Pa)
    L = 0.0065      # temperature drop per metre (K/m)
    R = 287.05      # gas constant for air (J/kg·K)

    T = T0 - L * altitude_m                # temperature falls as you climb
    P = P0 * (T / T0) ** 5.2559            # pressure falls too
    rho = P / (R * T)                      # air density from the ideal gas law
    return T, P, rho

if __name__ == "__main__":
    for h in [0, 1000, 5000, 10000]:
        T, P, rho = atmosphere(h)
        print(f"{h:>6} m | {T - 273.15:6.1f} °C | {P/1000:6.1f} kPa | {rho:.3f} kg/m³")
