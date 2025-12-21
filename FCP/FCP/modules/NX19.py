"""
NX-19 Supercompressibility Calculator
Converted from ABB Totalflow Technical Bulletin 106

This module implements the NX-19 supercompressibility calculation
for natural gas flow measurement up to 1500 psia.
"""

import math
from typing import Optional, Tuple

# Constants
R = 10.7316  # Universal gas constant (psia·ft³)/(lb-mol·°R)


class NX19Calculator:
    """
    NX-19 Supercompressibility Calculator
    
    Implements the NX-19 standard for calculating supercompressibility
    factors in natural gas flow measurement.
    """
    
    def __init__(self):
        self.method_used = None
    
    def calculate_fpv(self, 
                     absolute_pressure: float, 
                     flowing_temperature: float, 
                     specific_gravity: float, 
                     co2_mol_fraction: float, 
                     n2_mol_fraction: float, 
                     ch4_mol_fraction: Optional[float] = None) -> float:
        """
        Calculate NX-19 supercompressibility factor (Fpv)
        
        Args:
            absolute_pressure: Absolute pressure in psia
            flowing_temperature: Flowing temperature in °F
            specific_gravity: Gas specific gravity
            co2_mol_fraction: CO2 mole fraction (0.0 to 1.0)
            n2_mol_fraction: N2 mole fraction (0.0 to 1.0)
            ch4_mol_fraction: CH4 mole fraction (optional, for methane method)
            
        Returns:
            Supercompressibility factor Fpv
            
        Raises:
            ValueError: If input parameters are invalid
        """
        # Validate input parameters
        self._validate_inputs(absolute_pressure, flowing_temperature, 
                             specific_gravity, co2_mol_fraction, n2_mol_fraction)
        
        # Calculate ft and fp based on composition
        ft, fp = self._calculate_ft_fp(specific_gravity, co2_mol_fraction, 
                                      n2_mol_fraction, ch4_mol_fraction)
        
        # Calculate adjusted pressure and temperature
        padj, tadj = self._calculate_adjusted_values(absolute_pressure, 
                                                   flowing_temperature, ft, fp)
        
        # Calculate dimensionless parameters
        pii, tau = self._calculate_dimensionless_parameters(padj, tadj)
        
        # Apply range limiting
        pii, tau = self._apply_range_limits(pii, tau, ft, fp)
        
        # Calculate intermediate variables
        m, n, b2 = self._calculate_intermediate_variables(pii, tau)
        
        # Calculate E factor
        e_factor = self._calculate_e_factor(pii, tau)
        
        # Calculate final Fpv
        fpv = self._calculate_final_fpv(pii, tau, m, n, b2, e_factor)
        
        return fpv
    
    def nx19_m6(self, fpv: float) -> Tuple[float, float]:
        """
        Calculate Z and Zb factors from Fpv (Method 6)
        
        Args:
            fpv: Supercompressibility factor from NX19 calculation
            
        Returns:
            Tuple of (Zb, Z) where:
            Zb: Base compressibility factor (assumed = 1)
            Z: Compressibility factor at flowing conditions
        """
        Zb = 1.0  # Base compressibility factor
        Z = 1.0 / (fpv ** 2)  # Compressibility factor at flowing conditions
        
        return Zb, Z
    
    def nx19_m7(self, pressure: float, base_pressure: float, 
                temperature: float, base_temperature: float, 
                z: float, zb: float) -> float:
        """
        Calculate Volume Conversion Factor (CV) (Method 7)
        
        Args:
            pressure: Flowing pressure in psia
            base_pressure: Base pressure in psia
            temperature: Flowing temperature in °F
            base_temperature: Base temperature in °F
            z: Compressibility factor at flowing conditions
            zb: Base compressibility factor
            
        Returns:
            CV: Volume conversion factor
        """
        # Convert temperatures to Rankine
        T_rankine = temperature + 459.67
        Tb_rankine = base_temperature + 459.67
        
        CV = (pressure / base_pressure) * (Tb_rankine / T_rankine) * (zb / z)
        
        return CV
    
    def nx19_m8(self, pressure: float, temperature: float, specific_gravity: float) -> Tuple[float, float, float]:
        """
        Calculate density and air properties (Method 8)
        
        Args:
            pressure: Pressure in psia
            temperature: Temperature in °F
            specific_gravity: Gas specific gravity
            
        Returns:
            Tuple of (rho, Z_air, rho_air) where:
            rho_kg_m3: Gas density (kg/m3)
            Z_air: Air compressibility factor
            rho_air_kg_m3: Air density (kg/m3)
        """
        # Convert temperature to Rankine
        T_rankine = temperature + 459.67
        
        # Calculate air properties
        B_air_T = (-0.12527 + 5.91e-4 * temperature - 6.62e-7 * (temperature ** 2))
        Mr_air = 28.96256  # Molecular weight of air
        
        # Air density calculation
        rho_air = Mr_air / (((R * T_rankine) / pressure) + B_air_T)
        rho_air_kg_m3 = rho_air * 16.018463374
        
        # Air compressibility factor
        Z_air = (Mr_air * pressure) / (rho_air * R * T_rankine)
        
        # Gas density
        rho = specific_gravity * rho_air
        rho_kg_m3 = rho * 16.018463374

        return rho_kg_m3, Z_air, rho_air_kg_m3
    
    def _validate_inputs(self, pressure: float, temperature: float, gravity: float, co2: float, n2: float) -> None:
        """Validate input parameters"""
        if pressure <= 0:
            raise ValueError("Absolute pressure must be positive")
        if gravity <= 0:
            raise ValueError("Specific gravity must be positive")
        if not (0 <= co2 <= 1):
            raise ValueError("CO2 mole fraction must be between 0 and 1")
        if not (0 <= n2 <= 1):
            raise ValueError("N2 mole fraction must be between 0 and 1")
    
    def _calculate_ft_fp(self, gravity: float, co2: float, n2: float, ch4: Optional[float]) -> Tuple[float, float]:
        """
        Calculate ft and fp factors using appropriate method
        
        Returns:
            Tuple of (ft, fp) factors
        """
        # Determine which method to use
        use_methane_method = (gravity > 0.75 or co2 > 0.15 or n2 > 0.15)
        
        if use_methane_method:
            if ch4 is None:
                raise ValueError(
                    "Methane mole fraction required when using Methane Gravity Method. "
                    f"Conditions: gravity={gravity}, CO2={co2}, N2={n2}"
                )
            self.method_used = "Methane Gravity Method"
            return self._methane_gravity_method(gravity, co2, n2, ch4)
        else:
            self.method_used = "Standard Gravity Method"
            return self._standard_gravity_method(gravity, co2, n2)
    
    def _standard_gravity_method(self, gravity: float, co2: float, n2: float) -> Tuple[float, float]:
        """Calculate ft and fp using Standard Gravity Method"""
        co2_mol_percent = co2 * 100.0
        n2_mol_percent = n2 * 100.0
        
        fp = 156.47 / (160.8 - 7.22 * gravity + (co2_mol_percent - 0.392 * n2_mol_percent))
        ft = 226.29 / (99.15 + 211.9 * gravity - (co2_mol_percent + 1.681 * n2_mol_percent))
        
        return ft, fp
    
    def _methane_gravity_method(self, gravity: float, co2: float, n2: float, ch4: float) -> Tuple[float, float]:
        """Calculate ft and fp using Methane Gravity Method"""
        pc = (891.11 - 172.56 * gravity + 443.04 * co2 - 232.23 * n2 - 122.52 * ch4)
        fp = 671.4 / pc
        
        tc = (327.77 + 214.82 * gravity - 144.12 * co2 - 319.52 * n2 - 102.78 * ch4)
        ft = 359.46 / tc
        
        return ft, fp
    
    def _calculate_adjusted_values(self, pressure: float, temperature: float, ft: float, fp: float) -> Tuple[float, float]:
        """Calculate adjusted pressure and temperature"""
        padj = (pressure) * fp
        tadj = ((temperature + 460.0) * ft) - 460.0
        return padj, tadj
    
    def _calculate_dimensionless_parameters(self, padj: float, tadj: float) -> Tuple[float, float]:
        """Calculate dimensionless parameters pii and tau"""
        pii = (padj + 14.7) / 1000.0
        tau = (tadj + 460.0) / 500.0
        return pii, tau
    
    def _apply_range_limits(self, pii: float, tau: float, ft: float, fp: float) -> Tuple[float, float]:
        """Apply NX-19 range limits to parameters"""
        if fp < 0.00001:
            fp = 1.0
        if ft < 0.00001:
            ft = 1.0
        if tau < 0.84:
            tau = 0.84
        if pii < 0.0:
            pii = 0.0
        return pii, tau
    
    def _calculate_intermediate_variables(self, pii: float, tau: float) -> Tuple[float, float, float]:
        """Calculate intermediate variables m, n, and b2"""
        m = (0.0330378 * math.pow(tau, -2.0) - 0.0221323 * math.pow(tau, -3.0) +  0.0161353 * math.pow(tau, -5.0))
        
        n = (0.265827 * math.pow(tau, -2.0) +  0.0457697 * math.pow(tau, -4.0))
        n = (n - 0.133185 * math.pow(tau, -1.0)) / m
        
        b2 = (3.0 - m * math.pow(n, 2.0)) / (9.0 * m * math.pow(pii, 2.0))
        
        return m, n, b2
    
    def _calculate_e_factor(self, pii: float, tau: float) -> float:
        """Calculate E factor based on conditions"""
        if tau >= 1.09:
            return self._e_factor_case1(pii, tau)
        elif pii < 1.3:
            return self._e_factor_case2(pii, tau)
        else:
            return self._e_factor_case3(pii, tau)
    
    def _e_factor_case1(self, pii: float, tau: float) -> float:
        """Calculate E factor for tau >= 1.09"""
        e = 1.0 - 0.00075 * math.pow(pii, 2.3) * math.exp(-20.0 * (tau - 1.09))
        s1 = math.pow((2.17 + 1.4 * (math.pow((tau - 1.09), 0.5) - pii)), 2.0)
        e -= 0.0011 * math.pow((tau - 1.09), 0.5) * math.pow(pii, 2.0) * s1
        return e
    
    def _e_factor_case2(self, pii: float, tau: float) -> float:
        """Calculate E factor for pii < 1.3"""
        e = 1.0 - 0.00075 * math.pow(pii, 2.3) * (2.0 - math.exp(-20.0 * (1.09 - tau)))
        e -= 1.317 * math.pow((1.09 - tau), 4.0) * pii * (1.69 - math.pow(pii, 2.0))
        return e
    
    def _e_factor_case3(self, pii: float, tau: float) -> float:
        """Calculate E factor for other cases"""
        e34exp = 1.25 if tau >= 0.88 else 1.25 + 80.0 * math.pow((0.88 - tau), 2.0)
        
        e = 1.0 - 0.00075 * math.pow(pii, 2.3) * (2.0 - math.exp(-20.0 * (1.09 - tau)))
        
        e1 = (200.0 * math.pow((1.09 - tau), 6.0) - 0.03249 * (1.09 - tau) + 2.0167 * math.pow((1.09 - tau), 2.0) - 18.028 * math.pow((1.09 - tau), 3.0) + 42.844 * math.pow((1.09 - tau), 4.0))
        e1 *= 0.455
        e1 *= (pii - 1.3) * (1.69 * math.pow(2.0, e34exp) - math.pow(pii, 2.0))
        
        e += e1
        return e
    
    def _calculate_final_fpv(self, pii: float, tau: float, m: float, n: float,
                           b2: float, e: float) -> float:
        """Calculate final Fpv value"""
        b1 = (9.0 * n - 2.0 * m * math.pow(n, 3.0)) / (54.0 * m * math.pow(pii, 3.0))
        b1 -= e / (2.0 * m * math.pow(pii, 2.0))
        
        d = b1 + math.pow((math.pow(b1, 2.0) + math.pow(b2, 3.0)), 0.5)
        d = math.pow(d, (1.0 / 3.0))
        
        fpv = (b2 / d) - d + (n / (3 * pii))
        fpv = math.pow(fpv, 0.5)
        fpv /= (1.0 + (0.00132 / math.pow(tau, 3.25)))
        
        return fpv
    
    def get_method_used(self) -> str:
        """Get the calculation method used in last calculation"""
        return self.method_used or "No calculation performed yet"


