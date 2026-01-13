import pandas as pd
from io import StringIO

from solCode_mixture import run_from_table as run_mixture
from solCode_pureGas import run_from_table as run_pure

# Include values here, T[°C] P[bar] n_NaCL [mol/kg] y_CO2 [gas molar fraction] y_CH4 [gas molar fraction]
dados = """
7   20  0   0.5   0.5
"""

tabela = pd.read_csv(StringIO(dados), sep=r"\s+", header=None)
tabela.columns = ["T", "P", "n_NaCl", "y_co2g", "y_ch4g"]

# Choose the most suitable routine
if (tabela["y_co2g"].eq(0).any()) or (tabela["y_ch4g"].eq(0).any()):
    print(">>> Detectado gás puro → usando rotina solCode_pureGas")
    results = run_pure(tabela)
else:
    print(">>> Detectada mistura → usando rotina solCode_mixture")
    results = run_mixture(tabela)

# Print results
print("Temp [°C] | Pressure [bar] | x_CO2 [%]  | x_CH4 [%] | molal CO2 [mol/kg H2O]")
print("--------------------------------------------------------------------------------")
for row in results:
    print(f"{row['Temperature [°C]']:>10.2f} | {row['Pressure [bar]']:>14.2f} | {row['x_CO2 [%]']:10.4f} | {row['x_CH4 [%]']:9.4f} | {row['molal [mol CO2 / kg H2O]']:>14.4f}")

# Export results if needed
# print("CO2 copy-paste")
# for row in results:
#     print(f"{row['x_CO2 [%]']:10.4f}")
#
# print("\nCH4 copy-paste")
# for row in results:
#     print(f"{row['x_CH4 [%]']:10.4f}")
#
# print("\nCO2 molal copy-paste")
# for row in results:
#     print(f"{row['molal [mol CO2 / kg H2O]']:10.4f}")
