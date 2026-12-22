# EDA de 12,170 inquilinos: ¿cómo son los futuros compañeros de departamento?

Datos: ds_inquilinos_ruido.csv

## Pregunta 21

Desde desde eda_inquilinos, ¿Cual es la renta media de cada nivel de educacion?
Graficarlo en codigo de barras.

**Funciones**

* `pd.to_numeric(df["presupuesto_renta"], errors="coerce")`: Convertir todos
los valores de la columna "presupuesta_renta" en numerico y convertir
los textos en NaN.
* `df["nivel_educativo"].str.lower()`: Convertir todos los textos
en minusculas de la columna "nivel_educativo".
* `df.groupby("nivel_educativo")["presupuesto_renta"].mean().round(2)`:
Obtener la media de todos los valores de la columna "presupuesto_renta"
agrupados por "nivel_educativo". Adicionalmente, se redondea a solo
dos digitos.
* `means.plot.bar(x='nivel_educativo', y=means, legend=False, rot=0, color='steelblue')`:
Establece grafica de barras de medias, en eje "x" como "nivel_educativo",
en eje "y" como las medias, sin leyenda, sin grafica rotada y en color azul acero.