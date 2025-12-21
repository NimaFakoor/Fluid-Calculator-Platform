import math

# Region: Constants and Data Structures
# -----------------------------------------------------------------------------

NORMAL = 9000
AGA10_INITIALIZED = 9001
MEMORY_ALLOCATION_ERROR = 9002
GENERAL_CALCULATION_FAILURE = 9003
MAX_NUM_OF_ITERATIONS_EXCEEDED = 9004
NEGATIVE_DENSITY_DERIVATIVE = 9005
MAX_DENSITY_IN_BRAKET_EXCEEDED = 9006
NUMBEROFCOMPONENTS = 21
MAX_NUM_OF_ITERATIONS = 100
P_CHG_TOL = 0.001
T_CHG_TOL = 0.001
P_MAX = 1.379e8
P_MIN = 0.0
T_MAX = 473.15
T_MIN = 143.0
RGASKJ = 8.314510e-3
RGAS = 8.314510
CalTH = 4.1840

class AGA10Struct:
    def __init__(self):
        self.lStatus = NORMAL
        self.bForceUpdate = False
        self.adMixture = [0.0] * NUMBEROFCOMPONENTS
        self.dPb = 0.0
        self.dTb = 0.0
        self.dPf = 0.0
        self.dTf = 0.0
        self.dMrx = 0.0
        self.dZb = 0.0
        self.dZf = 0.0
        self.dFpv = 0.0
        self.dDb = 0.0
        self.dDf = 0.0
        self.dRhob = 0.0
        self.dRhof = 0.0
        self.dRD_Ideal = 0.0
        self.dRD_Real = 0.0
        self.dHo = 0.0
        self.dH = 0.0
        self.dS = 0.0
        self.dCpi = 0.0
        self.dCp = 0.0
        self.dCv = 0.0
        self.dk = 0.0
        self.dKappa = 0.0
        self.dSOS = 0.0
        self.dCstar = 0.0

class gascomp:
    XiC1 = 0
    XiN2 = 1
    XiCO2 = 2
    XiC2 = 3
    XiC3 = 4
    XiH2O = 5
    XiH2S = 6
    XiH2 = 7
    XiCO = 8
    XiO2 = 9
    XiIC4 = 10
    XiNC4 = 11
    XiIC5 = 12
    XiNC5 = 13
    XiNC6 = 14
    XiNC7 = 15
    XiNC8 = 16
    XiNC9 = 17
    XiNC10 = 18
    XiHe = 19
    XiAr = 20

class CoefficientList:
    coefA = 0
    coefB = 1
    coefC = 2
    coefD = 3
    coefE = 4
    coefF = 5
    coefG = 6
    coefH = 7
    coefI = 8
    coefJ = 9
    coefK = 10

GK_root = [
    0.14887433898163121088,
    0.43339539412924719080,
    0.67940956829902440263,
    0.86506336668898451073,
    0.97390652851717172008
]
GK_weight = [
    0.29552422471475286217,
    0.26926671930999634918,
    0.21908636251598204295,
    0.14945134915058059038,
    0.066671344308688137179
]
GK_points = 5

ThermConstants = [
    [-29776.4, 7.95454, 43.9417, 1037.09, 1.56373, 813.205, -24.9027, 1019.98, -10.1601, 1070.14, -20.0615],
    [-3495.34, 6.95587, 0.272892, 662.738, -0.291318, -680.562, 1.78980, 1740.06, 0.0, 100.0, 4.49823],
    [20.7307, 6.96237, 2.68645, 500.371, -2.56429, -530.443, 3.91921, 500.198, 2.13290, 2197.22, 5.81381],
    [-37524.4, 7.98139, 24.3668, 752.320, 3.53990, 272.846, 8.44724, 1020.13, -13.2732, 869.510, -22.4010],
    [-56072.1, 8.14319, 37.0629, 735.402, 9.38159, 247.190, 13.4556, 1454.78, -11.7342, 984.518, -24.0426],
    [-13773.1, 7.97183, 6.27078, 2572.63, 2.05010, 1156.72, 0.0, 100.0, 0.0, 100.0, -3.24989],
    [-10085.4, 7.94680, -0.08380, 433.801, 2.85539, 843.792, 6.31595, 1481.43, -2.88457, 1102.23, -0.51551],
    [-5565.60, 6.66789, 2.33458, 2584.98, 0.749019, 559.656, 0.0, 100.0, 0.0, 100.0, -7.94821],
    [-2753.49, 6.95854, 2.02441, 1541.22, 0.096774, 3674.81, 0.0, 100.0, 0.0, 100.0, 6.23387],
    [-3497.45, 6.96302, 2.40013, 2522.05, 2.21752, 1154.15, 0.0, 100.0, 0.0, 100.0, 9.19749],
    [-72387.0, 17.8143, 58.2062, 1787.39, 40.7621, 808.645, 0.0, 100.0, 0.0, 100.0, -44.1341],
    [-72674.8, 18.6383, 57.4178, 1792.73, 38.6599, 814.151, 0.0, 100.0, 0.0, 100.0, -46.1938],
    [-91505.5, 21.3861, 74.3410, 1701.58, 47.0587, 775.899, 0.0, 100.0, 0.0, 100.0, -60.2474],
    [-83845.2, 22.5012, 69.5789, 1719.58, 46.2164, 802.174, 0.0, 100.0, 0.0, 100.0, -62.2197],
    [-94982.5, 26.6225, 80.3819, 1718.49, 55.6598, 802.069, 0.0, 100.0, 0.0, 100.0, -77.5366],
    [-103353., 30.4029, 90.6941, 1669.32, 63.2028, 786.001, 0.0, 100.0, 0.0, 100.0, -92.0164],
    [-109674., 34.0847, 100.253, 1611.55, 69.7675, 768.847, 0.0, 100.0, 0.0, 100.0, -106.149],
    [-122599., 38.5014, 111.446, 1646.48, 80.5015, 781.588, 0.0, 100.0, 0.0, 100.0, -122.444],
    [-133564., 42.7143, 122.173, 1654.85, 90.2255, 785.564, 0.0, 100.0, 0.0, 100.0, -138.006],
    [0.0, 4.9680, 0.0, 100.0, 0.0, 100.0, 0.0, 100.0, 0.0, 100.0, 1.8198],
    [0.0, 4.9680, 0.0, 100.0, 0.0, 100.0, 0.0, 100.0, 0.0, 100.0, 8.6776]
]

# Region: Class Definitions
# -----------------------------------------------------------------------------

