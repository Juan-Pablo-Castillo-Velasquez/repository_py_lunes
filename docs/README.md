# Documentación de la base de datos

Este proyecto usa SQLAlchemy y MySQL para almacenar productos y categorías.

## Archivos de la base de datos

- `database.py`: configura la conexión a MySQL usando las variables de entorno:
  - `DB_USER` (por defecto `root`)
  - `DB_PASSWORD`
  - `DB_HOST` (por defecto `localhost`)
  - `DB_PORT` (por defecto `3311`)
  - `DB_NAME` (por defecto `appdb`)

- `docs/database.sql`: contiene la definición SQL para crear la base de datos y las tablas.

## Tablas

### categories

- `id` INT AUTO_INCREMENT PRIMARY KEY
- `nombre_categoria` VARCHAR(100) NOT NULL

### products

- `id` INT AUTO_INCREMENT PRIMARY KEY
- `nombre` VARCHAR(70) NOT NULL
- `stock` INT NOT NULL
- `precio` DECIMAL(10,2) NOT NULL
- `category_id` INT NOT NULL
- foreign key `category_id` referenciando `categories(id)`

## Cómo crear la base de datos

Desde MySQL:

```sql
SOURCE docs/database.sql;
```

O ejecutar el contenido de `docs/database.sql` en tu cliente MySQL.

## Nota

Asegúrate de tener instalado `PyMySQL` en `requirements.txt` y de ejecutar el servidor MySQL en `localhost:3311`.
