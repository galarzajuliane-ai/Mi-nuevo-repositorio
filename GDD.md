# Game Design Document (GDD)
# [NOMBRE DEL JUEGO] - Pixel Art RPG

> Estado: EN PLANIFICACION
> Motor: Godot 4
> Plataforma inicial: Windows (Steam)
> Ports futuros: Mac, Linux, Android, iOS

---

## 1. CONCEPTO GENERAL
> Definir la idea central del juego.

- **Pitch (1-2 oraciones):** [Describir el juego en 1-2 frases]
- **Genero:** RPG por turnos / RPG de accion / otro?
- **Tono:** Oscuro? Comico? Epico? Nostalgico?
- **Inspiraciones:** [Juegos que te inspiran, ej: Final Fantasy, Chrono Trigger, Undertale, Pokemon, Zelda, Stardew Valley...]
- **Publico objetivo:** [Casual, hardcore, todas las edades, etc.]
- **Duracion estimada:** [Cuantas horas de juego?]

---

## 2. HISTORIA Y MUNDO

### 2.1 Sinopsis
> Resumen de la historia principal (sin spoilers internos si queres).

[PENDIENTE]

### 2.2 Mundo
- **Nombre del mundo:**
- **Epoca/ambientacion:** Medieval? Fantasia? Steampunk? Post-apocaliptico?
- **Regiones/zonas principales:**
  - Zona 1: [nombre] - [descripcion breve]
  - Zona 2: [nombre] - [descripcion breve]
  - ...

### 2.3 Lore
- **Facciones/reinos:**
- **Magia/tecnologia:** Como funciona en este mundo?
- **Conflicto central:**

---

## 3. PERSONAJES

### 3.1 Protagonista(s)
- **Nombre:**
- **Descripcion visual:**
- **Personalidad:**
- **Motivacion:**
- **Habilidades unicas:**

### 3.2 Equipo/Aliados
> Personajes jugables que se unen al grupo.

| Nombre | Rol/Clase | Descripcion | Donde se une |
|--------|-----------|-------------|--------------|
| | | | |

### 3.3 Villanos/Antagonistas
- **Villano principal:**
- **Villanos secundarios:**

### 3.4 NPCs importantes
| Nombre | Ubicacion | Funcion |
|--------|-----------|---------|
| | | |

---

## 4. MECANICAS DE JUEGO

### 4.1 Exploracion
- **Vista:** Top-down (vista de arriba)? Vista lateral?
- **Movimiento:** 4 direcciones? 8 direcciones?
- **Interacciones:** Hablar con NPCs, abrir cofres, que mas?

### 4.2 Sistema de combate
- **Tipo:** Por turnos clasico? Accion en tiempo real? Hibrido?
- **Grupo:** Cuantos personajes en combate a la vez?
- **Elementos:** Fuego, agua, tierra, etc.?
- **Vista de combate:** Lateral tipo Final Fantasy? Vista de arriba? Primera persona?

### 4.3 Progresion
- **Sistema de niveles:** Si/No? Nivel maximo?
- **Stats:** HP, MP, ATK, DEF, SPD, que mas?
- **Arbol de habilidades:** Si/No?
- **Equipamiento:** Arma, armadura, accesorio, etc.?

### 4.4 Inventario
- **Limite de items?**
- **Tipos de items:** Pociones, armas, materiales de crafting, items clave...
- **Sistema de crafting:** Si/No?
- **Tiendas:** Si/No? Moneda del juego?

### 4.5 Otros sistemas
- [ ] Pesca
- [ ] Cocina/crafting
- [ ] Relaciones con NPCs
- [ ] Dia/noche
- [ ] Clima
- [ ] Mascotas/monturas
- [ ] Puzzles
- [ ] Minijuegos
- [ ] Casa/base personalizable
- [ ] Otro: ___

---

## 5. ARTE Y ESTETICA

### 5.1 Estilo visual
- **Resolucion base:** 320x180? 384x216? 640x360? (se escala a pantalla completa)
- **Tamano de tiles:** 16x16? 32x32?
- **Tamano de sprites de personajes:** 16x16? 16x32? 32x32?
- **Paleta de colores:** Limitada (ej: 32 colores)? Libre?
- **Referencia visual:** [Juegos cuyo estilo quieras imitar]

