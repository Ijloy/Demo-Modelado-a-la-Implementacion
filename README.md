# Sistema de Gestión de Clientes CSV

##  Descripción

Sistema desarrollado en Python que permite gestionar información de clientes a través de la carga de archivos CSV. La aplicación proporciona funcionalidades de búsqueda, filtrado y ordenamiento de datos, además de visualizar la información en una interfaz gráfica amigable.

Este proyecto fue desarrollado como parte de una actividad académica enfocada en el análisis, diseño e implementación de software utilizando diagramas UML.

---

##  Objetivo

Desarrollar una aplicación capaz de:

- Cargar información desde un archivo CSV.
- Gestionar registros de clientes.
- Realizar búsquedas rápidas por identificador.
- Filtrar información por ciudad.
- Ordenar registros por edad.
- Detectar y manejar registros inválidos sin afectar el funcionamiento del sistema.

---

##  Funcionalidades

###  Carga de archivos CSV
Permite seleccionar un archivo CSV mediante un explorador de archivos y cargar automáticamente la información de los clientes.

###  Búsqueda por ID
Permite localizar un cliente específico utilizando su identificador único.

###  Filtrado por Ciudad
Permite mostrar únicamente los clientes pertenecientes a una ciudad determinada.

###  Ordenamiento por Edad
Organiza los clientes desde la menor hasta la mayor edad.

###  Visualización de Datos
Los registros son mostrados en una tabla para facilitar su consulta.

###  Manejo de Errores
Los registros inválidos son ignorados para evitar fallos durante la carga de información.

---

##  Tecnologías Utilizadas

- Python 3.14
- Tkinter
- ttk (Treeview)
- CSV Module

---

##  Estructura del Proyecto

```text
SistemaClientesCSV/
│
├── main.py
├── clientes.csv
└── README.md
```

---

## 📄 Formato del Archivo CSV

```csv
id,nombre,email,ciudad,edad
1,Juan Perez,juan@gmail.com,Quito,25
2,Ana Lopez,ana@gmail.com,Guayaquil,30
3,Carlos Ruiz,carlos@gmail.com,Cuenca,22
```

---

##  Ejecución

1. Abrir una terminal en la carpeta del proyecto.
2. Ejecutar el siguiente comando:

```bash
py main.py
```

3. Presionar el botón **"Cargar CSV"**.
4. Seleccionar el archivo `clientes.csv`.
5. Utilizar las opciones disponibles para consultar la información.

---

##  Diagramas UML

El proyecto incluye los siguientes diagramas:

### Diagrama Estructural
- Diagrama de Clases

### Diagrama Comportamental
- Diagrama de Secuencia

Estos diagramas representan el diseño utilizado para la implementación de la aplicación.

---

##  Características del Sistema

- Interfaz gráfica intuitiva.
- Procesamiento de archivos CSV.
- Consultas rápidas sobre los datos cargados.
- Separación entre datos y presentación.
- Manejo básico de excepciones.
- Fácil mantenimiento y escalabilidad.

---

##  Integrantes

- Fernando Salazar
- Dereck Proaño

---

##  Universidad

**Universidad de Las Américas (UDLA)**