class Detail:
    def __init__(self):
        self.iNCC = 0
        self.aiCID = [0] * NUMBEROFCOMPONENTS
        self.dOldMixID = 0.0
        self.dOldPb = 0.0
        self.dOldTb = 0.0
        self.dOldPf = 0.0
        self.dOldTf = 0.0
        self.adAn = [0.0] * 58
        self.adUn = [0.0] * 58
        self.dMri = [0.0] * NUMBEROFCOMPONENTS
        self.dEi = [0.0] * NUMBEROFCOMPONENTS
        self.dKi = [0.0] * NUMBEROFCOMPONENTS
        self.dGi = [0.0] * NUMBEROFCOMPONENTS
        self.dQi = [0.0] * NUMBEROFCOMPONENTS
        self.dFi = [0.0] * NUMBEROFCOMPONENTS
        self.dSi = [0.0] * NUMBEROFCOMPONENTS
        self.dWi = [0.0] * NUMBEROFCOMPONENTS
        self.dEij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.dUij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.dKij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.dGij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.adTable6Eij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.adTable6Uij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.adTable6Kij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.adTable6Gij = [[1.0] * NUMBEROFCOMPONENTS for _ in range(NUMBEROFCOMPONENTS)]
        self.adTable5Qi = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Fi = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Si = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Wi = [0.0] * NUMBEROFCOMPONENTS
        self.dXi = [0.0] * NUMBEROFCOMPONENTS
        self.dPCalc = 0.0
        self.dT = 0.0
        self.dP = 0.0
        self.dRhoTP = 0.0
        self.dB = 0.0
        self.adBcoef = [0.0] * 18
        self.adFn = [0.0] * 58
        self.fx = [0.0] * 58
        self.dU = 0.0
        self.dKp3 = 0.0
        self.dW = 0.0
        self.dQp2 = 0.0
        self.dF = 0.0
        self.dRho = 0.0
        self.dRhoL = 0.0
        self.dRhoH = 0.0
        self.dPRhoL = 0.0
        self.dPRhoH = 0.0
        self.dZ = 0.0
        self.ddZdT = 0.0
        self.dd2ZdT2 = 0.0
        self.ddZdD = 0.0
        self.ddBdT = 0.0
        self.dd2BdT2 = 0.0

        self.table()

    def compositionchange(self, ptAGA10):
        dMixID = sum([(i + 2) * ptAGA10.adMixture[i] for i in range(NUMBEROFCOMPONENTS)])
        if dMixID != self.dOldMixID:
            self.dOldMixID = dMixID
            return True
        return False

    def Run(self, ptAGA10):
        ptAGA10.bForceUpdate = ptAGA10.bForceUpdate or self.compositionchange(ptAGA10)
        
        if ptAGA10.bForceUpdate:
            self.iNCC = -1
            for i in range(NUMBEROFCOMPONENTS):
                if ptAGA10.adMixture[i] > 0.0:
                    self.iNCC += 1
                    self.aiCID[self.iNCC] = i
                    self.dXi[self.iNCC] = ptAGA10.adMixture[i]
            self.iNCC += 1
            self.paramdl()
            self.chardl(ptAGA10)

        if (abs(ptAGA10.dPb - self.dOldPb) > P_CHG_TOL or
            abs(ptAGA10.dTb - self.dOldTb) > T_CHG_TOL or
            ptAGA10.bForceUpdate):
            self.dP = ptAGA10.dPb * 1.0e-6
            self.dT = ptAGA10.dTb
            self.temp()
            self.ddetail(ptAGA10)
            ptAGA10.dDb = self.dRho
            ptAGA10.dZb = self.zdetail(self.dRho)
            
            if ptAGA10.dZb != 0:
                self.dRhoTP = (self.dP * ptAGA10.dMrx) / (ptAGA10.dZb * RGASKJ * self.dT)
            else:
                self.dRhoTP = 0.0
            
            self.relativedensity(ptAGA10)
            ptAGA10.dRhob = self.dRhoTP
            self.dOldTb = ptAGA10.dTb
            self.dOldPb = ptAGA10.dPb
            ptAGA10.bForceUpdate = True

        self.dP = ptAGA10.dPf * 1.0e-6
        self.dT = ptAGA10.dTf
        
        if abs(ptAGA10.dTf - self.dOldTf) > T_CHG_TOL or ptAGA10.bForceUpdate:
            self.temp()
            ptAGA10.bForceUpdate = True

        if abs(ptAGA10.dPf - self.dOldPf) > P_CHG_TOL or ptAGA10.bForceUpdate:
            self.ddetail(ptAGA10)
            ptAGA10.dDf = self.dRho
            ptAGA10.dZf = self.zdetail(self.dRho)
            
            if ptAGA10.dZf != 0:
                self.dRhoTP = (self.dP * ptAGA10.dMrx) / (ptAGA10.dZf * RGASKJ * self.dT)
            else:
                self.dRhoTP = 0.0
            
            ptAGA10.dRhof = self.dRhoTP
            self.dOldTf = ptAGA10.dTf
            self.dOldPf = ptAGA10.dPf
        
        if ptAGA10.dZb > 0.0 and ptAGA10.dZf > 0.0:
            ptAGA10.dFpv = math.sqrt(ptAGA10.dZb / ptAGA10.dZf)
        else:
            ptAGA10.dFpv = ptAGA10.dZb = ptAGA10.dZf = 0.0
            ptAGA10.lStatus = GENERAL_CALCULATION_FAILURE

        ptAGA10.bForceUpdate = False

    def table(self):
        self.adAn = [
            0.153832600, 1.341953000, -2.998583000, -0.048312280, 0.375796500, -1.589575000, -0.053588470, 0.886594630, -0.710237040, -1.471722000,
            1.321850350, -0.786659250, 2.29129e-09, 0.157672400, -0.436386400, -0.044081590, -0.003433888, 0.032059050, 0.024873550, 0.073322790,
            -0.001600573, 0.642470600, -0.416260100, -0.066899570, 0.279179500, -0.696605100, -0.002860589, -0.008098836, 3.150547000, 0.007224479,
            -0.705752900, 0.534979200, -0.079314910, -1.418465000, -5.99905e-17, 0.105840200, 0.034317290, -0.007022847, 0.024955870, 0.042968180,
            0.746545300, -0.291961300, 7.294616000, -9.936757000, -0.005399808, -0.243256700, 0.049870160, 0.003733797, 1.874951000, 0.002168144,
            -0.658716400, 0.000205518, 0.009776195, -0.020487080, 0.015573220, 0.006862415, -0.001226752, 0.002850908,
        ]
        self.adUn = [
            0.0, 0.5, 1.0, 3.5, -0.5, 4.5, 0.5, 7.5, 9.5, 6.0, 12.0, 12.5, -6.0, 2.0, 3.0, 2.0, 2.0, 11.0, -0.5, 0.5, 0.0, 4.0, 6.0, 21.0, 23.0, 22.0,
            -1.0, -0.5, 7.0, -1.0, 6.0, 4.0, 1.0, 9.0, -13.0, 21.0, 8.0, -0.5, 0.0, 2.0, 7.0, 9.0, 22.0, 23.0, 1.0, 9.0, 3.0, 8.0, 23.0, 1.5, 5.0,
            -0.5, 4.0, 7.0, 3.0, 0.0, 1.0, 0.0
        ]

        self.adTable6Eij[0][1] = 0.971640; self.adTable6Eij[0][2] = 0.960644; self.adTable6Eij[0][4] = 0.994635; self.adTable6Eij[0][5] = 0.708218; self.adTable6Eij[0][6] = 0.931484; self.adTable6Eij[0][7] = 1.170520; self.adTable6Eij[0][8] = 0.990126; self.adTable6Eij[0][10] = 1.019530; self.adTable6Eij[0][11] = 0.989844; self.adTable6Eij[0][12] = 1.002350; self.adTable6Eij[0][13] = 0.999268; self.adTable6Eij[0][14] = 1.107274; self.adTable6Eij[0][15] = 0.880880; self.adTable6Eij[0][16] = 0.880973; self.adTable6Eij[0][17] = 0.881067; self.adTable6Eij[0][18] = 0.881161;
        self.adTable6Eij[1][2] = 1.022740; self.adTable6Eij[1][3] = 0.970120; self.adTable6Eij[1][4] = 0.945939; self.adTable6Eij[1][5] = 0.746954; self.adTable6Eij[1][6] = 0.902271; self.adTable6Eij[1][7] = 1.086320; self.adTable6Eij[1][8] = 1.005710; self.adTable6Eij[1][9] = 1.021000; self.adTable6Eij[1][10] = 0.946914; self.adTable6Eij[1][11] = 0.973384; self.adTable6Eij[1][12] = 0.959340; self.adTable6Eij[1][13] = 0.945520;
        self.adTable6Eij[2][3] = 0.925053; self.adTable6Eij[2][4] = 0.960237; self.adTable6Eij[2][5] = 0.849408; self.adTable6Eij[2][6] = 0.955052; self.adTable6Eij[2][7] = 1.281790; self.adTable6Eij[2][8] = 1.500000; self.adTable6Eij[2][10] = 0.906849; self.adTable6Eij[2][11] = 0.897362; self.adTable6Eij[2][12] = 0.726255; self.adTable6Eij[2][13] = 0.859764; self.adTable6Eij[2][14] = 0.855134; self.adTable6Eij[2][15] = 0.831229; self.adTable6Eij[2][16] = 0.808310; self.adTable6Eij[2][17] = 0.786323; self.adTable6Eij[2][18] = 0.765171;
        self.adTable6Eij[3][4] = 1.022560; self.adTable6Eij[3][5] = 0.693168; self.adTable6Eij[3][6] = 0.946871; self.adTable6Eij[3][7] = 1.164460; self.adTable6Eij[3][11] = 1.013060; self.adTable6Eij[3][13] = 1.005320;
        self.adTable6Eij[4][7] = 1.034787; self.adTable6Eij[4][11] = 1.004900;
        self.adTable6Eij[6][14] = 1.008692; self.adTable6Eij[6][15] = 1.010126; self.adTable6Eij[6][16] = 1.011501; self.adTable6Eij[6][17] = 1.012821; self.adTable6Eij[6][18] = 1.014089;
        self.adTable6Eij[7][8] = 1.100000; self.adTable6Eij[7][10] = 1.300000; self.adTable6Eij[7][11] = 1.300000;
        
        self.adTable6Uij[0][1] = 0.886106; self.adTable6Uij[0][2] = 0.963827; self.adTable6Uij[0][4] = 0.990877; self.adTable6Uij[0][6] = 0.736833; self.adTable6Uij[0][7] = 1.156390; self.adTable6Uij[0][11] = 0.992291; self.adTable6Uij[0][13] = 1.003670; self.adTable6Uij[0][14] = 1.302576; self.adTable6Uij[0][15] = 1.191904; self.adTable6Uij[0][16] = 1.205769; self.adTable6Uij[0][17] = 1.219634; self.adTable6Uij[0][18] = 1.233498;
        self.adTable6Uij[1][2] = 0.835058; self.adTable6Uij[1][3] = 0.816431; self.adTable6Uij[1][4] = 0.915502; self.adTable6Uij[1][6] = 0.993476; self.adTable6Uij[1][7] = 0.408838; self.adTable6Uij[1][11] = 0.993556;
        self.adTable6Uij[2][3] = 0.969870; self.adTable6Uij[2][6] = 1.045290; self.adTable6Uij[2][8] = 0.900000; self.adTable6Uij[2][14] = 1.066638; self.adTable6Uij[2][15] = 1.077634; self.adTable6Uij[2][16] = 1.088178; self.adTable6Uij[2][17] = 1.098291; self.adTable6Uij[2][18] = 1.108021;
        self.adTable6Uij[3][4] = 1.065173; self.adTable6Uij[3][6] = 0.971926; self.adTable6Uij[3][7] = 1.616660; self.adTable6Uij[3][10] = 1.250000; self.adTable6Uij[3][11] = 1.250000; self.adTable6Uij[3][12] = 1.250000; self.adTable6Uij[3][13] = 1.250000;
        self.adTable6Uij[6][14] = 1.028973; self.adTable6Uij[6][15] = 1.033754; self.adTable6Uij[6][16] = 1.038338; self.adTable6Uij[6][17] = 1.042735; self.adTable6Uij[6][18] = 1.046966;
        
        self.adTable6Kij[0][1] = 1.003630; self.adTable6Kij[0][2] = 0.995933; self.adTable6Kij[0][4] = 1.007619; self.adTable6Kij[0][6] = 1.000080; self.adTable6Kij[0][7] = 1.023260; self.adTable6Kij[0][11] = 0.997596; self.adTable6Kij[0][13] = 1.002529; self.adTable6Kij[0][14] = 0.982962; self.adTable6Kij[0][15] = 0.983565; self.adTable6Kij[0][16] = 0.982707; self.adTable6Kij[0][17] = 0.981849; self.adTable6Kij[0][18] = 0.980991;
        self.adTable6Kij[1][2] = 0.982361; self.adTable6Kij[1][3] = 1.007960; self.adTable6Kij[1][6] = 0.942596; self.adTable6Kij[1][7] = 1.032270;
        self.adTable6Kij[2][3] = 1.008510; self.adTable6Kij[2][6] = 1.007790; self.adTable6Kij[2][14] = 0.910183; self.adTable6Kij[2][15] = 0.895362; self.adTable6Kij[2][16] = 0.881152; self.adTable6Kij[2][17] = 0.867520; self.adTable6Kij[2][18] = 0.854406;
        self.adTable6Kij[3][4] = 0.986893; self.adTable6Kij[3][6] = 0.999969; self.adTable6Kij[3][7] = 1.020340;
        self.adTable6Kij[6][14] = 0.968130; self.adTable6Kij[6][15] = 0.962870; self.adTable6Kij[6][16] = 0.957828; self.adTable6Kij[6][17] = 0.952441; self.adTable6Kij[6][18] = 0.948338;
        
        self.adTable6Gij[0][2] = 0.807653; self.adTable6Gij[0][7] = 1.957310;
        self.adTable6Gij[1][2] = 0.982746; self.adTable6Gij[2][3] = 0.370296; self.adTable6Gij[2][5] = 1.673090;

    def paramdl(self):
        adTable5Mri = [16.0430, 28.0135, 44.0100, 30.0700, 44.0970, 18.0153, 34.0820, 2.0159, 28.0100, 31.9988, 58.1230, 58.1230, 72.1500, 72.1500, 86.1770, 100.2040, 114.2310, 128.2580, 142.2850, 4.0026, 39.9480]
        adTable5Ei = [151.318300, 99.737780, 241.960600, 244.166700, 298.118300, 514.015600, 296.355000, 26.957940, 105.534800, 122.766700, 324.068900, 337.638900, 365.599900, 370.682300, 402.636293, 427.722630, 450.325022, 470.840891, 489.558373, 2.610111, 119.629900]
        adTable5Ki = [0.4619255, 0.4479153, 0.4557489, 0.5279209, 0.5837490, 0.3825868, 0.4618263, 0.3514916, 0.4533894, 0.4186954, 0.6406937, 0.6341423, 0.6738577, 0.6798307, 0.7175118, 0.7525189, 0.7849550, 0.8152731, 0.8437826, 0.3589888, 0.4216551]
        adTable5Gi = [0.0, 0.027815, 0.189065, 0.079300, 0.141239, 0.332500, 0.088500, 0.034369, 0.038953, 0.021000, 0.256692, 0.281835, 0.332267, 0.366911, 0.289731, 0.337542, 0.383381, 0.427354, 0.469659, 0.0, 0.0]
        
        self.adTable5Qi = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Fi = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Si = [0.0] * NUMBEROFCOMPONENTS
        self.adTable5Wi = [0.0] * NUMBEROFCOMPONENTS

        self.adTable5Qi[2] = 0.690000; self.adTable5Qi[5] = 1.067750; self.adTable5Qi[6] = 0.633276
        self.adTable5Fi[7] = 1.0000
        self.adTable5Si[5] = 1.5822; self.adTable5Si[6] = 0.3900
        self.adTable5Wi[5] = 1.0000
        
        for j in range(self.iNCC - 1, -1, -1):
            self.dMri[j] = adTable5Mri[self.aiCID[j]]
            self.dKi[j] = adTable5Ki[self.aiCID[j]]
        for j in range(self.iNCC):
            self.dGi[j] = adTable5Gi[self.aiCID[j]]
            self.dEi[j] = adTable5Ei[self.aiCID[j]]
        for j in range(self.iNCC):
            self.dQi[j] = self.adTable5Qi[self.aiCID[j]]
            self.dFi[j] = 0.0
            if self.aiCID[j] == 7: self.dFi[j] = self.adTable5Fi[7]
            self.dSi[j] = self.adTable5Si[self.aiCID[j]]
            self.dWi[j] = self.adTable5Wi[self.aiCID[j]]

        for j in range(self.iNCC):
            for k in range(j, self.iNCC):
                self.dUij[j][k] = self.adTable6Uij[self.aiCID[j]][self.aiCID[k]]
                self.dKij[j][k] = self.adTable6Kij[self.aiCID[j]][self.aiCID[k]]
                self.dEij[j][k] = self.adTable6Eij[self.aiCID[j]][self.aiCID[k]]
                self.dGij[j][k] = self.adTable6Gij[self.aiCID[j]][self.aiCID[k]]

    def chardl(self, ptAGA10):
        tmfrac = sum(self.dXi[:self.iNCC])
        self.dXi = [x / tmfrac for x in self.dXi[:self.iNCC]]
        self.adBcoef = [0.0] * 18
        k5p0, k2p5, u5p0, u2p5, self.dW, q1p0, self.dF = 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
        
        ptAGA10.dMrx = sum(self.dXi[j] * self.dMri[j] for j in range(self.iNCC))
        
        for i in range(self.iNCC):
            k2p5 += self.dXi[i] * self.dKi[i] ** 2.5
            u2p5 += self.dXi[i] * self.dEi[i] ** 2.5
            self.dW += self.dXi[i] * self.dGi[i]
            q1p0 += self.dXi[i] * self.dQi[i]
            self.dF += self.dXi[i] ** 2 * self.dFi[i]

            for j in range(i, self.iNCC):
                Xij = 2.0 * self.dXi[i] * self.dXi[j] if i != j else self.dXi[i] * self.dXi[j]
                
                if self.dKij[i][j] != 1.0:
                    k5p0 += Xij * (self.dKij[i][j]**5 - 1.0) * (self.dKi[i]**5 * self.dKi[j]**5)**0.5
                if self.dUij[i][j] != 1.0:
                    u5p0 += Xij * (self.dUij[i][j]**5 - 1.0) * (self.dEi[i]**5 * self.dEi[j]**5)**0.5
                if self.dGij[i][j] != 1.0:
                    self.dW += Xij * (self.dGij[i][j] - 1.0) * ((self.dGi[i] + self.dGi[j]) / 2.0)
                
                Eij = self.dEij[i][j] * math.sqrt(self.dEi[i] * self.dEi[j])
                Gij = self.dGij[i][j] * (self.dGi[i] + self.dGi[j]) / 2.0
                s3 = Xij * (self.dKi[i]**3 * self.dKi[j]**3)**0.5

                self.adBcoef[0] += s3; self.adBcoef[1] += s3 * math.sqrt(Eij)
                self.adBcoef[2] += s3 * Eij; self.adBcoef[3] += s3 * Eij**3.5
                self.adBcoef[4] += s3 * Gij / math.sqrt(Eij); self.adBcoef[5] += s3 * Gij * Eij**4.5
                self.adBcoef[6] += s3 * self.dQi[i] * self.dQi[j] * math.sqrt(Eij)
                self.adBcoef[7] += s3 * self.dSi[i] * self.dSi[j] * Eij**7.5
                self.adBcoef[8] += s3 * self.dSi[i] * self.dSi[j] * Eij**9.5
                self.adBcoef[9] += s3 * self.dWi[i] * self.dWi[j] * Eij**6.0
                self.adBcoef[10] += s3 * self.dWi[i] * self.dWi[j] * Eij**12.0
                self.adBcoef[11] += s3 * self.dWi[i] * self.dWi[j] * Eij**12.5
                self.adBcoef[12] += s3 * self.dFi[i] * self.dFi[j] / Eij**6.0
                self.adBcoef[13] += s3 * Eij**2.0; self.adBcoef[14] += s3 * Eij**3.0
                self.adBcoef[15] += s3 * self.dQi[i] * self.dQi[j] * Eij**2.0
                self.adBcoef[16] += s3 * Eij**2.0; self.adBcoef[17] += s3 * Eij**11.0

        for i in range(18):
            self.adBcoef[i] *= self.adAn[i]

        self.dKp3 = (k5p0 + k2p5**2)**0.6
        self.dU = (u5p0 + u2p5**2)**0.2
        self.dQp2 = q1p0**2
    
    def bvir(self):
        t = self.dT
        self.dB = self.ddBdT = self.dd2BdT2 = 0.0
        
        Bx = [0.0] * 18
        
        Bx[0] = self.adBcoef[0]
        Bx[1] = self.adBcoef[1] / math.sqrt(t)
        Bx[2] = self.adBcoef[2] / t
        Bx[3] = self.adBcoef[3] / t**3.5
        Bx[4] = self.adBcoef[4] * math.sqrt(t)
        Bx[5] = self.adBcoef[5] / t**4.5
        Bx[6] = self.adBcoef[6] / math.sqrt(t)
        Bx[7] = self.adBcoef[7] / t**7.5
        Bx[8] = self.adBcoef[8] / t**9.5
        Bx[9] = self.adBcoef[9] / t**6.0
        Bx[10] = self.adBcoef[10] / t**12.0
        Bx[11] = self.adBcoef[11] / t**12.5
        Bx[12] = self.adBcoef[12] * t**6.0
        Bx[13] = self.adBcoef[13] / t**2.0
        Bx[14] = self.adBcoef[14] / t**3.0
        Bx[15] = self.adBcoef[15] / t**2.0
        Bx[16] = self.adBcoef[16] / t**2.0
        Bx[17] = self.adBcoef[17] / t**11.0
        
        self.dB = sum(Bx)

        for i in range(18):
            if self.adUn[i] != 0: Bx[i] *= self.adUn[i]
        self.ddBdT = -sum([Bx[i] / self.dT for i in range(18) if self.adUn[i] != 0])
        
        for i in range(18):
            if self.adUn[i] != 0 and self.adUn[i] != -1: Bx[i] *= (self.adUn[i] + 1)
        self.dd2BdT2 = sum([Bx[i] / self.dT**2 for i in range(18) if self.adUn[i] != 0 and self.adUn[i] != -1])

    def temp(self):
        self.bvir()
        tr = self.dT / self.dU
        tr0p5, tr1p5, tr2p0, tr3p0, tr4p0, tr5p0, tr6p0 = math.sqrt(tr), tr**1.5, tr**2, tr**3, tr**4, tr**5, tr**6
        tr7p0, tr8p0, tr9p0, tr11p0, tr13p0, tr21p0, tr22p0, tr23p0 = tr**7, tr**8, tr**9, tr**11, tr**13, tr**21, tr**22, tr**23
        
        self.adFn[12] = self.adAn[12] * self.dF * tr6p0
        self.adFn[13] = self.adAn[13] / tr2p0; self.adFn[14] = self.adAn[14] / tr3p0
        self.adFn[15] = self.adAn[15] * self.dQp2 / tr2p0; self.adFn[16] = self.adAn[16] / tr2p0
        self.adFn[17] = self.adAn[17] / tr11p0; self.adFn[18] = self.adAn[18] * tr0p5
        self.adFn[19] = self.adAn[19] / tr0p5; self.adFn[20] = self.adAn[20]
        self.adFn[21] = self.adAn[21] / tr4p0; self.adFn[22] = self.adAn[22] / tr6p0
        self.adFn[23] = self.adAn[23] / tr21p0; self.adFn[24] = self.adAn[24] * self.dW / tr23p0
        self.adFn[25] = self.adAn[25] * self.dQp2 / tr22p0; self.adFn[26] = self.adAn[26] * self.dF * tr
        self.adFn[27] = self.adAn[27] * self.dQp2 * tr0p5; self.adFn[28] = self.adAn[28] * self.dW / tr7p0
        self.adFn[29] = self.adAn[29] * self.dF * tr; self.adFn[30] = self.adAn[30] / tr6p0
        self.adFn[31] = self.adAn[31] * self.dW / tr4p0; self.adFn[32] = self.adAn[32] * self.dW / tr
        self.adFn[33] = self.adAn[33] * self.dW / tr9p0; self.adFn[34] = self.adAn[34] * self.dF * tr13p0
        self.adFn[35] = self.adAn[35] / tr21p0; self.adFn[36] = self.adAn[36] * self.dQp2 / tr8p0
        self.adFn[37] = self.adAn[37] * tr0p5; self.adFn[38] = self.adAn[38]
        self.adFn[39] = self.adAn[39] / tr2p0; self.adFn[40] = self.adAn[40] / tr7p0
        self.adFn[41] = self.adAn[41] * self.dQp2 / tr9p0; self.adFn[42] = self.adAn[42] / tr22p0
        self.adFn[43] = self.adAn[43] / tr23p0; self.adFn[44] = self.adAn[44] / tr
        self.adFn[45] = self.adAn[45] / tr9p0; self.adFn[46] = self.adAn[46] * self.dQp2 / tr3p0
        self.adFn[47] = self.adAn[47] / tr8p0; self.adFn[48] = self.adAn[48] * self.dQp2 / tr23p0
        self.adFn[49] = self.adAn[49] / tr1p5; self.adFn[50] = self.adAn[50] * self.dW / tr5p0
        self.adFn[51] = self.adAn[51] * self.dQp2 * tr0p5; self.adFn[52] = self.adAn[52] / tr4p0
        self.adFn[53] = self.adAn[53] * self.dW / tr7p0; self.adFn[54] = self.adAn[54] / tr3p0
        self.adFn[55] = self.adAn[55] * self.dW; self.adFn[56] = self.adAn[56] / tr
        self.adFn[57] = self.adAn[57] * self.dQp2

    def ddetail(self, ptAGA10):
        imax = 150
        epsp = 1.0e-6; epsr = 1.0e-6; epsmin = 1.0e-7
        self.dRho = 0.0
        self.braket(ptAGA10)
        
        if ptAGA10.lStatus in [MAX_NUM_OF_ITERATIONS_EXCEEDED, NEGATIVE_DENSITY_DERIVATIVE]:
            return
        
        x1, x2 = self.dRhoL, self.dRhoH
        x3 = x1
        y1, y2 = self.dPRhoL - self.dP, self.dPRhoH - self.dP
        y3 = y1
        delx = x1 - x2; delprv = delx
        
        for i in range(imax):
            if y2 * y3 > 0.0:
                x3, y3 = x1, y1
                delx, delprv = x1 - x2, delx
            
            if abs(y3) < abs(y2):
                x1 = x2
                x2 = x3
                x3 = x1
                y1 = y2
                y2 = y3
                y3 = y1

            delmin = epsmin * abs(x2)
            delbis = 0.5 * (x3 - x2)

            if abs(delprv) < delmin or abs(y1) < abs(y2):
                delx = delbis
                delprv = delbis
            else:
                if x3 != x1:
                    y2my3, y3my1, y1my2 = y2 - y3, y3 - y1, y1 - y2
                    xdenom = -(y1my2) * (y2my3) * (y3my1)
                    xnumer = x1 * y2 * y3 * y2my3 + x2 * y3 * y1 * y3my1 + x3 * y1 * y2 * y1my2 - x2 * xdenom
                else:
                    xnumer = (x2 - x1) * y2
                    xdenom = y1 - y2
                
                if 2.0 * abs(xnumer) < abs(delprv * xdenom):
                    delprv = delx
                    delx = xnumer / xdenom
                else:
                    delx = delbis
                    delprv = delbis
            
            if (abs(y2) < epsp * self.dP) and (abs(delx) < epsr * abs(x2)):
                self.dRho = x2 + delx
                return
            
            if abs(delx) < delmin:
                sgndel = delbis / abs(delbis) if delbis != 0 else 1.0
                delx = 1.0000009 * sgndel * delmin
                delprv = delx
            
            boundn = delx * (x2 + delx - x3)
            if boundn > 0.0:
                delx = delbis
                delprv = delbis
            
            x1, y1 = x2, y2
            x2 += delx
            self.pdetail(x2)
            y2 = self.dPCalc - self.dP
        
        ptAGA10.lStatus = MAX_NUM_OF_ITERATIONS_EXCEEDED
        self.dRho = x2

    def braket(self, ptAGA10):
        imax = 200
        rho1, p1 = 0.0, 0.0
        rhomax = 1.0 / self.dKp3
        if self.dT > 1.2593 * self.dU: rhomax = 20.0 * rhomax
        videal = RGASKJ * self.dT / self.dP

        if abs(self.dB) < (0.167 * videal):
            rho2 = 0.95 / (videal + self.dB)
        else:
            rho2 = 1.15 / videal
        del_rho = rho2 / 20.0
        
        for it in range(imax):
            if rho2 > rhomax and ptAGA10.lStatus != MAX_DENSITY_IN_BRAKET_EXCEEDED:
                ptAGA10.lStatus = MAX_DENSITY_IN_BRAKET_EXCEEDED
                del_rho = 0.01 * (rhomax - rho1) + (self.dP / (RGASKJ * self.dT)) / 20.0
                rho2 = rho1 + del_rho
                continue
            
            self.pdetail(rho2)
            p2 = self.dPCalc
            
            if p2 > self.dP:
                self.dRhoL, self.dPRhoL = rho1, p1
                self.dRhoH, self.dPRhoH = rho2, p2
                ptAGA10.lStatus = NORMAL
                return
            elif p2 > p1:
                if ptAGA10.lStatus == MAX_DENSITY_IN_BRAKET_EXCEEDED: del_rho *= 2.0
                rho1, p1 = rho2, p2
                rho2 = rho1 + del_rho
                continue
            else:
                ptAGA10.lStatus = NEGATIVE_DENSITY_DERIVATIVE
                self.dRho = rho1
                return
        
        ptAGA10.lStatus = MAX_NUM_OF_ITERATIONS_EXCEEDED
        self.dRho = rho2

    def pdetail(self, dD):
        self.dPCalc = self.zdetail(dD) * dD * RGASKJ * self.dT

    def zdetail(self, d):
        D1 = self.dKp3 * d; D2 = D1**2; D3 = D1**3; D4 = D1**4; D5 = D1**5; D6 = D1**6
        D7 = D1**7; D8 = D1**8; D9 = D1**9
        exp1, exp2, exp3, exp4 = math.exp(-D1), math.exp(-D2), math.exp(-D3), math.exp(-D4)
        
        self.dZ = 1.0 + self.dB * d \
        + self.adFn[12] * D1 * (exp3 - 1.0 - 3.0 * D3 * exp3) \
        + (self.adFn[13] + self.adFn[14] + self.adFn[15]) * D1 * (exp2 - 1.0 - 2.0 * D2 * exp2) \
        + (self.adFn[16] + self.adFn[17]) * D1 * (exp4 - 1.0 - 4.0 * D4 * exp4) \
        + (self.adFn[18] + self.adFn[19]) * D2 * 2.0 \
        + (self.adFn[20] + self.adFn[21] + self.adFn[22]) * D2 * (2.0 - 2.0 * D2) * exp2 \
        + (self.adFn[23] + self.adFn[24] + self.adFn[25]) * D2 * (2.0 - 4.0 * D4) * exp4 \
        + self.adFn[26] * D2 * (2.0 - 4.0 * D4) * exp4 \
        + self.adFn[27] * D3 * 3.0 \
        + (self.adFn[28] + self.adFn[29]) * D3 * (3.0 - D1) * exp1 \
        + (self.adFn[30] + self.adFn[31]) * D3 * (3.0 - 2.0 * D2) * exp2 \
        + (self.adFn[32] + self.adFn[33]) * D3 * (3.0 - 3.0 * D3) * exp3 \
        + (self.adFn[34] + self.adFn[35] + self.adFn[36]) * D3 * (3.0 - 4.0 * D4) * exp4 \
        + (self.adFn[37] + self.adFn[38]) * D4 * 4.0 \
        + (self.adFn[39] + self.adFn[40] + self.adFn[41]) * D4 * (4.0 - 2.0 * D2) * exp2 \
        + (self.adFn[42] + self.adFn[43]) * D4 * (4.0 - 4.0 * D4) * exp4 \
        + self.adFn[44] * D5 * 5.0 \
        + (self.adFn[45] + self.adFn[46]) * D5 * (5.0 - 2.0 * D2) * exp2 \
        + (self.adFn[47] + self.adFn[48]) * D5 * (5.0 - 4.0 * D4) * exp4 \
        + self.adFn[49] * D6 * 6.0 \
        + self.adFn[50] * D6 * (6.0 - 2.0 * D2) * exp2 \
        + self.adFn[51] * D7 * 7.0 \
        + self.adFn[52] * D7 * (7.0 - 2.0 * D2) * exp2 \
        + self.adFn[53] * D8 * (8.0 - D1) * exp1 \
        + (self.adFn[54] + self.adFn[55]) * D8 * (8.0 - 2.0 * D2) * exp2 \
        + (self.adFn[56] + self.adFn[57]) * D9 * (9.0 - 2.0 * D2) * exp2
        
        return self.dZ

    def dZdT(self, d):
        
        D1 = self.dKp3 * d; D2 = D1**2; D3 = D1**3; D4 = D1**4; D5 = D1**5; D6 = D1**6
        D7 = D1**7; D8 = D1**8; D9 = D1**9
        exp1, exp2, exp3, exp4 = math.exp(-D1), math.exp(-D2), math.exp(-D3), math.exp(-D4)
        
        for i in range(12, 58):
            self.fx[i] = (self.adFn[i] * self.adUn[i] * D1) / self.dT if self.adUn[i] and self.adFn[i] else 0.0

        self.ddZdT = d * self.ddBdT
        if self.dF: self.ddZdT += self.fx[12] * (1.0 - (1.0 - 3.0 * D3) * exp3)
        tmp = (1.0 - 2.0 * D2) * exp2
        self.ddZdT += self.fx[13] * (1.0 - tmp)
        self.ddZdT += self.fx[14] * (1.0 - tmp)
        self.ddZdT += self.fx[15] * (1.0 - tmp)
        tmp = (1.0 - 4.0 * D4) * exp4
        self.ddZdT += self.fx[16] * (1.0 - tmp)
        self.ddZdT += self.fx[17] * (1.0 - tmp)
        
        self.ddZdT -= (self.fx[18] + self.fx[19]) * D1 * 2.0
        self.ddZdT -= (self.fx[21] + self.fx[22]) * D1 * (2.0 - 2.0 * D2) * exp2
        self.ddZdT -= (self.fx[23] + self.fx[24] + self.fx[25]) * D1 * (2.0 - 4.0 * D4) * exp4
        self.ddZdT -= self.fx[26] * D1 * (2.0 - 4.0 * D4) * exp4
        self.ddZdT -= self.fx[27] * D2 * 3.0
        self.ddZdT -= (self.fx[28] + self.fx[29]) * D2 * (3.0 - D1) * exp1
        self.ddZdT -= (self.fx[30] + self.fx[31]) * D2 * (3.0 - 2.0 * D2) * exp2
        self.ddZdT -= (self.fx[32] + self.fx[33]) * D2 * (3.0 - 3.0 * D3) * exp3
        self.ddZdT -= (self.fx[34] + self.fx[35] + self.fx[36]) * D2 * (3.0 - 4.0 * D4) * exp4
        self.ddZdT -= (self.fx[37] + self.fx[38]) * D3 * 4.0
        self.ddZdT -= (self.fx[39] + self.fx[40] + self.fx[41]) * D3 * (4.0 - 2.0 * D2) * exp2
        self.ddZdT -= (self.fx[42] + self.fx[43]) * D3 * (4.0 - 4.0 * D4) * exp4
        self.ddZdT -= self.fx[44] * D4 * 5.0
        self.ddZdT -= (self.fx[45] + self.fx[46]) * D4 * (5.0 - 2.0 * D2) * exp2
        self.ddZdT -= (self.fx[47] + self.fx[48]) * D4 * (5.0 - 4.0 * D4) * exp4
        self.ddZdT -= self.fx[49] * D5 * 6.0
        self.ddZdT -= self.fx[50] * D5 * (6.0 - 2.0 * D2) * exp2
        self.ddZdT -= self.fx[51] * D6 * 7.0
        self.ddZdT -= self.fx[52] * D6 * (7.0 - 2.0 * D2) * exp2
        self.ddZdT -= self.fx[53] * D7 * (8.0 - D1) * exp1
        self.ddZdT -= (self.fx[54] + self.fx[55]) * D7 * (8.0 - 2.0 * D2) * exp2
        self.ddZdT -= (self.fx[56] + self.fx[57]) * D8 * (9.0 - 2.0 * D2) * exp2

        return self.ddZdT

    def d2ZdT2(self, d):
        
        D1 = self.dKp3 * d; D2 = D1**2; D3 = D1**3; D4 = D1**4; D5 = D1**5; D6 = D1**6
        D7 = D1**7; D8 = D1**8; D9 = D1**9
        exp1, exp2, exp3, exp4 = math.exp(-D1), math.exp(-D2), math.exp(-D3), math.exp(-D4)
        
        for i in range(12, 58):
            self.fx[i] = (self.adFn[i] * D1 * self.adUn[i] * (self.adUn[i] + 1.0)) / (self.dT**2) if self.adUn[i] and self.adFn[i] else 0.0

        self.dd2ZdT2 = d * self.dd2BdT2
        if self.dF: self.dd2ZdT2 += self.fx[12] * (-1.0 + (1.0 - 3.0 * D3) * exp3)
        tmp = (1.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += self.fx[13] * (-1.0 + tmp)
        self.dd2ZdT2 += self.fx[14] * (-1.0 + tmp)
        self.dd2ZdT2 += self.fx[15] * (-1.0 + tmp)
        tmp = (1.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += self.fx[16] * (-1.0 + tmp)
        self.dd2ZdT2 += self.fx[17] * (-1.0 + tmp)

        self.dd2ZdT2 += (self.fx[18] + self.fx[19]) * D1 * 2.0
        self.dd2ZdT2 += (self.fx[21] + self.fx[22]) * D1 * (2.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += (self.fx[23] + self.fx[24] + self.fx[25]) * D1 * (2.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += self.fx[26] * D1 * (2.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += self.fx[27] * D2 * 3.0
        self.dd2ZdT2 += (self.fx[28] + self.fx[29]) * D2 * (3.0 - D1) * exp1
        self.dd2ZdT2 += (self.fx[30] + self.fx[31]) * D2 * (3.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += (self.fx[32] + self.fx[33]) * D2 * (3.0 - 3.0 * D3) * exp3
        self.dd2ZdT2 += (self.fx[34] + self.fx[35] + self.fx[36]) * D2 * (3.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += (self.fx[37] + self.fx[38]) * D3 * 4.0
        self.dd2ZdT2 += (self.fx[39] + self.fx[40] + self.fx[41]) * D3 * (4.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += (self.fx[42] + self.fx[43]) * D3 * (4.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += self.fx[44] * D4 * 5.0
        self.dd2ZdT2 += (self.fx[45] + self.fx[46]) * D4 * (5.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += (self.fx[47] + self.fx[48]) * D4 * (5.0 - 4.0 * D4) * exp4
        self.dd2ZdT2 += self.fx[49] * D5 * 6.0
        self.dd2ZdT2 += self.fx[50] * D5 * (6.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += self.fx[51] * D6 * 7.0
        self.dd2ZdT2 += self.fx[52] * D6 * (7.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += self.fx[53] * D7 * (8.0 - D1) * exp1
        self.dd2ZdT2 += (self.fx[54] + self.fx[55]) * D7 * (8.0 - 2.0 * D2) * exp2
        self.dd2ZdT2 += (self.fx[56] + self.fx[57]) * D8 * (9.0 - 2.0 * D2) * exp2

        return self.dd2ZdT2
    
    def dZdD(self, d):
        temp, temp1, temp2, temp3 = 0.0, 0.0, 0.0, 0.0
        D1 = self.dKp3 * d;
        D2 = D1**2; 
        D3 = D1**3;
        D4 = D1**4
        D5 = D1**5;
        D6 = D1**6;
        D7 = D1**7;
        D8 = D1**8;
        D9 = D1**9
        exp1 = math.exp(-D1)
        exp2 = math.exp(-D2)
        exp3 = math.exp(-D3)
        exp4 = math.exp(-D4)
        
        for i in range(12, 58):
            self.fx[i] = self.adFn[i]
        
        self.ddZdD = self.dB / self.dKp3
        
        if self.dF:
            temp1 = -9.0 * D3 * exp3; temp2 = (1.0 - 3.0 * D3) * exp3; temp3 = -temp2 * 3.0 * D6
            temp = temp1 + temp2 + temp3
            self.ddZdD += -self.fx[12] + self.fx[12] * temp
        
        temp1 = -4.0 * D2 * exp2; temp2 = (1.0 - 2.0 * D2) * exp2; temp3 = -temp2 * 2.0 * D2
        temp = temp1 + temp2 + temp3
        self.ddZdD += -self.fx[13] + self.fx[13] * temp
        self.ddZdD += -self.fx[14] + self.fx[14] * temp
        self.ddZdD += -self.fx[15] + self.fx[15] * temp
        
        temp1 = -16.0 * D4 * exp4; temp2 = (1.0 - 4.0 * D4) * exp4; temp3 = -temp2 * 4.0 * D4
        temp = temp1 + temp2 + temp3
        self.ddZdD += -self.fx[16] + self.fx[16] * temp
        self.ddZdD += -self.fx[17] + self.fx[17] * temp
        
        temp = 4.0 * D1
        self.ddZdD += self.fx[18] * temp
        self.ddZdD += self.fx[19] * temp

        temp1 = -4.0 * D3 * exp2; temp2 = (2.0 - 2.0 * D2) * 2.0 * D1 * exp2; temp3 = -temp2 * D2
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[20] * temp; self.ddZdD += self.fx[21] * temp; self.ddZdD += self.fx[22] * temp
        
        temp1 = -16.0 * D5 * exp4; temp2 = (2.0 - 4.0 * D4) * 2.0 * D1 * exp4; temp3 = -temp2 * 2.0 * D4
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[23] * temp; self.ddZdD += self.fx[24] * temp
        self.ddZdD += self.fx[25] * temp; self.ddZdD += self.fx[26] * temp
        
        temp = 9.0 * D2; self.ddZdD += self.fx[27] * temp
        
        temp = -D3 * exp1 + (3.0 - D1) * 3.0 * D2 * exp1; temp -= (3.0 - D1) * D3 * exp1
        self.ddZdD += self.fx[28] * temp; self.ddZdD += self.fx[29] * temp

        temp1 = -4.0 * D4 * exp2; temp2 = (3.0 - 2.0 * D2) * 3.0 * D2 * exp2; temp3 = -(3.0 - 2.0 * D2) * 2.0 * D4 * exp2
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[30] * temp; self.ddZdD += self.fx[31] * temp

        temp1 = -9.0 * D5 * exp3; temp2 = (3.0 - 3.0 * D3) * 3.0 * D2 * exp3; temp3 = -(3.0 - 3.0 * D3) * 3.0 * D5 * exp3
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[32] * temp; self.ddZdD += self.fx[33] * temp
        
        temp1 = -16.0 * D6 * exp4; temp2 = (3.0 - 4.0 * D4) * 3.0 * D2 * exp4; temp3 = -(3.0 - 4.0 * D4) * D6 * 4.0 * exp4
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[34] * temp; self.ddZdD += self.fx[35] * temp; self.ddZdD += self.fx[36] * temp
        
        temp = 16.0 * D3; self.ddZdD += self.fx[37] * temp; self.ddZdD += self.fx[38] * temp
        
        temp1 = -4.0 * D5 * exp2; temp2 = (4.0 - 2.0 * D2) * 4.0 * D3 * exp2; temp3 = -(4.0 - 2.0 * D2) * 2.0 * D5 * exp2
        temp = temp1 + temp2 + temp3
        self.ddZdD += self.fx[39] * temp; self.ddZdD += self.fx[40] * temp; self.ddZdD += self.fx[41] * temp
        
        temp = -16.0 * D7 * exp4 + (4.0 - 4.0 * D4) * 4.0 * D3 * exp4; temp -= (4.0 - 4.0 * D4) * D7 * 4.0 * exp4
        self.ddZdD += self.fx[42] * temp; self.ddZdD += self.fx[43] * temp
        
        temp = 25.0 * D4; self.ddZdD += self.fx[44] * temp
        
        temp = -4.0 * D6 * exp2 + (5.0 - 2.0 * D2) * 5.0 * D4 * exp2; temp -= (5.0 - 2.0 * D2) * D6 * 2.0 * exp2
        self.ddZdD += self.fx[45] * temp; self.ddZdD += self.fx[46] * temp
        
        temp = -16.0 * D8 * exp4 + (5.0 - 4.0 * D4) * 5.0 * D4 * exp4; temp -= (5.0 - 4.0 * D4) * D8 * 4.0 * exp4
        self.ddZdD += self.fx[47] * temp; self.ddZdD += self.fx[48] * temp

        temp = 36.0 * D5; self.ddZdD += self.fx[49] * temp
        
        temp = -4.0 * D7 * exp2 + (6.0 - 2.0 * D2) * 6.0 * D5 * exp2; temp -= (6.0 - 2.0 * D2) * D7 * 2.0 * exp2
        self.ddZdD += self.fx[50] * temp
        
        temp = 49.0 * D6; self.ddZdD += self.fx[51] * temp
        
        temp = -4.0 * D8 * exp2 + (7.0 - 2.0 * D2) * 7.0 * D6 * exp2; temp -= (7.0 - 2.0 * D2) * D8 * 2.0 * exp2
        self.ddZdD += self.fx[52] * temp
        
        temp = -1.0 * D8 * exp1 + (8.0 - D1) * 8.0 * D7 * exp1; temp -= (8.0 - D1) * D8 * exp1
        self.ddZdD += self.fx[53] * temp
        
        temp = -4.0 * D1 * D8 * exp2 + (8.0 - 2.0 * D2) * 8.0 * D7 * exp2; temp -= (8.0 - 2.0 * D2) * D8 * 2.0 * D1 * exp2
        self.ddZdD += self.fx[54] * temp; self.ddZdD += self.fx[55] * temp
        
        temp = -4.0 * D2 * D8 * exp2 + (9.0 - 2.0 * D2) * 9.0 * D8 * exp2; temp -= (9.0 - 2.0 * D2) * D2 * D8 * 2.0 * exp2
        self.ddZdD += self.fx[56] * temp; self.ddZdD += self.fx[57] * temp
        
        self.ddZdD *= self.dKp3
        return self.ddZdD

    def relativedensity(self, ptAGA10):
        dMWair = 28.96256
        dBX = -0.12527 + 5.91e-4 * ptAGA10.dTb - 6.62e-7 * ptAGA10.dTb**2
        dZa = 1.0 + (dBX * self.dP) / (RGASKJ * ptAGA10.dTb)
        ptAGA10.dRD_Ideal = ptAGA10.dMrx / dMWair
        ptAGA10.dRD_Real = ptAGA10.dRD_Ideal * (dZa / ptAGA10.dZb) if ptAGA10.dZb != 0 else 0.0

class Therm:
    def __init__(self):
        self.dSi = 0.0
        self.dTold = 0.0
        self.dMrxold = 0.0
        self.dPdD = 0.0
        self.dPdT = 0.0

    def Run(self, ptAGA10, ptD):
        ptD.Run(ptAGA10)
        ptD.dZdD(ptAGA10.dDf)
        self.CprCvrHS(ptAGA10, ptD)
        
        ptAGA10.dk = ptAGA10.dCp / ptAGA10.dCv if ptAGA10.dCv != 0 else 0.0
        
        c = (ptAGA10.dk * RGAS * 1000.0 * ptAGA10.dTf / ptAGA10.dMrx) * (ptAGA10.dZf + ptAGA10.dDf * ptD.ddZdD) if ptAGA10.dMrx != 0 else 0.0
        ptAGA10.dSOS = math.sqrt(c) if c >= 0 else 0.0
        ptAGA10.dKappa = (c * ptAGA10.dRhof) / ptAGA10.dPf if ptAGA10.dPf != 0 else 0.0

    def CpiMolar(self, ptAGA10):
        Cp = 0.0
        T = ptAGA10.dTf
        for i in range(NUMBEROFCOMPONENTS):
            if ptAGA10.adMixture[i] <= 0.0: continue
            
            Cpx = 0.0
            DT = ThermConstants[i][CoefficientList.coefD] / T
            FT = ThermConstants[i][CoefficientList.coefF] / T
            HT = ThermConstants[i][CoefficientList.coefH] / T
            JT = ThermConstants[i][CoefficientList.coefJ] / T
            Dx, Fx, Hx, Jx = DT / math.sinh(DT), FT / math.cosh(FT), HT / math.sinh(HT), JT / math.cosh(JT)
            
            Cpx += ThermConstants[i][CoefficientList.coefB]
            Cpx += ThermConstants[i][CoefficientList.coefC] * Dx**2
            Cpx += ThermConstants[i][CoefficientList.coefE] * Fx**2
            Cpx += ThermConstants[i][CoefficientList.coefG] * Hx**2
            Cpx += ThermConstants[i][CoefficientList.coefI] * Jx**2
            Cp += Cpx * ptAGA10.adMixture[i]
        
        return Cp * CalTH

    def Ho(self, ptAGA10):
        H, T = 0.0, ptAGA10.dTf
        for i in range(NUMBEROFCOMPONENTS):
            if ptAGA10.adMixture[i] <= 0.0: continue
            Hx = 0.0
            DT = ThermConstants[i][CoefficientList.coefD] / T; FT = ThermConstants[i][CoefficientList.coefF] / T
            HT = ThermConstants[i][CoefficientList.coefH] / T; JT = ThermConstants[i][CoefficientList.coefJ] / T
            cothDT, tanhFT, cothHT, tanhJT = (math.cosh(DT)/math.sinh(DT) if math.sinh(DT) != 0 else 0), math.tanh(FT), (math.cosh(HT)/math.sinh(HT) if math.sinh(HT) != 0 else 0), math.tanh(JT)
            
            Hx += ThermConstants[i][CoefficientList.coefA] + ThermConstants[i][CoefficientList.coefB] * T
            Hx += ThermConstants[i][CoefficientList.coefC] * ThermConstants[i][CoefficientList.coefD] * cothDT
            Hx -= ThermConstants[i][CoefficientList.coefE] * ThermConstants[i][CoefficientList.coefF] * tanhFT
            Hx += ThermConstants[i][CoefficientList.coefG] * ThermConstants[i][CoefficientList.coefH] * cothHT
            Hx -= ThermConstants[i][CoefficientList.coefI] * ThermConstants[i][CoefficientList.coefJ] * tanhJT
            H += Hx * ptAGA10.adMixture[i]
        return H * CalTH / ptAGA10.dMrx * 1e3 if ptAGA10.dMrx != 0 else 0.0

    def So(self, ptAGA10):
        S, T, Smixing = 0.0, ptAGA10.dTf, 0.0
        for i in range(NUMBEROFCOMPONENTS):
            if ptAGA10.adMixture[i] <= 0.0: continue
            Sx = 0.0
            DT = ThermConstants[i][CoefficientList.coefD] / T; FT = ThermConstants[i][CoefficientList.coefF] / T
            HT = ThermConstants[i][CoefficientList.coefH] / T; JT = ThermConstants[i][CoefficientList.coefJ] / T
            
            if math.sinh(DT) != 0 and math.cosh(FT) != 0 and math.sinh(HT) != 0 and math.cosh(JT) != 0:
                Sx += ThermConstants[i][CoefficientList.coefK] + ThermConstants[i][CoefficientList.coefB] * math.log(T)
                Sx += ThermConstants[i][CoefficientList.coefC] * (DT * (math.cosh(DT)/math.sinh(DT)) - math.log(math.sinh(DT)))
                Sx -= ThermConstants[i][CoefficientList.coefE] * (FT * math.tanh(FT) - math.log(math.cosh(FT)))
                Sx += ThermConstants[i][CoefficientList.coefG] * (HT * (math.cosh(HT)/math.sinh(HT)) - math.log(math.sinh(HT)))
                Sx -= ThermConstants[i][CoefficientList.coefI] * (JT * math.tanh(JT) - math.log(math.cosh(JT)))
            S += Sx * ptAGA10.adMixture[i]
        
        S *= CalTH
        for i in range(NUMBEROFCOMPONENTS):
            if ptAGA10.adMixture[i] > 0: Smixing += ptAGA10.adMixture[i] * math.log(ptAGA10.adMixture[i])
        S += Smixing * -RGAS
        return S / ptAGA10.dMrx * 1e3 if ptAGA10.dMrx != 0 else 0.0

    def CprCvrHS(self, ptAGA10, ptD):
        Cvinc, Hinc, Sinc = 0.0, 0.0, 0.0
        Cp_ideal = self.CpiMolar(ptAGA10)
        ptAGA10.dHo = self.Ho(ptAGA10)
        Si = self.So(ptAGA10)
        ptAGA10.dCpi = (Cp_ideal * 1000.0) / ptAGA10.dMrx if ptAGA10.dMrx != 0 else 0.0

        for i in range(GK_points):
            x = ptAGA10.dDf * (1.0 + GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Hinc += GK_weight[i] * ptD.ddZdT / x
                Cvinc += GK_weight[i] * (2.0 * ptD.ddZdT + ptAGA10.dTf * ptD.dd2ZdT2) / x
                Sinc += GK_weight[i] * (ptD.dZ + ptAGA10.dTf * ptD.ddZdT - 1.0) / x
            x = ptAGA10.dDf * (1.0 - GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Hinc += GK_weight[i] * ptD.ddZdT / x
                Cvinc += GK_weight[i] * (2.0 * ptD.ddZdT + ptAGA10.dTf * ptD.dd2ZdT2) / x
                Sinc += GK_weight[i] * (ptD.dZ + ptAGA10.dTf * ptD.ddZdT - 1.0) / x
        
        ptD.zdetail(ptAGA10.dDf); ptD.dZdT(ptAGA10.dDf); ptD.d2ZdT2(ptAGA10.dDf)
        Cvr = Cp_ideal - RGAS * (1.0 + ptAGA10.dTf * Cvinc * 0.5 * ptAGA10.dDf)
        a = (ptAGA10.dZf + ptAGA10.dTf * ptD.ddZdT)
        b = (ptAGA10.dZf + ptAGA10.dDf * ptD.ddZdD)
        self.dPdT = RGAS * ptAGA10.dDf * a
        self.dPdD = RGAS * ptAGA10.dTf * b
        Cpr = Cvr + RGAS * ((a * a) / b) if b != 0 else Cvr
        Cpr /= ptAGA10.dMrx; Cvr /= ptAGA10.dMrx
        
        ptAGA10.dCv = Cvr * 1000.0; ptAGA10.dCp = Cpr * 1000.0
        ptAGA10.dH = ptAGA10.dHo + 1000.0 * RGAS * ptAGA10.dTf * (ptAGA10.dZf - 1.0 - ptAGA10.dTf * Hinc * 0.5 * ptAGA10.dDf) / ptAGA10.dMrx
        ptAGA10.dS = Si - 1000.0 * RGAS * (math.log(ptAGA10.dPf / 101325.0) - math.log(ptAGA10.dZf) + Sinc * 0.5 * ptAGA10.dDf) / ptAGA10.dMrx

    def H(self, ptAGA10, ptD):
        Hinc, x = 0.0, 0.0
        ptAGA10.dHo = self.Ho(ptAGA10)
        for i in range(GK_points):
            x = ptAGA10.dDf * (1.0 + GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Hinc += GK_weight[i] * ptD.ddZdT / x
            if i == 10: break
            x = ptAGA10.dDf * (1.0 - GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Hinc += GK_weight[i] * ptD.ddZdT / x
        ptD.zdetail(ptAGA10.dDf); ptD.dZdT(ptAGA10.dDf); ptD.d2ZdT2(ptAGA10.dDf)
        ptAGA10.dH = ptAGA10.dHo + 1000.0 * RGAS * ptAGA10.dTf * (ptAGA10.dZf - 1.0 - ptAGA10.dTf * Hinc * 0.5 * ptAGA10.dDf) / ptAGA10.dMrx if ptAGA10.dMrx != 0 else 0.0
        return ptAGA10.dH

    def S(self, ptAGA10, ptD):
        Sinc, x = 0.0, 0.0
        for i in range(GK_points):
            x = ptAGA10.dDf * (1.0 + GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Sinc += GK_weight[i] * (ptD.dZ + ptAGA10.dTf * ptD.ddZdT - 1.0) / x
            if i == 10: break
            x = ptAGA10.dDf * (1.0 - GK_root[i]) / 2.0
            if x != 0:
                ptD.zdetail(x); ptD.dZdT(x); ptD.d2ZdT2(x)
                Sinc += GK_weight[i] * (ptD.dZ + ptAGA10.dTf * ptD.ddZdT - 1.0) / x
        ptD.zdetail(ptAGA10.dDf); ptD.dZdT(ptAGA10.dDf); ptD.d2ZdT2(ptAGA10.dDf)
        if ptAGA10.dTf != self.dTold or ptAGA10.dMrx != self.dMrxold:
            self.dSi = self.So(ptAGA10); self.dTold = ptAGA10.dTf; self.dMrxold = ptAGA10.dMrx
        ptAGA10.dS = self.dSi - 1000.0 * RGAS * (math.log(ptAGA10.dPf / 101325.0) - math.log(ptAGA10.dZf) + Sinc * 0.5 * ptAGA10.dDf) / ptAGA10.dMrx if ptAGA10.dMrx != 0 else 0.0
        return ptAGA10.dS

    def HS_Mode(self, ptAGA10, ptD, H, S, bGuess):
        s0, h0 = S, H
        if bGuess: 
            t1, px = ptAGA10.dTf, ptAGA10.dPf
            pmax = px*2
            pmin = px*0.1
            tmax = t1* 1.5
            tmin = t1 * 0.67
        else: 
            t1, px = 273.15, 1013250.0
            pmax, pmin = P_MAX, 10000.0
            tmax, tmin = T_MAX, T_MIN
        
        t2 = t1 + 10.0; 
        tolerance = 0.001
        
        ptAGA10.dTf, ptAGA10.dPf = t1, px
        ptD.Run(ptAGA10)
        h1 = self.H(ptAGA10, ptD) - h0
        
        for i in range(MAX_NUM_OF_ITERATIONS):
            ptAGA10.dTf = t2
            p1, p2 = px, px * 0.1
            ptAGA10.dPf = p1
            ptD.Run(ptAGA10)
            s1 = self.S(ptAGA10, ptD) - s0
            
            for j in range(MAX_NUM_OF_ITERATIONS):
                ptAGA10.dPf = p2
                ptD.Run(ptAGA10)
                s2 = self.S(ptAGA10, ptD) - s0
                delta2 = abs(s1 - s2) / abs(s0) if s0!=0 else float('inf')
                if delta2 < tolerance: break
                p0 = p2
                p2 = (p1 * s2 - p2 * s1) / (s2 - s1) if (s2 - s1) != 0 else p2
                if p2 <= pmin: p2 = pmin
                if p2 >= pmax: p2 = pmax
                p1, s1 = p0, s2
            
            if j >= MAX_NUM_OF_ITERATIONS-1: ptAGA10.lStatus = MAX_NUM_OF_ITERATIONS_EXCEEDED
            h2 = self.H(ptAGA10, ptD) - h0
            delta1 = abs(h1 - h2) / abs(h0) if h0!=0 else float('inf')
            if delta1 < tolerance and i > 0: break
            t0 = t2
            t2 = (t1 * h2 - t2 * h1) / (h2 - h1) if (h2-h1) != 0 else t2
            if t2 >= tmax: t2 = tmax
            if t2 <= tmin:
                t2 = t0 + 10.0; ptAGA10.dTf = t2; ptD.Run(ptAGA10); h2 = self.H(ptAGA10, ptD) - h0
            t1, h1 = t0, h2
        if i >= MAX_NUM_OF_ITERATIONS-1: ptAGA10.lStatus = MAX_NUM_OF_ITERATIONS_EXCEEDED

# Region: Global Instances and Main Functions
# -----------------------------------------------------------------------------

ptDetail = None
ptTherm = None

def AGA10_Init():
    global ptDetail, ptTherm
    try:
        ptDetail = Detail()
        ptTherm = Therm()
        return AGA10_INITIALIZED
    except Exception:
        return MEMORY_ALLOCATION_ERROR

def AGA10_UnInit():
    global ptDetail, ptTherm
    ptDetail = None
    ptTherm = None
    return 0

def SOS(ptAGA10):
    global ptDetail, ptTherm
    if ptDetail is None or ptTherm is None:
        AGA10_UnInit()
        AGA10_Init()
    ptTherm.Run(ptAGA10, ptDetail)
    ptAGA10.dCstar = 0.0
    return ptAGA10.dSOS

def Crit(ptAGA10, dPlenumVelocity):
    global ptDetail, ptTherm
    if ptDetail is None or ptTherm is None:
        AGA10_UnInit()
        if AGA10_Init() != AGA10_INITIALIZED:
            ptAGA10.lStatus = MEMORY_ALLOCATION_ERROR
            return 0.0
    ptTherm.Run(ptAGA10, ptDetail)
    DH = (ptAGA10.dSOS**2 - dPlenumVelocity**2) / 2.0
    S, H, R, P, Z, T = ptAGA10.dS, ptAGA10.dH, ptAGA10.dRhof, ptAGA10.dPf, ptAGA10.dZf, ptAGA10.dTf
    DDH, tolerance = 10.0, 1.0
    for i in range(1, MAX_NUM_OF_ITERATIONS):
        ptTherm.HS_Mode(ptAGA10, ptDetail, H - DH, S, True)
        ptTherm.Run(ptAGA10, ptDetail)
        DDH = DH
        DH = (ptAGA10.dSOS**2 - dPlenumVelocity**2) / 2.0
        if abs(DDH - DH) < tolerance: break
    ptAGA10.dCstar = (ptAGA10.dRhof * ptAGA10.dSOS) / math.sqrt(R * P * Z) if (R*P*Z) > 0 else 0.0
    ptAGA10.dPf, ptAGA10.dTf = P, T
    ptTherm.Run(ptAGA10, ptDetail)
    return ptAGA10.dCstar

def Cperf(ptAGA10):
    k = ptAGA10.dKappa
    if k <= 1.0: return 0.0
    root = 2.0 / (k + 1.0)
    exponent = (k + 1.0) / (k - 1.0)
    return math.sqrt(k * pow(root, exponent))

def CRi(ptAGA10):
    return Cperf(ptAGA10) / math.sqrt(ptAGA10.dZf) if ptAGA10.dZf > 0 else 0.0



if __name__ == "__main__":

    Test = AGA10Struct()
    Test.dPf = 101560
    Test.dTf = 273.15
    Test.dPb = 101325.0
    Test.dTb = 287.15
    Test.adMixture[gascomp.XiC1]=90.6724/100.; #//methane
    Test.adMixture[gascomp.XiN2]=3.1284/100; #//nitrogen
    Test.adMixture[gascomp.XiCO2]=0.467/100; #//CO2
    Test.adMixture[gascomp.XiC2]=4.5279/100; #//ethane
    Test.adMixture[gascomp.XiC3]=0.8280/100; #//propan
    Test.adMixture[gascomp.XiH2O]=0; #//H2O
    Test.adMixture[gascomp.XiH2S]=0; #//H2s
    Test.adMixture[gascomp.XiH2]=0; #//hidrogen
    Test.adMixture[gascomp.XiCO]=0; #//CO
    Test.adMixture[gascomp.XiO2]=0; #//oxygen
    Test.adMixture[gascomp.XiIC4]=0.1037/100; #//i-butan
    Test.adMixture[gascomp.XiNC4]=0.1563/100; #//n-butan
    Test.adMixture[gascomp.XiIC5]=0.0321/100; #//i-pentan
    Test.adMixture[gascomp.XiNC5]=0.0443/100; #//n-pentan
    Test.adMixture[gascomp.XiNC6]=0.0393/100; #//n-hexan
    Test.adMixture[gascomp.XiNC7]=0; #//n-heptan
    Test.adMixture[gascomp.XiNC8]=0; #//n-octan
    Test.adMixture[gascomp.XiNC9]=0; #//n-nonan
    Test.adMixture[gascomp.XiNC10]=0; #//n-decan
    Test.adMixture[gascomp.XiHe]=0; #//helum
    Test.adMixture[gascomp.XiAr]=0;   #//argon
    SOS(Test)
    Crit(Test, 0)
    
    print(f"dMrx = {Test.dMrx:.6f}")
    print(f"dZb = {Test.dZb:.6f}")
    print(f"dZf = {Test.dZf:.6f}")
    print(f"dFpv = {Test.dFpv:.6f}")
    print(f"dDb = {Test.dDb:.6f}")
    print(f"dDf = {Test.dDf:.6f}")
    print(f"dRhob = {Test.dRhob:.6f}")
    print(f"dRhof = {Test.dRhof:.6f}")
    print(f"dRD_Ideal = {Test.dRD_Ideal:.6f}")
    print(f"dRD_Real = {Test.dRD_Real:.6f}")
    print(f"dHo = {Test.dHo:.6f}")
    print(f"dH = {Test.dH:.6f}")
    print(f"dS = {Test.dS:.6f}")
    print(f"dCpi = {Test.dCpi:.6f}")
    print(f"dCp = {Test.dCp:.6f}")
    print(f"dCv = {Test.dCv:.6f}")
    print(f"dk = {Test.dk:.6f}")
    print(f"dKappa = {Test.dKappa:.6f}")
    print(f"dSOS = {Test.dSOS:.6f}")
    print(f"dCstar = {Test.dCstar:.6f}")
