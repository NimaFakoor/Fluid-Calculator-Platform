from .packages import *

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""ISO6976""" # https://www.unitrove.com/engineering/tools/gas/natural-gas-calorific-value
p0=101.325
def compression_factor(p,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21):
    sj = pd.read_csv('./FCP/modules/standards/ISO6976/Tables/table2.csv')
    p_sum = (x1*sj[t2][0])+(x2*sj[t2][1])+(x3*sj[t2][2])+(x4*sj[t2][3])+(x5*sj[t2][4])+(x6*sj[t2][5])+(x7*sj[t2][6])+(x8*sj[t2][7])+(x9*sj[t2][8])+(x10*sj[t2][9])+(x11*sj[t2][10])+(x12*sj[t2][11])+(x13*sj[t2][12])+(x14*sj[t2][13])+(x15*sj[t2][14])+(x16*sj[t2][15])+(x17*sj[t2][16])+(x18*sj[t2][17])+(x19*sj[t2][18])+(x20*sj[t2][19])+(x21*sj[t2][20])
    z=1-(p/p0)*(p_sum**2)
    return z
def gross_calorific_value_molar_basis(p,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21):
    hcg = pd.read_csv('./FCP/modules/standards/ISO6976/Tables/table3.csv')
    hcGt1 = (x1*hcg[t1][0])+(x2*hcg[t1][1])+(x3*hcg[t1][2])+(x4*hcg[t1][3])+(x5*hcg[t1][4])+(x6*hcg[t1][5])+(x7*hcg[t1][6])+(x8*hcg[t1][7])+(x9*hcg[t1][8])+(x10*hcg[t1][9])+(x11*hcg[t1][10])+(x12*hcg[t1][11])+(x13*hcg[t1][12])+(x14*hcg[t1][13])+(x15*hcg[t1][14])+(x16*hcg[t1][15])+(x17*hcg[t1][16])+(x18*hcg[t1][17])+(x19*hcg[t1][18])+(x20*hcg[t1][19])+(x21*hcg[t1][20])
    return hcGt1
def net_calorific_value_molar_basis(p,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21):
    tt1 = pd.read_csv('./FCP/modules/standards/ISO6976/Tables/table1.csv')
    tA5 = pd.read_csv('./FCP/modules/standards/ISO6976/Tables/tableA5.csv')
    z = (x1*((tt1['b'][0])/2)*tA5[t1][0])+(x2*((tt1['b'][1])/2)*tA5[t1][0])+(x3*((tt1['b'][2])/2)*tA5[t1][0])+(x4*((tt1['b'][3])/2)*tA5[t1][0])+(x5*((tt1['b'][4])/2)*tA5[t1][0])+(x6*((tt1['b'][5])/2)*tA5[t1][0])+(x7*((tt1['b'][6])/2)*tA5[t1][0])+(x8*((tt1['b'][7])/2)*tA5[t1][0])+(x9*((tt1['b'][8])/2)*tA5[t1][0])+(x10*((tt1['b'][9])/2)*tA5[t1][0])+(x11*((tt1['b'][10])/2)*tA5[t1][0])+(x12*((tt1['b'][11])/2)*tA5[t1][0])+(x13*((tt1['b'][12])/2)*tA5[t1][0])+(x14*((tt1['b'][13])/2)*tA5[t1][0])+(x15*((tt1['b'][14])/2)*tA5[t1][0])+(x16*((tt1['b'][15])/2)*tA5[t1][0])+(x17*((tt1['b'][16])/2)*tA5[t1][0])+(x18*((tt1['b'][17])/2)*tA5[t1][0])+(x19*((tt1['b'][18])/2)*tA5[t1][0])+(x20*((tt1['b'][19])/2)*tA5[t1][0])+(x21*((tt1['b'][20])/2)*tA5[t1][0])
    MM = (x1*tt1['MolarMass'][0])+(x2*tt1['MolarMass'][1])+(x3*tt1['MolarMass'][2])+(x4*tt1['MolarMass'][3])+(x5*tt1['MolarMass'][4])+(x6*tt1['MolarMass'][5])+(x7*tt1['MolarMass'][6])+(x8*tt1['MolarMass'][7])+(x9*tt1['MolarMass'][8])+(x10*tt1['MolarMass'][9])+(x11*tt1['MolarMass'][10])+(x12*tt1['MolarMass'][11])+(x13*tt1['MolarMass'][12])+(x14*tt1['MolarMass'][13])+(x15*tt1['MolarMass'][14])+(x16*tt1['MolarMass'][15])+(x17*tt1['MolarMass'][16])+(x18*tt1['MolarMass'][17])+(x19*tt1['MolarMass'][18])+(x20*tt1['MolarMass'][19])+(x21*tt1['MolarMass'][20])   
    return z,MM
def Z_air(p,t2):
    tA4 = pd.read_csv('./FCP/modules/standards/ISO6976/Tables/tableA4.csv')
    z = 1-(p/p0)*(1-tA4[t2][0])
    return z

@app.route("/c_ISO6976/<pid>", methods=["POST"])
def c_ISO6976(pid):
    """c_ISO6976"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    t1 = request.form["t1"]
    t2 = request.form["t2"]
    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'t1':t1,'t2':t2,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    R = 8.3144621
    M_air = 28.96546
    #1
    cf = compression_factor(pressure,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21)
    #2
    gcvmb = gross_calorific_value_molar_basis(pressure,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21)
    #3
    cz,MolarMasses = net_calorific_value_molar_basis(pressure,t1,t2,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,x13,x14,x15,x16,x17,x18,x19,x20,x21)
    net_calorific_value_molar_basis0 = gcvmb - cz
    #4
    gross_calorific_value_mass_basis = gcvmb / MolarMasses
    #5    
    net_calorific_value_mass_basis = net_calorific_value_molar_basis0 / MolarMasses           
    #6
    T2 = t2.split(" ")
    T2 = float(T2[0]) + 273.15 #0°C + 273.15 = 273.15K
    V0 = R * (T2/pressure)
    ideal_gas_net_calorific_value_volume_basis = net_calorific_value_molar_basis0 / V0
    #7
    V = cf * R * (T2/pressure)
    real_gas_gross_calorific_value_volume_basis = gcvmb / V
    #8
    ideal_gas_gross_calorific_value_volume_basis = gcvmb / V0
    #9
    G0 = MolarMasses / M_air
    ideal_gas_gross_Wobbe_index = ideal_gas_gross_calorific_value_volume_basis / ((G0) ** (1/2))
    #10
    Z_air_t2 = Z_air(pressure,t2)
    real_gas_relative_density = (G0 * Z_air_t2) / cf
     #
    real_gas_gross_Wobbe_index = real_gas_gross_calorific_value_volume_basis / ((real_gas_relative_density) ** (1/2))

    data = {
        "compression_factor" : cf,
        "gross_calorific_value_molar_basis" : gcvmb,
        "net_calorific_value_molar_basis" : net_calorific_value_molar_basis0,
        "gross_calorific_value_mass_basis" : gross_calorific_value_mass_basis,
        "net_calorific_value_mass_basis" :  net_calorific_value_mass_basis,
        "ideal_gas_net_calorific_value_volume_basis" : ideal_gas_net_calorific_value_volume_basis,
        "real_gas_gross_calorific_value_volume_basis" : real_gas_gross_calorific_value_volume_basis,
        "ideal_gas_gross_calorific_value_volume_basis" : ideal_gas_gross_calorific_value_volume_basis,
        "ideal_gas_gross_Wobbe_index" : ideal_gas_gross_Wobbe_index,
        "real_gas_relative_density" : real_gas_relative_density,
        "real_gas_gross_Wobbe_index" : real_gas_gross_Wobbe_index
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()

    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA 8-DCM""" # https://www.unitrove.com/engineering/tools/gas/natural-gas-density

"""Program to approximate gas compressibility factors, Z using AGA8 Detail method."""

from ..modules.AGA8Detail import AGA8Detail

@app.route("/AGA_8_DCM/<pid>", methods=["POST"])
def AGA_8_DCM(pid):
    """AGA_8_DCM"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    P = pressure  # Kpa
    T = temperature  # K
    # // The compositions in the x() array use the following order and must be sent as mole fractions:
    # //     0 - PLACEHOLDER
    # //     1 - Methane
    # //     2 - Nitrogen
    # //     3 - Carbon dioxide
    # //     4 - Ethane
    # //     5 - Propane
    # //     6 - Isobutane = 2-methylbutane
    # //     7 - n-Butane
    # //     8 - Isopentane = 2-methylpentane
    # //     9 - n-Pentane
    # //    10 - n-Hexane
    # //    11 - n-Heptane
    # //    12 - n-Octane
    # //    13 - n-Nonane
    # //    14 - n-Decane
    # //    15 - Hydrogen
    # //    16 - Oxygen
    # //    17 - Carbon monoxide
    # //    18 - Water
    # //    19 - Hydrogen sulfide
    # //    20 - Helium
    # //    21 - Argon

    x = [
        0.0,
        x1,
        x19,
        x21,
        x2,
        x3,
        x6,
        x4,
        x8,
        x5,
        x7,
        x9,
        x10,
        x11,
        x12,
        x13,
        x20,
        x16,
        x14,
        x15,
        x17,
        x18,
    ]

    # run AGA8 method
    AGA8D = AGA8Detail(p=P, t=T, x=x).run()
    AGA8Db = AGA8Detail(p=pressureb, t=temperatureb, x=x).run()

    z = AGA8D.z
    zb = AGA8Db.z
    B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
    m_air = 28.96256
    rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    sGb = AGA8D.MM / rho_air
    Fpv = (zb/z)**(1/2)
    z_air = (pressure * m_air) / (rho_air * temperature * 8.314)

    data = {
        "Cv" : Cv,
        "Fpv" : Fpv,
        "sGb" : sGb,
        "z_air" : z_air,
        "rho_air" : rho_air,
        "Z (PropertiesDetail)" : AGA8D.z,
        "Zd (DensityDetail)" : AGA8D.zd,
        "P2 (DensityDetail) [Kpa]" : AGA8D.P2,
        "P2 (DensityDetail) [barg]" : (AGA8D.P2/100)+1.01325,
        "P3 (PropertiesDetail) [Kpa]" :  AGA8D.P3,
        "P3 (PropertiesDetail) [barg]" : (AGA8D.P3/100)+1.01325,
        "Molar Mass (MM) [g/mol]" : AGA8D.MM,
        "ρ (Molar Density) [mol/l]" : AGA8D.D,
        "d(P)/d(rho) [kPa/(mol/l)]" : AGA8D.dpdd,
        "d^2(P)/d(rho)^2 [kPa/(mol/l)^2]" : AGA8D.dpdd2,
        "d(P)/d(T) [kPa/K]" : AGA8D.dpdt,
        "Energy [J/mol]" : AGA8D.U,
        "Enthalpy [J/mol]" : AGA8D.H,
        "Entropy [J/mol-K]" : AGA8D.S,
        "Isochoric heat capacity [J/mol-K]" : AGA8D.cv,
        "Isobaric heat capacity [J/mol-K]" : AGA8D.cp,
        "Speed of sound [m/s]" : AGA8D.W,
        "Gibbs energy [J/mol]" : AGA8D.G,
        "Joule-Thomson coefficient [K/kPa]" : AGA8D.JT,
        "Isentropic exponent" : AGA8D.kappa,
        "ρ (Mass Density) [g/l]" : AGA8D.D*AGA8D.MM
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA 8-GCM"""

from ..modules.AGA8GROSS import *

@app.route("/AGA_8_GCM/<pid>", methods=["POST"])
def AGA_8_GCM(pid):
    """AGA_8_GCM"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    gr = float(request.form["gr"])
    x19 = float(request.form["x19"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,'pressureb':pressureb,'temperatureb':temperatureb,'gr':gr,
        'nitrogen':x19*100,
        'carbon dioxide':x21*100
    }

    data = main_gross(pressure,temperature,gr,x19,x21)
    datab = main_gross(pressureb,temperatureb,gr,x19,x21)
    z = data["Z"]
    ρ = data["Dm"]
    zb = datab["Z"]
    ρb = datab["Dm"]
    
    B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
    m_air = 28.96256
    rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    Fpv = (zb/z)**(1/2)
    z_air = (pressure * m_air) / (rho_air * temperature * 8.314)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    Fpv = (zb/z)**(1/2)
    data.update({"Cv": Cv})
    data.update({"Fpv": Fpv})
    data.update({"z_air": z_air})
    data.update({"rho_air": rho_air})

    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()

    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA 3"""

from ..modules.AGA3 import *

@app.route("/AGA_3/<pid>", methods=["POST"])
def AGA_3(pid):
    """AGA_3"""
    if not session.get("logged_in"):
        abort(401)

    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])

    dP = float(request.form["dP"])
    d_orifice = float(request.form["d_orifice"])
    D_pipe = float(request.form["D_pipe"])
    alpha_pipe = float(request.form["alpha_pipe"])
    alpha_orifice = float(request.form["alpha_orifice"])
    location = request.form["location"]

    if location == "downstream":
        downstream_tap = True
    else:
        downstream_tap = False

    components = {
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100,
        'pressure':pressure,'temperature':temperature,        
        'pressureb':pressureb,'temperatureb':temperatureb,        
        'dP':dP,'d_orifice':d_orifice,        
        'D_pipe':D_pipe,'alpha_pipe':alpha_pipe,
        'alpha_orifice':alpha_orifice,'location':location
    }

    P = pressure  # Kpa
    T = temperature  # K
    
    Pb = pressureb  # Kpa
    Tb = temperatureb  # K

    rho_f = float(request.form["rho_f"])
    rho_b = float(request.form["rho_b"])

    if rho_f == 0 and rho_b == 0:
        
        x = [
            0.0,
            x1,
            x19,
            x21,
            x2,
            x3,
            x6,
            x4,
            x8,
            x5,
            x7,
            x9,
            x10,
            x11,
            x12,
            x13,
            x20,
            x16,
            x14,
            x15,
            x17,
            x18,
        ]

        # run AGA8 method
        AGA8D = AGA8Detail(p=P, t=T, x=x).run()
        AGA8Db = AGA8Detail(p=Pb, t=Tb, x=x).run()

        rho_f =  AGA8D.D*AGA8D.MM #kg/m^3
        rho_b =  AGA8Db.D*AGA8Db.MM #kg/m^3
        
        Z = AGA8D.z
        
    else:
        Z = 'undefined'

    #set units and univseral constants
    units = "metric"
    l_units, T_units, P_units, dP_units, rho_units, mflow_units, vflow_units, alpha_units, mu_units = set_units(units)
    #inputs (required)
    T_f	= T-273.15							#flowing temperature
    P_f = P*0.01	 #Kpa to Bar					#flowing pressure
    dP = dP							#orifice differential pressure
    d_orifice = d_orifice					#measured/reference orifice diameter
    D_pipe = D_pipe						#measured/reference meter pipe internal diameter
    #inputs (optional, set to default values)
    alpha_pipe = alpha_pipe		#thermal expansion coefficient of pipe
    alpha_orifice = alpha_orifice	#thermal expansion coeffecient of orifice
    downstream_tap = downstream_tap				#tap location (True = downstream, False = upstream)
    T_r = 20	
    k = isentropic_exponent()
    mu = viscosity()
    #fluid density at base and flowing
    #NOTE: fluid density should be calculated using AGA8, to be implemented in the future


    #a. At T_f, calculate terms that depend only upon orifice geometry, d, D, beta, E_v, orifice discharge constants
    d = thermal_expansion(alpha_orifice, d_orifice, T_r, T_f)
    D = thermal_expansion(alpha_pipe, D_pipe, T_r, T_f)
    beta = diameter_ratio(d, D)
    E_v = velocity_factor(beta)
    C_d0, C_d1, C_d2, C_d3, C_d4 = discharge_constants(D, beta)
    #b. Calculate flowing pressure
    if downstream_tap:
        P_f = upstream_pressure(P_f, dP)
    #c. Calculate required fluid properties at T_f, P_f, and other specified conditions
    #NOTE: AGA8 not implemented yet so update densities manually
    rho_f = rho_f
    rho_b = rho_b

    #d. Calculate the appropriate fluid expansion factor
    if k > 0:
        Y = expansion_factor(beta, dP, P_f, k)
    else:
        Y = 1.0
    #e. Calculate the iteration flow factor
    F_I = iteration_flow_factor(d, D, dP, E_v, mu, rho_f, Y)
    #f. Determine the converged value of C_dFT, set bounds flag if outside certainty statement in standard
    C_dFT, C_df = discharge_coefficient(C_d0, C_d1, C_d2, C_d3, C_d4, F_I)
    #g. Calculate final values of mass flow (q_m) and volume flows (q_v, q_b) 
    q_m = mass_flow(C_dFT, d, dP, E_v, rho_f, Y)
    q_v = actual_flow(C_dFT, d, dP, E_v, rho_f, Y)
    q_b = base_flow(C_dFT, d, dP, E_v, rho_b, rho_f, Y)
    
    data = {
        "Z" : Z,
        "d" : (d, l_units),
        "D" : (D, l_units),
        "beta" : beta,
        "E_v" : E_v,
        "C_d0" : C_d0,
        "C_d1" : C_d1,
        "C_d2" : C_d2,
        "C_d3" : C_d3,
        "C_d4" : C_d4,
        "P_f" : (P_f, P_units),
        "rho_f" : (rho_f, rho_units),
        "rho_b" : (rho_b, rho_units),
        "Y" : Y,
        "F_I" : F_I,
        "C_dFT" : C_dFT,
        "C_df" : C_df,
        "q_m" : (q_m, mflow_units),
        "q_v" : (q_v, vflow_units),
        "q_b" : (q_b, vflow_units)
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""GERG2008""" 

from ..modules.GERG2008 import *

@app.route("/GERG2008/<pid>", methods=["POST"])
def GERG2008(pid):
    """GERG2008"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    P = pressure  # Kpa
    T = temperature  # K
    # // The compositions in the x() array use the following order and must be sent as mole fractions:
    # //     0 - PLACEHOLDER
    # //     1 - Methane
    # //     2 - Nitrogen
    # //     3 - Carbon dioxide
    # //     4 - Ethane
    # //     5 - Propane
    # //     6 - Isobutane = 2-methylbutane
    # //     7 - n-Butane
    # //     8 - Isopentane = 2-methylpentane
    # //     9 - n-Pentane
    # //    10 - n-Hexane
    # //    11 - n-Heptane
    # //    12 - n-Octane
    # //    13 - n-Nonane
    # //    14 - n-Decane
    # //    15 - Hydrogen
    # //    16 - Oxygen
    # //    17 - Carbon monoxide
    # //    18 - Water
    # //    19 - Hydrogen sulfide
    # //    20 - Helium
    # //    21 - Argon

    x_input = [
        0.0,
        x1,
        x19,
        x21,
        x2,
        x3,
        x6,
        x4,
        x8,
        x5,
        x7,
        x9,
        x10,
        x11,
        x12,
        x13,
        x20,
        x16,
        x14,
        x15,
        x17,
        x18,
    ]

    x = np.array(x_input)
    SetupGERG()
    mm = MolarMassGERG(x)
    D_initial_guess = 6.36570 # This value is used as D in C++ main() before DensityGERG is called
    D_calculated, ierr_val, herr_msg = DensityGERG(0, temperature, pressure, x, D_initial=D_initial_guess)
    P_prop, Z_prop, dPdD_prop, d2PdD2_prop, d2PdTD_prop, dPdT_prop, U_prop, H_prop, S_prop, Cv_prop, Cp_prop, W_prop, G_prop, JT_prop, Kappa_prop, A_prop = PropertiesGERG(temperature, D_calculated, x)

    # run AGA8 method
    AGA8Db = AGA8Detail(p=pressureb, t=temperatureb, x=x).run()

    z = Z_prop
    zb = AGA8Db.z
    B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
    m_air = 28.96256
    rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    sGb = mm / rho_air
    Fpv = (zb/z)**(1/2)
    z_air = (pressure * m_air) / (rho_air * temperature * 8.314)

    data = {
        "Cv" : Cv,
        "z" : z,
        "Fpv" : Fpv,
        "sGb" : sGb,
        "z_air" : z_air,
        "rho_air" : rho_air,
        "Molar mass [g/mol]" : mm,
        "Molar density [mol/l]" : D_calculated,
        "Pressure [kPa]" : P_prop,
        "P_prop" : Z_prop,
        "d(P)/d(rho) [kPa/(mol/l)]" :  dPdD_prop,
        "d(P)/d(T) [kPa/K]" : dPdT_prop,
        "Energy [J/mol]" : U_prop,
        "Enthalpy [J/mol]" : H_prop,
        "Entropy [J/mol-K]" : S_prop,
        "Isochoric heat capacity [J/mol-K]" : Cv_prop,
        "Isobaric heat capacity [J/(mol-K)]" : Cp_prop,
        "Speed of sound [m/s]" : W_prop,
        "Gibbs energy [J/mol]" : G_prop,
        "Joule-Thomson coefficient [K/kPa]" : JT_prop,
        "Isentropic exponent" : Kappa_prop,
        "ρ (Mass Density) [g/l]" : D_calculated*mm
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""GERG2004""" 

from ..modules.GERG2004 import *

@app.route("/GERG2004/<pid>", methods=["POST"])
def GERG2004(pid):
    """GERG2004"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = 0
    x12 = 0
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = 0
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    P = pressure  # Kpa
    T = temperature  # K
    # // The compositions in the x() array use the following order and must be sent as mole fractions:
    # //     0 - PLACEHOLDER
    # //     1 - Methane
    # //     2 - Nitrogen
    # //     3 - Carbon dioxide
    # //     4 - Ethane
    # //     5 - Propane
    # //     6 - Isobutane = 2-methylbutane
    # //     7 - n-Butane
    # //     8 - Isopentane = 2-methylpentane
    # //     9 - n-Pentane
    # //    10 - n-Hexane
    # //    11 - n-Heptane
    # //    12 - n-Octane
    # //    13 - n-Nonane
    # //    14 - n-Decane
    # //    15 - Hydrogen
    # //    16 - Oxygen
    # //    17 - Carbon monoxide
    # //    18 - Water
    # //    19 - Hydrogen sulfide
    # //    20 - Helium
    # //    21 - Argon

    x_input = [
        0.0,
        x1,
        x19,
        x21,
        x2,
        x3,
        x6,
        x4,
        x8,
        x5,
        x7,
        x9,
        x10,
        x11,
        x12,
        x13,
        x20,
        x16,
        x14,
        x15,
        x17,
        x18,
    ]

    x = np.array(x_input)
    SetupGERG()
    mm = MolarMassGERG(x)
    D_initial_guess = 6.36570 # This value is used as D in C++ main() before DensityGERG is called
    D_calculated, ierr_val, herr_msg = DensityGERG(0, temperature, pressure, x, D_initial=D_initial_guess)
    P_prop, Z_prop, dPdD_prop, d2PdD2_prop, d2PdTD_prop, dPdT_prop, U_prop, H_prop, S_prop, Cv_prop, Cp_prop, W_prop, G_prop, JT_prop, Kappa_prop, A_prop = PropertiesGERG(temperature, D_calculated, x)

    # run AGA8 method
    AGA8Db = AGA8Detail(p=pressureb, t=temperatureb, x=x).run()

    z = Z_prop
    zb = AGA8Db.z
    B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
    m_air = 28.96256
    rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    sGb = mm / rho_air
    Fpv = (zb/z)**(1/2)
    z_air = (pressure * m_air) / (rho_air * temperature * 8.314)

    data = {
        "Cv" : Cv,
        "z" : z,
        "Fpv" : Fpv,
        "sGb" : sGb,
        "z_air" : z_air,
        "rho_air" : rho_air,
        "Molar mass [g/mol]" : mm,
        "Molar density [mol/l]" : D_calculated,
        "Pressure [kPa]" : P_prop,
        "P_prop" : Z_prop,
        "d(P)/d(rho) [kPa/(mol/l)]" :  dPdD_prop,
        "d(P)/d(T) [kPa/K]" : dPdT_prop,
        "Energy [J/mol]" : U_prop,
        "Enthalpy [J/mol]" : H_prop,
        "Entropy [J/mol-K]" : S_prop,
        "Isochoric heat capacity [J/mol-K]" : Cv_prop,
        "Isobaric heat capacity [J/(mol-K)]" : Cp_prop,
        "Speed of sound [m/s]" : W_prop,
        "Gibbs energy [J/mol]" : G_prop,
        "Joule-Thomson coefficient [K/kPa]" : JT_prop,
        "Isentropic exponent" : Kappa_prop,
        "ρ (Mass Density) [g/l]" : D_calculated*mm
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA 7""" #https://www.scadacore.com/tools/aga-calculators/aga-7-turbine-gas-flow-calculator/

from ..modules.AGA8Detail import AGA8Detail

@app.route("/AGA_7/<pid>", methods=["POST"])
def AGA_7(pid):
    """AGA_7"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])

    if request.form["UVOL"]:
        UVOL = float(request.form["UVOL"])
    if request.form["Pulse"] or request.form["K_factor"]:
        Pulse = float(request.form["Pulse"])
        K_factor = float(request.form["K_factor"])
        UVOL = (Pulse/K_factor)*3600

    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'UVOL':UVOL,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    P = pressure  # Kpa
    T = temperature  # K
 
  
    z_f = float(request.form["z_f"])
    z_b = float(request.form["z_b"])
    rho_f = float(request.form["rho_f"])

    if z_f == 0 and z_b == 0 and rho_f == 0:

        x = [
            0.0,
            x1,
            x19,
            x21,
            x2,
            x3,
            x6,
            x4,
            x8,
            x5,
            x7,
            x9,
            x10,
            x11,
            x12,
            x13,
            x20,
            x16,
            x14,
            x15,
            x17,
            x18,
        ]

        # run AGA8 method
        AGA8D = AGA8Detail(p=P, t=T, x=x).run()
        AGA8Db = AGA8Detail(p=pressureb, t=temperatureb, x=x).run()

        z = AGA8D.z
        zb = AGA8Db.z
        B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
        m_air = 28.96256
        rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
        Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
        #sGb = AGA8D.MM / rho_air
        #Fpv = (zb/z)**(1/2)
        #z_air = (pressure * m_air) / (rho_air * temperature * 8.314)

        CVOL=UVOL*Cv
        MassFlowRate=UVOL*(AGA8D.D*AGA8D.MM)
    else:

        R = 8.31451
        z = z_f
        zb = z_b
        Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
        CVOL=UVOL*Cv
        MassFlowRate=UVOL*(rho_f)



    data = {
        "z" : z,
        "MassFlowRate" : MassFlowRate,
        "CVOL" : CVOL
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA8_2005"""

from ..modules.AGA8_2005 import AGA8Detail

@app.route("/AGA8_2005/<pid>", methods=["POST"])
def AGA8_2005(pid):
    """AGA8_2005"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    P = pressure  # Kpa
    T = temperature  # K
    # // The compositions in the x() array use the following order and must be sent as mole fractions:
    # //     0 - PLACEHOLDER
    # //     1 - Methane
    # //     2 - Nitrogen
    # //     3 - Carbon dioxide
    # //     4 - Ethane
    # //     5 - Propane
    # //     6 - Isobutane = 2-methylbutane
    # //     7 - n-Butane
    # //     8 - Isopentane = 2-methylpentane
    # //     9 - n-Pentane
    # //    10 - n-Hexane
    # //    11 - n-Heptane
    # //    12 - n-Octane
    # //    13 - n-Nonane
    # //    14 - n-Decane
    # //    15 - Hydrogen
    # //    16 - Oxygen
    # //    17 - Carbon monoxide
    # //    18 - Water
    # //    19 - Hydrogen sulfide
    # //    20 - Helium
    # //    21 - Argon

    x = [
        0.0,
        x1,
        x19,
        x21,
        x2,
        x3,
        x6,
        x4,
        x8,
        x5,
        x7,
        x9,
        x10,
        x11,
        x12,
        x13,
        x20,
        x16,
        x14,
        x15,
        x17,
        x18,
    ]

    # run AGA8 method
    AGA8D = AGA8Detail(p=P, t=T, x=x).run()
    AGA8Db = AGA8Detail(p=pressureb, t=temperatureb, x=x).run()

    z = AGA8D.z
    zb = AGA8Db.z
    B_air = -0.12527+(5.91*(10**-4))* temperature - (6.62*(10**-7))*(temperature)**2
    m_air = 28.96256
    rho_air = (m_air)/(8.314*(temperature/pressure)+B_air)
    Cv = (pressure*temperatureb*zb)/(pressureb*temperature*z)
    sGb = AGA8D.MM / rho_air
    Fpv = (zb/z)**(1/2)
    z_air = (pressure * m_air) / (rho_air * temperature * 8.314)

    data = {
        "Cv" : Cv,
        "Fpv" : Fpv,
        "sGb" : sGb,
        "z_air" : z_air,
        "rho_air" : rho_air,
        "Z (PropertiesDetail)" : AGA8D.z,
        "Zd (DensityDetail)" : AGA8D.zd,
        "P2 (DensityDetail) [Kpa]" : AGA8D.P2,
        "P2 (DensityDetail) [barg]" : (AGA8D.P2/100)+1.01325,
        "P3 (PropertiesDetail) [Kpa]" :  AGA8D.P3,
        "P3 (PropertiesDetail) [barg]" : (AGA8D.P3/100)+1.01325,
        "Molar Mass (MM) [g/mol]" : AGA8D.MM,
        "ρ (Molar Density) [mol/l]" : AGA8D.D,
        "d(P)/d(rho) [kPa/(mol/l)]" : AGA8D.dpdd,
        "d^2(P)/d(rho)^2 [kPa/(mol/l)^2]" : AGA8D.dpdd2,
        "d(P)/d(T) [kPa/K]" : AGA8D.dpdt,
        "Energy [J/mol]" : AGA8D.U,
        "Enthalpy [J/mol]" : AGA8D.H,
        "Entropy [J/mol-K]" : AGA8D.S,
        "Isochoric heat capacity [J/mol-K]" : AGA8D.cv,
        "Isobaric heat capacity [J/mol-K]" : AGA8D.cp,
        "Speed of sound [m/s]" : AGA8D.W,
        "Gibbs energy [J/mol]" : AGA8D.G,
        "Joule-Thomson coefficient [K/kPa]" : AGA8D.JT,
        "Isentropic exponent" : AGA8D.kappa,
        "ρ (Mass Density) [g/l]" : AGA8D.D*AGA8D.MM
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""AGA10"""

from ..modules.AGA10 import *

@app.route("/AGA10/<pid>", methods=["POST"])
def AGA_10(pid):
    """AGA10"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])

    x1 = float(request.form["x1"])/100
    x2 = float(request.form["x2"])/100
    x3 = float(request.form["x3"])/100
    x4 = float(request.form["x4"])/100
    x5 = float(request.form["x5"])/100
    x6 = float(request.form["x6"])/100
    x7 = float(request.form["x7"])/100
    x8 = float(request.form["x8"])/100
    x9 = float(request.form["x9"])/100
    x10 = float(request.form["x10"])/100
    x11 = float(request.form["x11"])/100
    x12 = float(request.form["x12"])/100
    x13 = float(request.form["x13"])/100
    x14 = float(request.form["x14"])/100
    x15 = float(request.form["x15"])/100
    x16 = float(request.form["x16"])/100
    x17 = float(request.form["x17"])/100
    x18 = float(request.form["x18"])/100
    x19 = float(request.form["x19"])/100
    x20 = float(request.form["x20"])/100
    x21 = float(request.form["x21"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'methane':x1*100,
        'ethane':x2*100,
        'propane':x3*100,
        'n-butane':x4*100,
        'n-pentane':x5*100,
        '2-methylbutane':x6*100,
        'n-hexane':x7*100,
        '2-methylpentane':x8*100,
        'n-heptane':x9*100,
        'n-octane':x10*100,
        'n-nonane':x11*100,
        'n-decane':x12*100,
        'hydrogen':x13*100,
        'water':x14*100,
        'hydrogen sulfide':x15*100,
        'carbon monoxide':x16*100,
        'helium':x17*100,
        'argon':x18*100,
        'nitrogen':x19*100,
        'oxygen':x20*100,
        'carbon dioxide':x21*100
    }

    dPf = pressure*1000
    dTf = temperature
    dPb = pressureb*1000
    dTb = temperatureb

    AGA10 = AGA10Struct()
    
    AGA10.dPf = dPf # Absolute Pressure (Pa)
    AGA10.dTf = dTf # Flowing temperature (K) 
    AGA10.dPb = dPb # Contract base Pressure (Pa)
    AGA10.dTb = dTb # Contract base temperature (K)

    AGA10.adMixture[gascomp.XiC1] = float(x1)
    AGA10.adMixture[gascomp.XiC2] = float(x2)
    AGA10.adMixture[gascomp.XiC3] = float(x3)
    AGA10.adMixture[gascomp.XiNC4] = float(x4)
    AGA10.adMixture[gascomp.XiNC5] = float(x5)    
    AGA10.adMixture[gascomp.XiIC4] = float(x6)
    AGA10.adMixture[gascomp.XiNC6] = float(x7)
    AGA10.adMixture[gascomp.XiIC5] = float(x8)
    AGA10.adMixture[gascomp.XiNC7] = float(x9)
    AGA10.adMixture[gascomp.XiNC8] = float(x10)
    AGA10.adMixture[gascomp.XiNC9] = float(x11)
    AGA10.adMixture[gascomp.XiNC10] = float(x12)
    AGA10.adMixture[gascomp.XiH2] = float(x13)
    AGA10.adMixture[gascomp.XiH2O] = float(x14)
    AGA10.adMixture[gascomp.XiH2S] = float(x15)
    AGA10.adMixture[gascomp.XiCO] = float(x16)
    AGA10.adMixture[gascomp.XiHe] = float(x17)
    AGA10.adMixture[gascomp.XiAr] = float(x18)
    AGA10.adMixture[gascomp.XiN2] = float(x19)
    AGA10.adMixture[gascomp.XiO2] = float(x20)
    AGA10.adMixture[gascomp.XiCO2] = float(x21)

    SOS(AGA10)
    Crit(AGA10, 0)

    data = {
        "dMrx" : AGA10.dMrx,
        "dZb" : AGA10.dZb,
        "dZf" : AGA10.dZf,
        "dFpv" : AGA10.dFpv,
        "dDb" : AGA10.dDb,
        "dDf" : AGA10.dDf,
        "dRhob" : AGA10.dRhob,
        "dRhof" : AGA10.dRhof,
        "dRD_Ideal" : AGA10.dRD_Ideal,
        "dRD_Real" : AGA10.dRD_Real,
        "dHo" : AGA10.dHo,
        "dH" : AGA10.dH,
        "dS" : AGA10.dS,
        "dCpi" : AGA10.dCpi,
        "dCp" : AGA10.dCp,
        "dCv" : AGA10.dCv,
        "dk" : AGA10.dk,
        "dKappa" : AGA10.dKappa,
        "dSOS" : AGA10.dSOS,
        "dCstar" : AGA10.dCstar
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
"""NX19"""

from ..modules.NX19 import *

@app.route("/AGA_NX19/<pid>", methods=["POST"])
def AGA_NX19(pid):
    """NX19"""
    if not session.get("logged_in"):
        abort(401)

    pressure = float(request.form["pressure"])
    temperature = float(request.form["temperature"])
    pressureb = float(request.form["pressureb"])
    temperatureb = float(request.form["temperatureb"])
    specific_gravity = float(request.form["specific_gravity"])
    co2 = float(request.form["CO2"])/100
    n2 = float(request.form["N2"])/100

    components = {
        'pressure':pressure,'temperature':temperature,
        'pressureb':pressureb,'temperatureb':temperatureb,
        'specific_gravity':specific_gravity,
        'nitrogen':n2*100,
        'carbon dioxide':co2*100
    }

    calculator = NX19Calculator()
    
    # Base conditions
    base_pressure = pressureb  # psia
    base_temperature = temperatureb  # °F
    
    # Input parameters
    pressure = pressure  # psia
    temperature = temperature  # °F
    specific_gravity = specific_gravity
    co2 = co2
    n2 = n2
    
    fpv = calculator.calculate_fpv(pressure, temperature, specific_gravity, co2, n2)
    zb, z = calculator.nx19_m6(fpv)
    cv = calculator.nx19_m7(pressure, base_pressure, temperature, base_temperature, z, zb)
    rho_kg_m3, Z_air, rho_air_kg_m3 = calculator.nx19_m8(pressure, temperature, specific_gravity)

    data = {
        "Fpv (Supercompressibility)" : fpv,
        "Zb (Base Compressibility)" : zb,
        "Z (Compressibility)" : z,
        "CV (Volume Conversion Factor)" : cv,
        "Air Density" : rho_air_kg_m3,
        "Air Compressibility (Z_air)" : Z_air,
        "Gas Density" : rho_kg_m3
    }
    
    components = json.dumps(components)
    data = json.dumps(data)
    project = Project.query.filter(Project.uid == pid).first()
    project.calculation = True
    project.input = components
    project.output = data
    db.session.commit()
    
    return redirect(url_for('report', sid = pid))

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

