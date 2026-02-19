import pandas as pd
import random
from datetime import datetime, timedelta

# --- 1. BASES DE DATOS EXPANDIDAS ---

nombres_hombres = [
    # Originales
    "Carlos", "José", "Luis", "Miguel", "Antonio", "Jesús", "Pedro", "Manuel", "Jorge", 
    "Rafael", "Alejandro", "Eduardo", "Ramón", "Francisco", "Javier", "Daniel", "David", 
    "Gabriel", "Fernando", "Andrés", "Ricardo", "Roberto", "Héctor", "Julio", "Rubén",
    "Angel", "Gustavo", "Guillermo", "Franklin", "Víctor", "César", "Mario", "Alfredo",
    # Nuevos (60+)
    "Santiago", "Sebastián", "Matías", "Diego", "Samuel", "Leonardo", "Adrián", "Julián",
    "Mateo", "Nicolás", "Elias", "Tomás", "Alfonso", "Salvador", "Cristóbal", "Esteban",
    "Fabián", "Gilberto", "Humberto", "Ignacio", "Josué", "Kevin", "Lorenzo", "Martín",
    "Nelson", "Omar", "Pablo", "Quinto", "Raúl", "Saúl", "Teodoro", "Ulises", "Vicente",
    "Wilmer", "Xavier", "Yonaiker", "Zacarías", "Brayan", "Christopher", "Dylan", "Erick",
    "Felipe", "Gerardo", "Hugo", "Iván", "Jaime", "Kleber", "Lucas", "Marco", "Néstor",
    "Oscar", "Patricio", "Rogelio", "Sergio", "Tito", "Vladimir", "Walter", "Yorman",
    "Enderson", "Wuillian", "Kelvin", "Anderson", "Darwin", "Elvis", "Freddy", "Gregorio"
]

nombres_mujeres = [
    # Originales
    "María", "Carmen", "Ana", "Isabel", "Laura", "Daniela", "Patricia", "Elizabeth", 
    "Gabriela", "Andrea", "Rosa", "Luisa", "Elena", "Sofía", "Valentina", "Camila", 
    "Mariana", "Paola", "Claudia", "Karina", "Yulimar", "Dayana", "Yéssica", "Beatriz",
    # Nuevos (60+)
    "Antonella", "Valeria", "Victoria", "Lucía", "Fernanda", "Martina", "Catalina", "Julieta",
    "Ximena", "Samantha", "Sara", "Regina", "Renata", "Mónica", "Natalia", "Olivia",
    "Paula", "Raquel", "Silvia", "Teresa", "Ursula", "Verónica", "Wanda", "Xiomara",
    "Yolanda", "Zuleima", "Alba", "Bárbara", "Cecilia", "Diana", "Estefanía", "Fátima",
    "Gloria", "Hilda", "Inés", "Juana", "Katiuska", "Lilian", "Margarita", "Nora",
    "Ofelia", "Pilar", "Rocío", "Susana", "Tamara", "Vanesa", "Wendy", "Yurbia",
    "Zaida", "Amalia", "Belén", "Clara", "Dolores", "Eugenia", "Flor", "Gema", "Lisbeth",
    "Nayudel", "Yorgelis", "Franyelis", "Genesis", "Isabella", "Milagros", "Soledad"
]

apellidos = [
    # Originales
    "González", "Rodríguez", "Pérez", "Hernández", "García", "Martínez", "López", 
    "Sánchez", "Díaz", "Ramírez", "Fernández", "Gómez", "Torres", "Castillo", 
    "Rojas", "Mendoza", "Vargas", "Silva", "Flores", "Jiménez", "Rivero", 
    "Colmenarez", "Giménez", "Méndez", "Peña", "Rivas", "Salazar", "Brito",
    # Nuevos (60+)
    "Acosta", "Aguilar", "Alvarado", "Álvarez", "Araujo", "Arias", "Arroyo", "Avila",
    "Barreto", "Barrios", "Beltrán", "Benítez", "Bermúdez", "Blanco", "Bolívar", "Bravo",
    "Cabrera", "Calderón", "Campos", "Cardozo", "Carrillo", "Castellanos", "Castro", "Chacón",
    "Cedeño", "Cisneros", "Cordero", "Coronel", "Correa", "Cortés", "Cruz", "Delgado",
    "Domínguez", "Duarte", "Duran", "Echeverría", "Escalona", "Escobar", "Espinoza", "Falcón",
    "Ferrer", "Figueroa", "Franco", "Galíndez", "Gallardo", "Gil", "Godoy", "Guerra",
    "Guerrero", "Guevara", "Gutiérrez", "Guzmán", "Hidalgo", "Ibarra", "Infante", "Izquierdo",
    "Jaimes", "Jaramillo", "Leal", "León", "Linares", "Lugo", "Machado", "Maldonado"
]

