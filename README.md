NOMBRE DEL PROYECTO 
Final Fight Guy 


DESCRIPCIÓN DEL SISTEMA
Qué problema resuelve:
generar entretenimiento 

Qué tipo de usuario está dirigido;

dirigidos a jugadores más curtidos que extrañen esta temática de forma de pelea.

Qué funcionalidades principales posee;
combate cuerpo a cuerpo golpes y lanzamientos, uso de armas, selección de tres personajes con distintos atributos y fases de bonus 
 												CONCEPTOS DE POO UTILIZADOS 

qué es encapsulamiento y cómo se aplicó:
principio fundamental que agrupa datos y comportamientos en una sola unidad, ocultando los detalles internos y restringiendo el acceso directo desde el exterior. 
como se aplicó:
Se aplicó a los personajes más importantes como tu personaje seleccionado y en los enemigos, estos son por ejemplo: puntos de salud, puntos de stamina, puntaje al eliminar enemigos.

qué es herencia y cómo se aplicó
es un mecanismo fundamental que permite a una clase nueva derivar atributos y métodos de una clase ya existente ejemplo clase hija y padre
como se aplica:
La herencia se utiliza para organizar a los numerosos personajes con sus respectivas habilidades, enemigos únicos y objetos en una jerarquía lógica y acorde a la ambientación. 

qué es abstracción y cómo se aplicó 
proceso de simplificar sistemas complejos ocultando los detalles innecesarios de implementación y mostrando solo las características y comportamientos esenciales del objeto al usuario 
como se aplica

como se aplicó
definen los atributos más comunes como por ejemplo la barra de salud, barra de estamina, recibir daño constante objetos o  items .



qué es polimorfismo y cómo se aplicó 
capacidad que tienen objetos de distintas clases para responder al mismo mensaje o método de formas diferentes 
¿Cómo se aplica?
Se aplica en el jugador para que pueda pasar a ataque, esquivar o bloquear etc.

dónde los usaste en tu código
estos apartados los usamos en vscode

																									Sistema Videojuego

 Descripción
Sistema en Python que permite registrar personajes de un videojuego, mostrar información y ejecutar acciones como calcular promedio de vida, aplicar botiquines y mostrar ataques.

POO utilizada
Encapsulamiento: atributos privados y métodos de acceso.
Herencia: Jugador, enemigo y jefe final heredan de Personaje.
Abstracción: personaje es una clase abstracta.
Polimorfismo: el método atacar() cambia según la clase.

Criterios de aceptación
1. Permite registrar personajes.
2. Permite mostrar personajes registrados.
3. Permite calcular el promedio de vida de los jugadores.
4. Aplica botiquín a un jugador.
5. Usa herencia entre clases.
6. Usa polimorfismo en atacar().

Pruebas de usuario
1. Registrar jugador: cumple.
2. Registrar enemigo: cumple.
3. Mostrar información: cumple.
4. Calcular promedio de vida: cumple.
														
