import pandas as pd
df = pd.read_csv("icd/inquilinos_vscode/ds_inquilinos_ruido.csv")
print("Filas y columnas:", df.shape)
print("Edad promedio:", round(pd.to_numeric(df["edad"], errors="coerce").mean(), 1))

# (21) ¿Cual es la renta media de cada nivel de educacion?

# Importar libreria para graficar
import matplotlib.pyplot as plt

# Convertir los textos en NaN
df["presupuesto_renta"] = pd.to_numeric(df["presupuesto_renta"], errors="coerce")

# Convertir todos los valores minusculas en nivel de educacion
df["nivel_educativo"] = df["nivel_educativo"].str.lower()

# Obtener media de cada nivel educativo
means = df.groupby("nivel_educativo")["presupuesto_renta"].mean().round(2)
print(means)

# Armar grafica de codigo de barras
ax = means.plot.bar(x='nivel_educativo', y=means, legend=False, rot=0, color='steelblue')
plt.title('Presupuesto de renta por nivel educativo')
plt.xlabel('Nivel educativo')
plt.ylabel('Presupuesto')
plt.tight_layout()

# Guardar grafica
plt.savefig("icd/inquilinos_vscode/figuras/p21.png", dpi=300, bbox_inches="tight")