import pandas as pd
df = pd.read_csv("ds_inquilinos_ruido.csv")
print("Filas y columnas:", df.shape)
print("Edad promedio:", round(pd.to_numeric(df["edad"], errors="coerce").mean(), 1))