# Example usage and test functions
def main():
    """Example usage of NX19Calculator with all methods"""
    calculator = NX19Calculator()
    
    print("NX-19 Supercompressibility Calculator - Complete Suite")
    print("=" * 55)
        
    # Example 1: Standard Gravity Method with all calculations
    print("\n1. Complete NX-19 Calculation (Standard Gravity Method):")
    print("-" * 55)
    
    # Base conditions
    base_pressure = 14.73  # psia
    base_temperature = 60.0  # °F
    
    # Input parameters
    pressure = 500.0  # psia
    temperature = 70.0  # °F
    specific_gravity = 0.6
    co2 = 0.0
    n2 = 0.0
    
    # Calculate Fpv
    fpv = calculator.calculate_fpv(pressure, temperature, specific_gravity, co2, n2)
    print(f"Fpv (Supercompressibility): {fpv:.6f}")
    
    # Calculate Z factors (Method 6)
    zb, z = calculator.nx19_m6(fpv)
    print(f"Zb (Base Compressibility): {zb:.6f}")
    print(f"Z (Compressibility): {z:.6f}")
    
    # Calculate Volume Conversion Factor (Method 7)
    cv = calculator.nx19_m7(pressure, base_pressure, temperature, base_temperature, z, zb)
    print(f"CV (Volume Conversion Factor): {cv:.6f}")
    
    # Calculate Density (Method 8)
    rho_kg_m3, Z_air, rho_air_kg_m3 = calculator.nx19_m8(pressure, temperature, specific_gravity)
    print(f"Air Density: {rho_air_kg_m3:.6f} kg/m3")
    print(f"Air Compressibility (Z_air): {Z_air:.6f}")
    print(f"Gas Density: {rho_kg_m3:.6f} kg/m3")
    print(f"\nCalculation Method: {calculator.get_method_used()}")
    


if __name__ == "__main__":
    main()