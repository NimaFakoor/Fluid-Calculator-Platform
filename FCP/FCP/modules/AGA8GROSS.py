import math
import numpy as np

RGross = 8.31451
NcGross = 21
MaxFlds = 21 # همان NcGross در نظر گرفته شده
epsilon = 1e-15
mN2, mCO2, dPdDsave = 0.0, 0.0, 0.0

xHN  = [0.0] * (MaxFlds + 1)
MMiGross = [0.0] * (MaxFlds + 1)

b0 = [[0.0 for _ in range(4)] for _ in range(4)]
b1 = [[0.0 for _ in range(4)] for _ in range(4)]
b2 = [[0.0 for _ in range(4)] for _ in range(4)]
bCHx = [[0.0 for _ in range(3)] for _ in range(3)]
cCHx = [[0.0 for _ in range(3)] for _ in range(3)]

c0 = [[[0.0 for _ in range(4)] for _ in range(4)] for _ in range(4)]
c1 = [[[0.0 for _ in range(4)] for _ in range(4)] for _ in range(4)]
c2 = [[[0.0 for _ in range(4)] for _ in range(4)] for _ in range(4)]

# Flag to ensure SetupGross is called once
_setup_gross_called = False

def SetupGross():
    """
    Initialize all the constants and parameters in the GROSS model.
    This routine must be called once before any other routine.
    """
    global RGross, mN2, mCO2, _setup_gross_called
    if _setup_gross_called:
        return

    RGross = 8.31451

    # Molar masses (g/mol).  These are the same as those in the DETAIL method.
    MMiGross[1] = 16.043    # Methane
    MMiGross[2] = 28.0135   # Nitrogen
    MMiGross[3] = 44.01     # Carbon dioxide
    MMiGross[4] = 30.07     # Ethane
    MMiGross[5] = 44.097    # Propane
    MMiGross[6] = 58.123    # Isobutane
    MMiGross[7] = 58.123    # n-Butane
    MMiGross[8] = 72.15     # Isopentane
    MMiGross[9] = 72.15     # n-Pentane
    MMiGross[10] = 86.177   # Hexane
    MMiGross[11] = 100.204  # Heptane
    MMiGross[12] = 114.231  # Octane
    MMiGross[13] = 128.258  # Nonane
    MMiGross[14] = 142.285  # Decane
    MMiGross[15] = 2.0159   # Hydrogen
    MMiGross[16] = 31.9988  # Oxygen
    MMiGross[17] = 28.01    # Carbon monoxide
    MMiGross[18] = 18.0153  # Water
    MMiGross[19] = 34.082   # Hydrogen sulfide
    MMiGross[20] = 4.0026   # Helium
    MMiGross[21] = 39.948   # Argon

    # b_ij
    b0[2][2] = -0.1446;           b1[2][2] = 0.00074091;         b2[2][2] = -0.00000091195
    b0[2][3] = -0.339693;         b1[2][3] = 0.00161176;         b2[2][3] = -0.00000204429
    b0[3][2] = b0[2][3];          b1[3][2] = b1[2][3];          b2[3][2] = b2[2][3] # Symmetrize
    b0[3][3] = -0.86834;          b1[3][3] = 0.0040376;          b2[3][3] = -0.0000051657
    
    # c_ijk
    c0[2][2][2] = 0.0078498;      c1[2][2][2] = -0.000039895;    c2[2][2][2] = 0.000000061187
    c0[2][2][3] = 0.00552066;     c1[2][2][3] = -0.0000168609;   c2[2][2][3] = 0.0000000157169
    c0[2][3][2] = c0[2][2][3];    c1[2][3][2] = c1[2][2][3];    c2[2][3][2] = c2[2][2][3] # Symmetrize
    c0[3][2][2] = c0[2][2][3];    c1[3][2][2] = c1[2][2][3];    c2[3][2][2] = c2[2][2][3] # Symmetrize

    c0[2][3][3] = 0.00358783;     c1[2][3][3] = 0.00000806674;   c2[2][3][3] = -0.0000000325798
    c0[3][2][3] = c0[2][3][3];    c1[3][2][3] = c1[2][3][3];    c2[3][2][3] = c2[2][3][3] # Symmetrize
    c0[3][3][2] = c0[2][3][3];    c1[3][3][2] = c1[2][3][3];    c2[3][3][2] = c2[2][3][3] # Symmetrize
    
    c0[3][3][3] = 0.0020513;      c1[3][3][3] = 0.000034888;     c2[3][3][3] = -0.000000083703
    bCHx[0][0] = -0.425468;       bCHx[1][0] = 0.002865;         bCHx[2][0] = -0.00000462073
    bCHx[0][1] = 0.000877118;     bCHx[1][1] = -0.00000556281;   bCHx[2][1] = 0.0000000088151
    bCHx[0][2] = -0.000000824747; bCHx[1][2] = 0.00000000431436; bCHx[2][2] = -6.08319E-12
    
    cCHx[0][0] = -0.302488;       cCHx[1][0] = 0.00195861;       cCHx[2][0] = -0.00000316302
    cCHx[0][1] = 0.000646422;     cCHx[1][1] = -0.00000422876;   cCHx[2][1] = 0.00000000688157
    cCHx[0][2] = -0.000000332805; cCHx[1][2] = 0.0000000022316;  cCHx[2][2] = -3.67713E-12

    # Heating values from AGA-5, 2009 at 25 C (kJ/mol)
    xHN[1] = 890.63      # Methane
    xHN[2] = 0.0         # Nitrogen
    xHN[3] = 0.0         # Carbon dioxide
    xHN[4] = 1560.69     # Ethane
    xHN[5] = 2219.17     # Propane
    xHN[6] = 2868.2      # Isobutane
    xHN[7] = 2877.4      # n-Butane
    xHN[8] = 3528.83     # Isopentane
    xHN[9] = 3535.77     # n-Pentane
    xHN[10] = 4194.95    # Hexane
    xHN[11] = 4853.43    # Heptane
    xHN[12] = 5511.8     # Octane
    xHN[13] = 6171.15    # Nonane
    xHN[14] = 6829.77    # Decane
    xHN[15] = 285.83     # Hydrogen
    xHN[16] = 0.0        # Oxygen
    xHN[17] = 282.98     # Carbon monoxide
    xHN[18] = 44.016     # Water
    xHN[19] = 562.01     # Hydrogen sulfide
    xHN[20] = 0.0        # Helium
    xHN[21] = 0.0        # Argon

    mN2 = MMiGross[2]
    mCO2 = MMiGross[3]
    _setup_gross_called = True