# Sectores por ciudad (El script generará calles aleatorias para cada sector 
# garantizando más de 40 combinaciones únicas por ciudad)
sectores_db = {
    "Guanare": [
        "Urb. La Comunidad", "Barrio Sucre", "Mesa de Cavacas", "Urb. Los Pinos", 
        "Barrio Cementerio", "Urb. Fundaguanare", "Casco Central", "Barrio La Peñita", 
        "Urb. Sol de Guanare", "Sector Gato Negro", "Urb. La Granja", "Barrio El Progreso", 
        "Av. Unda", "Barrio Colombia", "Urb. Santa María", "Barrio Curazao", "Los Cortijos"
    ],
    "Barinas": [
        "Urb. Alto Barinas", "Av. 23 de Enero", "Barrio Primero de Diciembre", 
        "Urb. Dominga Ortiz", "Ciudad Tavacare", "Barrio El Molino", "Urb. Palacio Fajardo",
        "Sector La Carolina", "Av. Cuatricentenaria", "Barrio Mi Jardín"
    ],
    "Acarigua": [
        "Urb. La Goajira", "Barrio La Corteza", "Urb. Llano Alto", "Av. Las Lágrimas", 
        "Durigua Centro", "Barrio Bellas Artes", "Urb. Mamanico", "Residencias Acarigua",
        "Barrio Paraguay", "Zona Industrial"
    ],
    "Guanarito": [
        "Barrio El Río", "Calle Páez", "Sector Centro", "Barrio 23 de Enero", 
        "Barrio La Plaza", "Sector El Samán", "Calle Bolívar", "Barrio Inavi"
    ],
    "Barquisimeto": [
        "Urb. Del Este", "Av. Lara", "Barrio El Ujano", "Urb. La Rosaleda", 
        "Cabudare Centro", "Av. Vargas", "Urb. El Obelisco", "Barrio Unión", 
        "Av. Venezuela", "Urb. Bararida"
    ],
    "Valencia": [
        "Av. Bolívar Norte", "Urb. La Isabelica", "Urb. Prebo", "Sector San Blas",
        "Urb. El Trigal", "Av. Cedeño", "Tocuyito", "Los Guayos", "Flor Amarillo", "Naguanagua"
    ],
    "Boconó": [
        "Calle Bolívar", "Sector El Samán", "Urb. La Sabanita", "Barrio Bisnacá",
        "Sector La Milla", "Av. Gran Colombia", "Niquitao", "Las Mesitas"
    ],
    "Biscucuy": [
        "Sector La Tembladora", "Barrio Obrero", "Calle Sucre", "Sector El Centro",
        "Barrio Sinecio Castillo", "Salida a Chabasquén"
    ],
    "Mérida": [
        "Av. Las Américas", "Urb. La Pedregosa", "El Vigía (Sector)", "Av. Urdaneta",
        "Sector La Hechicera", "Ejido", "Los Próceres", "Santa Juana"
    ],
    "Caracas": [
        "Av. Urdaneta", "La Candelaria", "El Valle", "Catia", "Altamira", 
        "Chacao", "Petare", "Las Mercedes", "El Paraíso", "Caricuao", "23 de Enero"
    ],
    "Maracay": [
        "Urb. Las Delicias", "El Limón", "Base Aragua", "Caña de Azúcar", 
        "Barrio San Vicente", "La Encrucijada", "Turmero"
    ],
    "Maracaibo": [
        "Av. Bella Vista", "Calle 72", "Urb. La Rotaria", "Sector La Curva", 
        "Barrio El Saladillo", "San Francisco", "Circunvalación 2"
    ],
    "Papelón": [
        "Calle Principal", "Barrio El Guasimo", "Sector La Manga", "Plaza Bolívar",
        "Caserío Caño Delgadito"
    ],
    "Sabaneta": [
        "Calle Real", "Barrio Pueblo Nuevo", "Sector La Redoma", "Av. Sucre",
        "Urb. Florentino"
    ]
}

