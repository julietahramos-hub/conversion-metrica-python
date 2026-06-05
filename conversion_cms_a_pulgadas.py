#Paso1: Solicitar al usuario las medidas de la pieza del mueble en centimetros
medida_cms = float(input("Por favor, ingrese las medidas de la pieza del mueble en centimetros: "))


#Paso2: Convertir las meddidas de cms a pulgadas
medida_en_pulgadas = medida_cms / 2.54

#Paso3: Mostrar las medidas convertidas en pulgadas al usuario
print("Las medidas en pulgadas de la pieza ingresada son: ", medida_en_pulgadas)

