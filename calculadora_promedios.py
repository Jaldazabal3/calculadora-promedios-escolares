def ingresar_calificaciones():
  asignaturas = []
  notas = []
  continuar = True
  while continuar:
    asignatura = input('Introduce la asignatura:')
    asignaturas.append(asignatura)
    pidiendo_nota = True
    while pidiendo_nota:
      nota = input('Introduce la calificación:')
      try:
        nota = float(nota)
        if nota >= 0 and nota <=10:
          notas.append(nota)
          pidiendo_nota = False
        else:
          print('La nota tiene que ser un número entre 0 y 10')
      except:
        print('La nota tiene que ser un número entre 0 y 10')
    pidiendo_continuar = True
    while pidiendo_continuar:
      continuar_respuesta = input('Asignatura introducida correctamente. Añadir otra? (y/n)')
      if continuar_respuesta == 'y':
        pidiendo_continuar = False
      elif continuar_respuesta == 'n':
        return asignaturas, notas
      else:
        print('Debes responder y para SI o n para NO')

      




def calcular_promedio(calificaciones):
  pass


def determinar_estado(calificaciones, umbral):
  pass

def encontrar_extremos(calificaciones):
  pass


def main():
  resultado = ingresar_calificaciones()
  print(resultado)

if __name__ == "__main__":
  main()