### 5.2 Assets necesarios (lo que vos creas)

#### Personajes (por cada uno)
- [ ] Sprite caminando (4 direcciones, 3-4 frames cada una)
- [ ] Sprite idle (quieto)
- [ ] Sprite de combate (idle, ataque, danio, muerte)
- [ ] Retrato para dialogos (opcional)

#### Tileset (terrenos y mapas)
- [ ] Piso/suelo (pasto, tierra, piedra, agua, etc.)
- [ ] Paredes/bordes
- [ ] Objetos decorativos (arboles, rocas, flores)
- [ ] Edificios/estructuras
- [ ] Interiores (pisos, muebles)

#### UI (interfaz)
- [ ] Caja de dialogo
- [ ] Menu principal
- [ ] Barra de HP/MP
- [ ] Iconos de items
- [ ] Fuente/tipografia pixel art (o usar una existente)
- [ ] Cursor

#### Enemigos
- [ ] Sprite en el mapa (opcional, si son visibles)
- [ ] Sprite de combate (idle, ataque, danio, muerte)

#### Otros
- [ ] Pantalla de titulo
- [ ] Efectos visuales (magia, explosiones)
- [ ] Iconos de habilidades

### 5.3 Audio (puede ser tuyo o usar librerias libres)
- [ ] Musica de exploracion (por zona)
- [ ] Musica de combate
- [ ] Musica de jefe
- [ ] Musica de menus
- [ ] Efectos de sonido (golpes, pasos, menus, etc.)

---

## 6. INTERFAZ (UI/UX)

### Pantallas necesarias
- [ ] Menu principal (Nuevo juego, Continuar, Opciones, Salir)
- [ ] HUD en exploracion (HP, minimapa, etc.)
- [ ] Menu de pausa
- [ ] Pantalla de combate
- [ ] Inventario
- [ ] Menu de equipo
- [ ] Menu de habilidades
- [ ] Tienda
- [ ] Dialogo con NPCs
- [ ] Menu de guardado
- [ ] Pantalla de Game Over
- [ ] Pantalla de creditos

---

## 7. ROADMAP / FASES DE DESARROLLO

### Fase 1: Prototipo (Motor basico)
- [ ] Movimiento del personaje en un mapa
- [ ] Sistema de tiles/mapas
- [ ] Colisiones basicas
- [ ] Transicion entre mapas
- [ ] Sistema de dialogos basico

### Fase 2: Sistemas core
- [ ] Sistema de combate funcional
- [ ] Sistema de stats y niveles
- [ ] Inventario basico
- [ ] Menu de pausa

### Fase 3: Contenido
- [ ] Primer dungeon completo
- [ ] Primeros NPCs con dialogos
- [ ] Primer jefe
- [ ] Tienda funcional

### Fase 4: Pulido
- [ ] Musica y sonido
- [ ] Efectos visuales
- [ ] Balanceo de dificultad
- [ ] Sistema de guardado completo

### Fase 5: Lanzamiento
- [ ] Integracion con Steam (logros, guardado en la nube)
- [ ] Testing / QA
- [ ] Pagina de Steam (trailer, screenshots, descripcion)
- [ ] Lanzamiento

---

## 8. HERRAMIENTAS

| Herramienta | Uso | Costo |
|-------------|-----|-------|
| Godot 4 | Motor del juego | Gratis |
| Aseprite | Crear pixel art / sprites | ~$20 USD (o compilar gratis) |
| Tiled | Disenar mapas (opcional, Godot tiene editor) | Gratis |
| Audacity | Editar audio | Gratis |
| LMMS / FamiTracker | Crear musica chiptune | Gratis |
| Steam SDK | Publicar en Steam | Gratis (Steam cobra 30% de ventas) |
| Steamworks | Cuenta de desarrollador | $100 USD (unica vez) |

---

## NOTAS / IDEAS SUELTAS
> Espacio para anotar ideas que surjan.

-