def Bmix(T, xGrs, HCH):

    bCH = np.zeros(3)
    cCH = np.zeros(3)
    BB = np.zeros((4, 4))
    CC = np.zeros((4, 4, 4))
    onethrd = 1.0 / 3.0

    ierr = 0
    herr = ""
    B = 0
    C = 0

    # Temperature dependent Bi and Ci values for obtaining B(CH-CH) and C(CH-CH-CH)
    for i in range(3):
        bCH[i] = bCHx[0][i] + bCHx[1][i] * T + bCHx[2][i] * (T ** 2)
        cCH[i] = cCHx[0][i] + cCHx[1][i] * T + cCHx[2][i] * (T ** 2)
  
    # Bij and Cijk values for nitrogen and CO2
    for i in range(2, 4):
        for j in range(i, 4):
            BB[i][j] = b0[i][j] + b1[i][j] * T + b2[i][j] * (T ** 2)
            for k in range(j, 4):
                CC[i][j][k] = c0[i][j][k] + c1[i][j][k] * T + c2[i][j][k] * (T ** 2)
  
    # Bij values for use in calculating Bmix
    BB[1][1] = bCH[0] + bCH[1] * HCH + bCH[2] * (HCH ** 2)  # B(CH-CH) for the equivalent hydrocarbon
    BB[1][2] = (0.72 + 0.00001875 * (320 - T) ** 2) * (BB[1][1] + BB[2][2]) / 2.0  # B(CH-N2)
  
    if BB[1][1] * BB[3][3] < 0:
        ierr = 4
        herr = "Invalid input in Bmix routine"
        return B, C, ierr, herr
    BB[1][3] = -0.865 * np.sqrt(BB[1][1] * BB[3][3])  # B(CH-CO2)

    # Cijk values for use in calculating Cmix
    CC[1][1][1] = cCH[0] + cCH[1] * HCH + cCH[2] * (HCH ** 2)  # C(CH-CH-CH) for the equivalent hydrocarbon
    if CC[1][1][1] < 0 or CC[3][3][3] < 0:
        ierr = 5
        herr = "Invalid input in Bmix routine"
        return B, C, ierr, herr
    CC[1][1][2] = (0.92 + 0.0013 * (T - 270)) * (CC[1][1][1] ** 2 * CC[2][2][2]) ** onethrd  # C(CH-CH-N2)
    CC[1][2][2] = (0.92 + 0.0013 * (T - 270)) * (CC[2][2][2] ** 2 * CC[1][1][1]) ** onethrd  # C(CH-N2-N2)
    CC[1][1][3] = 0.92 * (CC[1][1][1] ** 2 * CC[3][3][3]) ** onethrd  # C(CH-CH-CO2)
    CC[1][3][3] = 0.92 * (CC[3][3][3] ** 2 * CC[1][1][1]) ** onethrd  # C(CH-CO2-CO2)
    CC[1][2][3] = 1.1 * (CC[1][1][1] * CC[2][2][2] * CC[3][3][3]) ** onethrd  # C(CH-N2-CO2)

    # Calculate Bmix and Cmix
    for i in range(1, 4):
        for j in range(i, 4):
            if i == j:
                B += BB[i][i] * (xGrs[i] ** 2)
            else:
                B += 2 * BB[i][j] * xGrs[i] * xGrs[j]
            for k in range(j, 4):
                if i == j and j == k:
                    C += CC[i][i][i] * (xGrs[i] ** 3)
                elif i != j and j != k and i != k:
                    C += 6 * CC[i][j][k] * xGrs[i] * xGrs[j] * xGrs[k]
                else:
                    C += 3 * CC[i][j][k] * xGrs[i] * xGrs[j] * xGrs[k]

    return B, C, ierr, herr
    