estado_map = {
    "Guanare": "Portuguesa", "Acarigua": "Portuguesa", "Guanarito": "Portuguesa", 
    "Biscucuy": "Portuguesa", "Papelón": "Portuguesa",
    "Barinas": "Barinas", "Sabaneta": "Barinas",
    "Barquisimeto": "Lara", "Boconó": "Trujillo", "Mérida": "Mérida",
    "Valencia": "Carabobo", "Caracas": "Distrito Capital",
    "Maracay": "Aragua", "Maracaibo": "Zulia"
}

profesiones = [
    "Comerciante", "Docente", "Ingeniero", "Abogado", "Médico", "Estudiante", 
    "Agricultor", "Obrero", "Chofer", "Administrador", "Contador", "Técnico", 
    "Mecánico", "Enfermero/a", "Funcionario Público", "Vendedor", "Arquitecto",
    "Veterinario", "Farmacéutico", "Periodista"
]

modelos_carros = [
    ("Toyota", "Corolla", "Plata"), ("Toyota", "Yaris", "Azul"), 
    ("Chevrolet", "Aveo", "Gris"), ("Chevrolet", "Optra", "Negro"),
    ("Ford", "Fiesta", "Rojo"), ("Ford", "Explorer", "Blanco"),
    ("Bera", "SBR (Moto)", "Azul"), ("Empire", "Keeway (Moto)", "Negro"),
    ("Mitsubishi", "Lancer", "Verde"), ("Hyundai", "Elantra", "Blanco"),
    # Nuevos (10+)
    ("Chevrolet", "Spark", "Amarillo"), ("Ford", "Ka", "Negro"),
    ("Toyota", "Merú", "Beige"), ("Toyota", "Machito", "Blanco"),
    ("Chevrolet", "Malibú", "Marrón"), ("Ford", "Fairlane 500", "Azul Cielo"),
    ("Jeep", "Cherokee", "Verde"), ("Chevrolet", "Silverado", "Rojo"),
    ("Fiat", "Palio", "Gris"), ("Ford", "Conquistador", "Dorado")
]

# --- 2. LÓGICA DE PROBABILIDADES ---
# Ajustamos porcentajes: Guanare 75%, resto se divide el 25%
ciudades_lista = list(sectores_db.keys())
pesos = []
for c in ciudades_lista:
    if c == "Guanare":
        pesos.append(0.75)
    else:
        # El 25% restante se divide equitativamente entre las otras 13 ciudades
        pesos.append(0.25 / 13) 

# --- FUNCIONES AUXILIARES ---

def generar_direccion_detallada(ciudad, sector_base):
    # Genera variaciones realistas para lograr las 40+ por ciudad
    tipo_via = random.choice(["Calle", "Carrera", "Vereda", "Avenida"])
    numero_via = random.randint(1, 99)
    casa = random.randint(1, 200)
    
    if "Barrio" in sector_base or "Sector" in sector_base:
        return f"{sector_base}, {tipo_via} {numero_via}, Casa {casa}"
    elif "Urb" in sector_base:
        manzana = random.choice(["A", "B", "C", "D", "E", "F"])
        return f"{sector_base}, Vereda {numero_via}, Manzana {manzana}, Casa {casa}"
    elif "Av" in sector_base:
        return f"{sector_base}, Edificio {random.choice(['Los Andes', 'Caroní', 'Bolívar', 'Sucre'])}, Apto {numero_via}B"
    else:
        return f"{sector_base}, Calle Principal, Nro {casa}"

def generar_telefono():
    prefijos = ["0414", "0424", "0412", "0416", "0426"]
    return f"({random.choice(prefijos)}-{random.randint(1000000, 9999999)})"

