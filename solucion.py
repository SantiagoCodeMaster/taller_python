import pandas as pd
import csv

# utilizamos una clase para hacer un patron de diseño Singleton
class Taller:

    def __init__(self, ruta_archivo,nombre,ingreso):
        self.ruta_archivo = ruta_archivo
        self.df = None   # atributo para guardar el DataFrame
        self.nombre = nombre
        self.ingreso = ingreso

    def leer_archivo(self):

        with open(self.ruta_archivo, mode="r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)

            filas = []

            for fila in lector:
                filas.append(fila)

        # guardamos el DataFrame en el objeto
        self.df = pd.read_csv(self.ruta_archivo)

        print(self.df)
        print("\n")

    def cada_cliente(self):

        num_clientes = self.df.shape[0]

        print(f"Punto número 1 = Cantidad total de clientes registrados: {num_clientes}\n")

    def atributos_cliente(self):
        clientes_info = self.df[['nombre', 'edad', 'ingreso', 'ciudad']]

        print("Punto número 2: ")
        print(clientes_info)
        print("\n")

    def explicacion(self):
        text = ("La estructura de datos "
                "final para la base de clientes es una lista de diccionarios."
                " Inicialmente, los datos se leen desde un archivo CSV y se estructuran en un DataFrame de Pandas, "
                "lo cual nos permite manipular la información en un formato tabular (filas y columnas) "
                "Al convertir este DataFrame a diccionarios, ocurre una traducción directa:"
                " los encabezados de las columnas del DataFrame se convierten en las claves  del diccionario, "
                "y los datos registrados en cada fila se convierten en los valores  asociados a esas claves."
                " De esta forma, cada diccionario dentro de la lista representa "
                "el registro completo e independiente de un solo cliente.")

        print("Punto número 3: ")
        print(text)
        print("\n")

    def limpiar_nombre(self):

        def limpiar_texto(nombre):
            if isinstance(nombre, str):
                return ' '.join(nombre.split()).title()
            return nombre

        self.df['nombre'] = self.df['nombre'].apply(limpiar_texto)

        print("Punto número 4: ")
        print(self.df['nombre'])
        print("\n")

    def ciudad_normalizada(self):
        def normalizar_ciudad(ciudad):
            if isinstance(ciudad, str):
                return ' '.join(ciudad.split()).title()
            return ciudad

        self.df['ciudad'] = self.df['ciudad'].apply(normalizar_ciudad)

        print("Punto número 5: ")
        print(self.df.head())
        print("\n")

    def ingresos_clasificados(self):

        def clasificar_ingreso(ingreso):

            if ingreso < 2100000:
                return 'Bajo'

            elif 2100000 <= ingreso <= 4800000:
                return 'Medio'

            else:
                return 'Alto'

        self.df['clasificacion_ingreso'] = self.df['ingreso'].apply(clasificar_ingreso)

        print("Punto número 6:")
        print(self.df[['nombre', 'ingreso', 'clasificacion_ingreso']])
        print("\n")

    def edades_clasificadas(self):

        def clasificar_edad(edad):

            if edad < 18:
                return 'Menor de edad'

            elif 18 <= edad <= 59:
                return 'Adulto'

            else:
                return 'Adulto mayor'

        self.df['clasificacion_edad'] = self.df['edad'].apply(clasificar_edad)

        print("Punto número 7:")
        print(self.df[['nombre', 'edad', 'clasificacion_edad']])
        print("\n")

    def clasificacion_clientes(self):

        def clasificar_cliente(cliente):

            # Convertir activo a booleano si viene como texto
            if isinstance(cliente['activo'], str):
                es_activo = cliente['activo'].lower() == 'true'
            else:
                es_activo = cliente['activo']

            if es_activo and cliente['clasificacion_ingreso'] == 'Alto' and cliente['edad'] > 40:
                return 'Cliente prioritario'

            elif es_activo and cliente['clasificacion_ingreso'] == 'Medio':
                return 'Cliente en seguimiento'

            elif not es_activo:
                return 'Cliente inactivo'

            else:
                return 'Cliente estándar'

        self.df['categoria_cliente'] = self.df.apply(clasificar_cliente, axis=1)

        print("Punto número 8:")
        print(self.df[['nombre', 'edad', 'clasificacion_ingreso', 'activo', 'categoria_cliente']])
        print("\n")

    def procesar_clientes(self):

        def procesar_cliente(cliente):
            return {
                'id': cliente['id'],
                'nombre_limpio': cliente['nombre'],
                'ciudad_limpia': cliente['ciudad'],
                'categoria_edad': cliente['clasificacion_edad'],
                'categoria_ingreso': cliente['clasificacion_ingreso'],
                'categoria_cliente': cliente['categoria_cliente']
            }

        clientes_procesados = self.df.apply(procesar_cliente, axis=1).tolist()

        print("Punto número 9:")

        # Mostrar primeros 5 clientes
        for i, cliente_dict in enumerate(clientes_procesados[:5]):
            print(f"Cliente {i + 1}: {cliente_dict}")

        print("\n")

        nombres_limpios = list(
            map(lambda cliente: cliente['nombre_limpio'], clientes_procesados)
        )

        print("Nombres limpios de todos los clientes:")
        print(nombres_limpios)
        print("\n")

    def procesar_clientes2(self):

        def procesar_cliente(cliente):
            return {
                'id': cliente['id'],
                'nombre_limpio': cliente['nombre'],
                'ciudad_limpia': cliente['ciudad'],
                'categoria_edad': cliente['clasificacion_edad'],
                'categoria_ingreso': cliente['clasificacion_ingreso'],
                'categoria_cliente': cliente['categoria_cliente']
            }

        # Procesar todos los clientes y guardarlos en una nueva lista
        self.clientes_procesados = self.df.apply(
            procesar_cliente,
            axis=1
        ).tolist()

        print("Punto número 10:")

        # Mostrar los primeros 5 clientes procesados
        for i, cliente in enumerate(self.clientes_procesados[:5]):
            print(f"Cliente {i + 1}: {cliente}")

        print("\n")

    def nombres_limpios_clientes(self):

        nombres_limpios = list(

            map(

                lambda cliente: cliente['nombre_limpio'],

                self.clientes_procesados
            )
        )

        print("Punto número 11:")
        print("Nombres limpios de todos los clientes:")

        for nombre in nombres_limpios:
            print(f" - {nombre}")

        print("\n")

    def clientes_activos(self):

        clientes_activos = list(

            filter(

                lambda cliente:

                cliente['activo'].lower() == 'true'

                if isinstance(cliente['activo'], str)

                else cliente['activo'],

                self.df.to_dict('records')
            )
        )

        print("Punto número 12:")
        print("Clientes activos:")

        for cliente in clientes_activos:
            print(f" - {cliente['nombre']}")

        print("\n")

    def clientes_alto_ingreso(self):

        clientes_alto_ingreso = [

            cliente

            for cliente in self.clientes_procesados

            if cliente['categoria_ingreso'] == 'Alto'
        ]

        print("Punto número 13:")
        print("Clientes con ingreso superior a $4.800.000:")

        for cliente in clientes_alto_ingreso:
            print(
                f" - {cliente['nombre_limpio']} "
                f"(Ingreso: {cliente['categoria_ingreso']})"
            )

        print("\n")

    def total_compras_clientes(self):

        def calcular_total_compras(compras_str):

            if pd.isna(compras_str) or not compras_str:
                return 0

            try:
                # Separar las compras y sumar los valores
                return sum(map(int, compras_str.split('|')))

            except ValueError:
                return 0

        clientes_total_compras = [

            {
                'nombre': cliente['nombre'],
                'total_compras': calcular_total_compras(cliente['compras'])
            }

            for _, cliente in self.df.iterrows()
        ]

        print("Punto número 14:")
        print("Clientes con total de compras:")

        for cliente in clientes_total_compras:
            print(
                f" - {cliente['nombre']}: "
                f"{cliente['total_compras']}"
            )

        print("\n")

    def cantidad_por_categoria(self):

        categorias = self.df['categoria_cliente'].value_counts()

        print("Punto número 15:")
        print("Cantidad de clientes por categoría final:")

        for categoria, cantidad in categorias.items():
            print(f" - {categoria}: {cantidad}")

        print("\n")

    def promedio_ingresos(self):

        promedio = self.df['ingreso'].mean()

        print("Punto número 16:")
        print(
            f"El promedio de ingresos de todos los clientes es: "
            f"{promedio:.2f}"
        )

        print("\n")

    def cliente_mayor_ingreso(self):

        cliente = self.df.loc[self.df['ingreso'].idxmax()]

        print("Punto número 17:")
        print("Cliente con mayor ingreso:")

        print(
            f" - {cliente['nombre']} "
            f"(Ingreso: {cliente['ingreso']})"
        )

        print("\n")

    def cliente_mayor_compras(self):

        def calcular_total_compras(compras_str):

            if pd.isna(compras_str) or not compras_str:
                return 0

            try:
                return sum(map(int, compras_str.split('|')))

            except ValueError:
                return 0

        # Crear columna con el total de compras
        self.df['total_compras'] = self.df['compras'].apply(
            calcular_total_compras
        )

        # Obtener cliente con mayor total de compras
        cliente = self.df.loc[self.df['total_compras'].idxmax()]

        print("Punto número 18:")
        print("Cliente con mayor valor total de compras:")

        print(
            f" - {cliente['nombre']} "
            f"(Total compras: {cliente['total_compras']})"
        )

        print("\n")

    def respuesta19(self):
        text = "El dataset  estaba ciertamente un poco desorganizado. Lo cual se hacía más difícil el tema para poder organizar los datos, Porque sobre todo digamos que habían espacios innecesarios y también mayúsculas en tipo ciudad, que hacían que no se reflejara bien claramente con los  puntos que se solucionaron pues prácticamente fueron clave para poder ver una mejor entrega del mismo dataset puntos que se solucionaron pues prácticamente fueron clave para poder ver una mejor entrega del mismo dataset"
        print("Punto número 19:")
        print(text)
    def respuesta20(self):
        text = "Para clasificar los clientes utilicé principalmente tres factores: el nivel de ingresos, la edad y si el cliente se encontraba activo o no dentro del sistema.Con base en eso, los clientes con ingresos altos, mayores de 40 años y que además estaban activos fueron clasificados como clientes prioritarios. Los clientes activos con ingresos medios quedaron en seguimiento, mientras que los clientes inactivos se clasificaron como clientes inactivos. El resto de clientes quedaron dentro de una categoría estándar."
        print("Punto número 20:")
        print(text)

    def respuesta21(self):
        text = "Considero prioritario a Esteban Rios porque cumple con varias características importantes dentro del análisis. Tiene un ingreso alto, se encuentra activo y además registra un valor considerable en compras. Este tipo de cliente representa un mayor valor para la empresa, por lo que sería importante mantener su satisfacción y fidelización."
        print("Punto número 21:")
        print(text)

    def respuesta21(self):
        text ="Una mejora que propondría para el sistema de clasificación sería incluir más variables además del ingreso y la edad. Por ejemplo, se podría tener en cuenta la frecuencia de compras, el valor promedio de consumo, la antigüedad del cliente o incluso su comportamiento de pagos. De esa forma la clasificación sería más precisa y permitiría entender mejor el perfil real de cada cliente."
        print("Punto número 22:")
        print(text)


ruta = r"C:\Users\USUARIO\Desktop\pyhton\taller_pyhton\dataset_taller_version_08.csv"

solucion = Taller(ruta ,"   juan   perez   ",100000)

solucion.leer_archivo()

# 1. Imprima la cantidad total de clientes registrados en el dataset.
solucion.cada_cliente()

#2.  para cada cliente: nombre, edad, ingreso y ciudad.
solucion.atributos_cliente()

#3.Explique en una celda Markdown
# qué tipo de estructura de datos es clientes
# y qué representa cada diccionario dentro de la lista.
solucion.explicacion()

#4.Implemente una función llamada limpiar_nombre(nombre). La función debe eliminar espacios innecesarios y convertir el nombre a formato título.
solucion.limpiar_nombre()

#5. Implemente una función llamada normalizar_ciudad(ciudad). La función debe eliminar espacios innecesarios y convertir la ciudad a formato título.
solucion.ciudad_normalizada()

#6.Construya funciones que permitan clasificar clientes utilizando estructuras condicionales if, elif y else. Las reglas de esta versión son:
#Función Reglas que debe implementar
#clasificar_ingreso(ingreso) Ingreso menor a $2.100.000: 'Bajo'
#Ingreso entre $2.100.000 y $4.800.000: 'Medio'
#Ingreso mayor a $4.800.000: 'Alto'

solucion.ingresos_clasificados()

#7.clasificar_edad(edad) Menor de 18 años: 'Menor de edad'
#Entre 18 y 59 años: 'Adulto'
#60 años o más: 'Adulto mayor'
solucion.edades_clasificadas()

#8. clasificar_cliente(cliente) Cliente activo, ingreso alto y edad mayor a 40 años: 'Cliente prioritario'
#Cliente activo e ingreso medio: 'Cliente en seguimiento'
#Cliente no activo: 'Cliente inactivo'
#Cualquier otro caso: 'Cliente estándar'
solucion.clasificacion_clientes()

#9. Implemente una función llamada procesar_cliente(cliente) que retorne un nuevo diccionario con las claves: id, nombre_limpio, ciudad_limpia, categoria_edad, categoria_ingreso y
#categoria_cliente.

solucion.procesar_clientes()

#10. Procese todos los clientes del dataset y almacene el resultado en una nueva lista llamada clientes_procesados.
solucion.procesar_clientes2()

#11. Use map() para obtener una lista con los nombres limpios de todos los clientes.
solucion.nombres_limpios_clientes()

#12. Use filter() y lambda para obtener únicamente los clientes activos.
solucion.clientes_activos()

#13. Use comprensión de listas para generar una lista con los clientes cuyo ingreso sea superior a $4.800.000.
solucion.clientes_alto_ingreso()

#14. Use comprensión de listas para crear una nueva estructura con nombre y total_compras, donde total_compras corresponde a la suma total de compras realizadas por cada cliente.
solucion.total_compras_clientes()

#15. Calcule cuántos clientes existen por categoría final.
solucion.cantidad_por_categoria()

#16. Calcule el promedio de ingresos de todos los clientes.
solucion.promedio_ingresos()

#17. Identifique el cliente con mayor ingreso.
solucion.cliente_mayor_ingreso()

#18. Identifique el cliente con mayor valor total de compras.
solucion.cliente_mayor_compras()

#19. ¿Qué problemas de calidad identificó en el dataset?
solucion.respuesta19()

#20. ¿Qué reglas utilizó para clasificar los clientes?
solucion.respuesta20()

#21. ¿Qué cliente considera prioritario y por qué?
solucion.respuesta21()

#22. ¿Qué mejora propondría para el sistema de clasificación?
solucion.respuesta21()