def PressureGross(T, D, xGrs, HCH):

    global dPdDsave
    # Initialize variables
    B = 1e30
    C = 1e30
    Z = 1
    P = D * RGross * T
    ierr = 0
    herr = ""
    
    # Call Bmix function
    B, C, ierr, herr = Bmix(T, xGrs, HCH)
    if ierr > 0:
        return P, Z, ierr, herr
    
    Z = 1 + B * D + C * (D ** 2)
    P = D * RGross * T * Z
    dPdDsave = RGross * T * (1 + 2 * B * D + 3 * C * (D ** 2))
    
    if P < 0:
        ierr = -1
        herr = "Pressure is negative in the GROSS method."
    
    return P, Z, ierr, herr

def GrossMethod2(Th, Td, Pd, xGrs_input_N2_CO2, Gr, T1):
   
    ierr = 0
    herr = ""
    xGrs = [0.0] * 4 # Output xGrs
    Hv = 0.0; Mm = 0.0; HCH = 0.0; HN = 0.0 # Initialize
    Zref = 1.0
    if Gr < epsilon: ierr = 1; herr = "Invalid input for relative density"; return xGrs, Hv, Mm, HCH, HN, ierr, herr,Zref_m2

    xN2 = xGrs_input_N2_CO2[2]
    xCO2 = xGrs_input_N2_CO2[3]
    xCH = 1 - xN2 - xCO2
    
    xGrs[1] = xCH
    xGrs[2] = xN2
    xGrs[3] = xCO2

    if xCH < 0: # Check if xCH is valid
        ierr = 4 # Using a new error code
        herr = "Calculated xCH is negative in GrossMethod2, N2+CO2 > 1"
        return xGrs, Hv, Mm, HCH, HN, ierr, herr
    if abs(xCH) < epsilon and xCH != 0: # xCH is very small, effectively zero
        ierr = 5
        herr = "Calculated xCH is effectively zero in GrossMethod2"

    Z = 1.0
    G1 = -2.709328
    G2 = 0.021062199
    
    Bref = -0.12527 + 0.000591 * Td - 0.000000662 * (Td**2)
    if RGross == 0 or Td == 0:
        Zref = 1.0
        if ierr == 0: ierr = 100; herr = "Division by zero for Zref in GrossMethod2"
    else:
        Zref = (1 + Pd / RGross / Td * Bref) ## check fo FPV

    for _i in range(20):
        Zold = Z
        if Zref == 0:
            if ierr == 0: ierr = 101; herr = "Zref is zero in GrossMethod2"; break
            Mm = 0.0
        else:
            Mm = Gr * Z * 28.9625 / Zref
        
        if abs(xCH) < epsilon:
            if ierr == 0: ierr = 102; herr = "xCH is zero, cannot calculate MrCH in GrossMethod2"; break
            MrCH = 0.0
        else:
            MrCH = (Mm - xN2 * mN2 - xCO2 * mCO2) / xCH
            
        if abs(G2) < epsilon:
            if ierr == 0: ierr = 103; herr = "G2 is zero, cannot calculate HCH in GrossMethod2"; break
            HCH = 0.0
        else:
            HCH = (MrCH - G1) / G2
            
        B, C_mix, ierr_bmix, herr_bmix = Bmix(Td, xGrs, HCH)


        if ierr_bmix > 0:
            ierr = ierr_bmix; herr = herr_bmix; break # Propagate error
            
        if RGross == 0 or Td == 0:
            if ierr == 0: ierr = 104; herr = "Division by zero for Z in GrossMethod2"; break
            Z = 1.0
        else:
            Z = 1 + B * Pd / RGross / Td
            
        if abs(Zold - Z) < 0.0000001:
            break
            
    HN = HCH * xCH
    denominator_Hv = Z * RGross * Td * (1 + 0.0001027 * (Th - 298.15))
    if abs(denominator_Hv) < epsilon :
        if ierr == 0: ierr = 105; herr = "Denominator for Hv is zero in GrossMethod2"
        Hv = 0.0 # Or some other error indicator
    else:
        Hv = HN * Pd / denominator_Hv

    Zref_m2 = float(Zref)

    return xGrs, Hv, Mm, HCH, HN, ierr, herr,Zref_m2

