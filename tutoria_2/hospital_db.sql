create database hospital_db;
USE hospital_db;

CREATE TABLE especialidades (
	id_especialidad INT AUTO_INCREMENT PRIMARY KEY,
	nombre VARCHAR(100) NOT NULL
);


CREATE TABLE doctores (
id_doctor INT AUTO_INCREMENT PRIMARY KEY,
nombre VARCHAR(120) NOT NULL,
telefono VARCHAR(10),
id_especialidad INT,
foreign key (id_especialidad) references especialidades(id_especialidad)
);


-- =========================
-- Tabla de Habitaciones
-- =========================
CREATE TABLE habitaciones (
    id_habitacion INT AUTO_INCREMENT PRIMARY KEY,
    numero INT NOT NULL UNIQUE,
    tipo VARCHAR(50),      -- Ej: UCI, General, Observación
    estado VARCHAR(20)     -- Ocupada / Libre
);

-- =========================
-- Tabla de Pacientes
-- =================especialidades========
CREATE TABLE pacientes (
    id_paciente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    fecha_nacimiento DATE,
    telefono VARCHAR(20),
    id_habitacion INT,
    FOREIGN KEY (id_habitacion) REFERENCES habitaciones(id_habitacion)
);

-- =========================
-- Tabla de Citas Médicas
-- =========================
CREATE TABLE citas (
    id_cita INT AUTO_INCREMENT PRIMARY KEY,
    id_paciente INT NOT NULL,
    id_doctor INT NOT NULL,
    fecha DATETIME NOT NULL,
    motivo VARCHAR(255),

    FOREIGN KEY (id_paciente) REFERENCES pacientes(id_paciente),
    FOREIGN KEY (id_doctor)  REFERENCES doctores(id_doctor)
);

-- =========================
-- Datos de ejemplo (opcional)
-- =========================
INSERT INTO especialidades (nombre)
VALUES ('Cardiología'), ('Pediatría'), ('Neurología');

INSERT INTO doctores (nombre, telefono, id_especialidad)
VALUES ('Dr. Juan Pérez', '3000000001', 1),
       ('Dra. Ana Torres', '3000000002', 2);

INSERT INTO habitaciones (numero, tipo, estado)
VALUES (101, 'UCI', 'Libre');


INSERT INTO pacientes (nombre, fecha_nacimiento, telefono, id_habitacion)
VALUES ('Carlos Gómez', '1980-05-12', '3011111111', 101);

INSERT INTO citas (id_paciente, id_doctor, fecha, motivo)
VALUES (1, 1, '2025-01-10 09:00:00', 'Chequeo general');