def generar_placa():
    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if random.random() > 0.5: # Placa nueva
        return f"{random.choice(letras)}{random.choice(letras)}{random.randint(100,999)}{random.choice(letras)}{random.choice(letras)}"
    else: # Placa vieja
        return f"{random.choice(letras)}{random.choice(letras)}{random.choice(letras)}{random.randint(10,99)}{random.choice(letras)}"

# --- GENERACIÓN ---
data = []
# Generamos los 200 registros solicitados
for i in range(200):
    sexo = "M" if random.random() < 0.80 else "F"
    nombre_pila = random.choice(nombres_hombres) if sexo == "M" else random.choice(nombres_mujeres)
    apell_1 = random.choice(apellidos)
    apell_2 = random.choice(apellidos)
    nombre_completo = f"{apell_1} {apell_2}, {nombre_pila}"
    
    edad = random.randint(18, 58)
    fecha_nac = datetime.now() - timedelta(days=(edad * 365 + random.randint(0, 364)))
    
    # Cédula ajustada a edad
    base = 32000000 - ((edad - 18) * 600000)
    cedula = f"V-{int(base + random.randint(-100000, 100000)):,}".replace(",", ".")
    
    # Ubicación
    ciudad_origen = random.choices(ciudades_lista, weights=pesos, k=1)[0]
    estado_origen = estado_map[ciudad_origen]
    
    # Generar dirección dinámica única
    sector_random = random.choice(sectores_db[ciudad_origen])
    direccion_domicilio = generar_direccion_detallada(ciudad_origen, sector_random)
    
    # Viaje
    if ciudad_origen == "Guanare":
        procedencia, destino = "Guanare", "Guanare"
    else:
        procedencia = ciudad_origen
        destino = "Guanare" if random.random() < 0.9 else random.choice(["Acarigua", "Barinas", "Caracas"])
    
    # Transporte
    if random.random() < 0.6:
        medio = "Vehículo Propio"
        marca, modelo, color = random.choice(modelos_carros)
        placa = generar_placa()
    else:
        medio = random.choice(["Autobús", "Taxi", "A pie"])
        marca, modelo, color, placa = "", "", "", ""

    fila = {
        "Nro": i + 1,
        "Cédula/Pasaporte": cedula,
        "Apellidos y Nombres": nombre_completo,
        "Día Nac": fecha_nac.day,
        "Mes Nac": fecha_nac.month,
        "Año Nac": fecha_nac.year,
        "Edad": edad,
        "Nacionalidad": "Venezolana",
        "Estado Civil": random.choice(["Soltero/a", "Casado/a", "Divorciado/a"]),
        "Profesión": random.choice(profesiones),
        "Teléfono Personal": generar_telefono(),
        "E-Mail": f"{nombre_pila.lower()}.{apell_1.lower()}{random.randint(10,99)}@gmail.com",
        "Dirección Domicilio": f"{direccion_domicilio}, {ciudad_origen}",
        "Estado Domicilio": estado_origen,
        "País Domicilio": "Venezuela",
        "Dirección Trabajo": f"Zona Comercial {ciudad_origen}" if random.random() < 0.7 else "N/A",
        "Estado Trabajo": estado_origen,
        "País Trabajo": "Venezuela",
        "Teléfono Trabajo": generar_telefono() if random.random() < 0.5 else "",
        "Procedencia": procedencia,
        "Destino": destino,
        "Medio de Transporte": medio,
        "Placas": placa,
        "Modelo": f"{marca} {modelo}" if marca else "",
        "Color": color
    }
    data.append(fila)

df = pd.DataFrame(data)
columnas_orden = [
    "Cédula/Pasaporte", "Apellidos y Nombres", "Día Nac", "Mes Nac", "Año Nac", 
    "Edad", "Nacionalidad", "Estado Civil", "Profesión", "Teléfono Personal", "E-Mail",
    "Dirección Domicilio", "Estado Domicilio", "País Domicilio", 
    "Dirección Trabajo", "Estado Trabajo", "País Trabajo", "Teléfono Trabajo",
    "Procedencia", "Destino", "Medio de Transporte", "Placas", "Modelo", "Color"
]
df = df[columnas_orden]

archivo = "Registro_Hotel_200_Actualizado.xlsx"
df.to_excel(archivo, index=False)
print(f"¡Éxito! Archivo generado: {archivo}")