def DensityGross(T, P, xGrs, HCH):

    epsilon = 1e-10
    RGross = 8.314  # Example value for the gas constant in J/(mol*K)
    
    ierr = 0
    herr = ""
    if P < epsilon:
        D = 0
        return D, ierr, herr
    
    tolr = 1e-7
    D = P / RGross / T  # Ideal gas estimate
    plog = np.log(P)
    vlog = -np.log(D)
    
    for it in range(1, 21):
        if vlog < -7 or vlog > 100:
            ierr = 1
            herr = "Calculation failed to converge in GROSS method, ideal gas density returned."
            D = P / RGross / T
            return D, ierr, herr
        
        D = np.exp(-vlog)
        P2, Z = 0, 0  # Placeholder for PressureGross function output
        P2, Z,ierr, herr = PressureGross(T, D, xGrs, HCH)  # Assuming this function is defined elsewhere
        
        if ierr > 0:
            return D, ierr, herr
        
        if dPdDsave < epsilon or P2 < epsilon:
            vlog += 0.1
        else:
            dpdlv = -D * dPdDsave  # d(p)/d[log(v)]
            vdiff = (np.log(P2) - plog) * P2 / dpdlv
            vlog = vlog - vdiff
            if abs(vdiff) < tolr:
                if P2 < 0:
                    ierr = 10
                    herr = "Calculation failed to converge in the GROSS method, ideal gas density returned."
                    D = P / RGross / T
                    return D, ierr, herr
                # Iteration converged
                D = np.exp(-vlog)
                return D, ierr, herr
    
    ierr = 10
    herr = "Calculation failed to converge in the GROSS method, ideal gas density returned."
    D = P / RGross / T
    return D, ierr, herr

def main_gross(pressure,temperature, gr,x19,x21):
    SetupGross()
    P1=pressure
    T1=temperature
    Td = 273.15
    Th = 298.15
    Pd = 101.325 
    x = [0, 0, x19, x21]
    xGrs_m2_input = [0.0, 0.0, x[2], x[3]] # Placeholder, xCH (to be calculated), N2, CO2
    Gr_calc = gr
    xGrs_m2, Hv2_calc, mm_m2, HCH_m2, HN_m2, ierr_m2, herr_m2,Zref = GrossMethod2(Th, Td, Pd, xGrs_m2_input, Gr_calc,T1) #xGrs_m2 in/outpout
    D, ierr, herr = DensityGross(T1, P1, xGrs_m2, HCH_m2)
    P, Z, ierr, herr = PressureGross(T1, D, xGrs_m2, HCH_m2)
    Dm = D * mm_m2
    data = {
        "Molar density [mol/l]" : D,
        "Hv2_calc" : Hv2_calc,
        "mm_m2" : mm_m2,
        "HCH_m2" : HCH_m2,
        "HN_m2" : HN_m2,
        "Dm" : Dm,
        "Z" : Z
    }
    return data