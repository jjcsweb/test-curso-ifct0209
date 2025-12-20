# Banco de Conocimientos: Flashcards Técnicas

## 1. Arquitectura de Von Neumann
- **Descripción**: Modelo básico de arquitectura de computadoras que utiliza una única memoria para almacenar tanto datos como instrucciones.
- **Componentes Clave**:
    - **CPU (Unidad Central de Proceso)**: Contiene la ALU (Unidad Aritmético-Lógica) y la UC (Unidad de Control).
    - **Memoria Principal**: Almacena programas y datos.
    - **E/S (Entrada/Salida)**: Interfaz con el mundo exterior.
- **Cuello de Botella**: La limitación de velocidad debido al bus compartido entre instrucciones y datos.

## 2. Buses del Sistema
- **Bus de Datos**: Bidireccional. Transporta la información real entre componentes.
- **Bus de Direcciones**: Unidireccional (desde la CPU). Indica la posición de memoria o dispositivo a acceder.
- **Bus de Control**: Transporta señales de estado y comandos (lectura, escritura, interrupciones).

## 3. Hardware de Procesamiento
- **Socket**: Interfaz física en la placa base para conectar el microprocesador.
    - *LGA (Land Grid Array)*: Pines en el socket (Intel).
    - *PGA (Pin Grid Array)*: Pines en el procesador (AMD antiguo).
- **Chipset**: Conjunto de circuitos lógicos que gestionan la comunicación entre la CPU y el resto de componentes (Northbridge/Southbridge).

## 4. Almacenamiento y Conectividad
- **SATA**: Interfaz serie para discos duros y unidades ópticas.
- **NVMe**: Protocolo diseñado para SSDs sobre bus PCIe, mucho más rápido que SATA.
- **RAID**: Redundant Array of Independent Disks.
    - *RAID 0 (Stripping)*: Velocidad, sin redundancia.
    - *RAID 1 (Mirroring)*: Espejo, alta seguridad.
    - *RAID 5*: Balance entre velocidad, capacidad y seguridad (paridad).
