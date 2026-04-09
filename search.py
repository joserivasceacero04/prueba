# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List
import random
import time

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    # Iniciar cronómetro para medir el rendimiento del algoritmo
    tiempo_inicio = time.perf_counter_ns()

    # La 'pila_frontera' gestiona los nodos que faltan por explorar (LIFO)
    # Almacenamos tuplas: (estado_actual, lista_de_pasos_hasta_aqui)
    pila_frontera = util.Stack()

    # Conjunto para evitar procesar el mismo estado más de una vez
    estados_procesados = set()

    # Insertar el punto de partida con una lista de movimientos vacía
    pila_frontera.push((problem.getStartState(), []))

    while not pila_frontera.isEmpty():
        # Extraer el último nodo añadido a la pila (profundidad primero)
        estado_actual, movimientos_acumulados = pila_frontera.pop()

        # Si ya hemos analizado este estado antes, lo ignoramos para evitar ciclos
        if estado_actual in estados_procesados:
            continue

        # Marcar el estado como procesado inmediatamente después de extraerlo
        estados_procesados.add(estado_actual)

        # Comprobar si el estado actual es el objetivo
        if problem.isGoalState(estado_actual):
            return movimientos_acumulados

        # Obtener los adyacentes (hijos) del estado actual
        adyacentes = problem.getSuccessors(estado_actual)

        # Mezclar aleatoriamente para que la exploración no sea siempre igual

        for proximo_estado, accion, coste in adyacentes:
            # Solo añadimos a la pila si el adyacente no ha sido procesado
            if proximo_estado not in estados_procesados:
                # Guardamos el nuevo estado y la ruta necesaria para llegar a él
                ruta_nueva = movimientos_acumulados + [accion]
                pila_frontera.push((proximo_estado, ruta_nueva))

def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    # Iniciar cronómetro para medir el rendimiento del algoritmo
    tiempo_inicio = time.perf_counter_ns()

    # La 'pila_frontera' gestiona los nodos que faltan por explorar (FIFO para BFS)
    pila_frontera = util.Queue()

    # Conjunto para evitar procesar el mismo estado más de una vez
    estados_procesados = set()

    # Insertar el punto de partida
    inicio = problem.getStartState()
    pila_frontera.push((inicio, []))
    
    #------
    estados_procesados.add(inicio) 

    while not pila_frontera.isEmpty():
        # Extraer el primer nodo añadido
        estado_actual, movimientos_acumulados = pila_frontera.pop()

        # Comprobar si el estado actual es el objetivo
        if problem.isGoalState(estado_actual):
            return movimientos_acumulados

        # Obtener los adyacentes (hijos) del estado actual
        adyacentes = problem.getSuccessors(estado_actual)

        for proximo_estado, accion, coste in adyacentes:
            # Solo añadimos a la cola si el adyacente no ha sido procesado
            if proximo_estado not in estados_procesados:
                
                # --- 
                estados_procesados.add(proximo_estado)
                
                ruta_nueva = movimientos_acumulados + [accion]
                pila_frontera.push((proximo_estado, ruta_nueva))
    
    return []

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    # Iniciar cronómetro
    tiempo_inicio = time.perf_counter_ns()

    # Usamos PriorityQueue: almacena (item, prioridad)
    pila_frontera = util.PriorityQueue()

    # Diccionario para controlar el coste mínimo conocido a cada estado
    # Esto es vital para la "reapertura de nodos"
    costes_visitados = {} 

    inicio = problem.getStartState()
    # Insertamos: ( (estado, camino), prioridad )
    pila_frontera.push((inicio, []), 0)
    costes_visitados[inicio] = 0

    while not pila_frontera.isEmpty():
        estado_actual, movimientos_acumulados = pila_frontera.pop()

        # Si llegamos a la meta, devolvemos el camino (UCS es óptimo)
        if problem.isGoalState(estado_actual):
            return movimientos_acumulados

        adyacentes = problem.getSuccessors(estado_actual)

        for proximo_estado, accion, coste_paso in adyacentes:
            # Calculamos el coste acumulado g(n)
            nuevo_coste = problem.getCostOfActions(movimientos_acumulados + [accion])
            
            # REAPERTURA: Si el estado no se ha visto O encontramos un camino más barato
            if proximo_estado not in costes_visitados or nuevo_coste < costes_visitados[proximo_estado]:
                costes_visitados[proximo_estado] = nuevo_coste
                ruta_nueva = movimientos_acumulados + [accion]
                pila_frontera.update((proximo_estado, ruta_nueva), nuevo_coste)
    
    return []

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def greedySearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    # Usamos PriorityQueue para expandir por menor h(n)
    pila_frontera = util.PriorityQueue()
    
    # Conjunto para rastrear estados ya explorados
    estados_visitados = set()
    
    # Obtenemos el estado inicial
    estado_inicial = problem.getStartState()
    
    # La prioridad es SOLO h(n), sin considerar g(n)
    h_inicial = heuristic(estado_inicial, problem)
    pila_frontera.push((estado_inicial, []), h_inicial)
    
    while not pila_frontera.isEmpty():
        # Extraemos el nodo con menor h(n)
        estado_actual, acciones = pila_frontera.pop()
        
        # Si ya visitamos este estado, lo saltamos
        if estado_actual in estados_visitados:
            continue
        
        # Marcamos como visitado
        estados_visitados.add(estado_actual)
        
        # Verificamos si es el objetivo
        if problem.isGoalState(estado_actual):
            return acciones
        
        # Exploramos los sucesores
        for sucesor, accion, coste_paso in problem.getSuccessors(estado_actual):
            if sucesor not in estados_visitados:
                # Nuevas acciones
                nuevas_acciones = acciones + [accion]
                
                # La prioridad es SOLO h(n)
                h_sucesor = heuristic(sucesor, problem)
                pila_frontera.push((sucesor, nuevas_acciones), h_sucesor)
    
    # Si llegamos aquí, no hay solución
    return []

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    # Registramos el tiempo de inicio para medir el rendimiento
    t_inicio = time.perf_counter_ns()

    # La Cola de Prioridad guardará: ((estado, acciones, costo_g), prioridad_f)
    cola_prioridad = util.PriorityQueue()

    # Conjunto para rastrear estados ya explorados y evitar ciclos
    visitados = set()

    # Obtenemos el punto de partida del problema
    estado_inicial = problem.getStartState()

    # Insertamos el inicio: f = costo_g (0) + heurística inicial
    costo_inicial_f = 0 + heuristic(estado_inicial, problem)
    cola_prioridad.push((estado_inicial, [], 0), costo_inicial_f)

    while not cola_prioridad.isEmpty():
        # Extraemos el nodo con el menor costo estimado (f)
        estado_actual, acciones, costo_g_actual = cola_prioridad.pop()

        # Si ya visitamos este estado por un camino más corto o igual, lo saltamos
        if estado_actual in visitados:
            continue

        # Marcamos el estado como visitado
        visitados.add(estado_actual)

        # Verificamos si hemos alcanzado el objetivo
        if problem.isGoalState(estado_actual):
            return acciones

        # Exploramos los adyacentes (sucesores) del estado actual
        for sucesor, accion, costo_paso in problem.getSuccessors(estado_actual):
            if sucesor not in visitados:
                # Calculamos el nuevo costo real acumulado (g)
                nuevo_costo_g = costo_g_actual + costo_paso

                # Calculamos la prioridad total (f = g + h)
                prioridad_f = nuevo_costo_g + heuristic(sucesor, problem)

                # Añadimos el sucesor a la cola para ser explorado
                cola_prioridad.push((sucesor, acciones + [accion], nuevo_costo_g), prioridad_f)

    # Si la cola se vacía sin encontrar la meta, no hay solución
    return []


def exploracion(problem):
    # Punto de partida del Pacman
    posicion_inicial = problem.getStartState()

    # Conjunto para rastrear qué casillas ya pisamos
    nodos_vistos = set()
    nodos_vistos.add(posicion_inicial)

    # Lista con todos los movimientos realizados (resultado final)
    lista_movimientos = []

    # Pila para recordar cómo volver atrás en callejones sin salida
    pila_regreso = []

    # El estado en el que se encuentra Pacman actualmente
    estado_actual = posicion_inicial

    while True:
        # Si llegamos a la meta, devolvemos toda la ruta recorrida
        if problem.isGoalState(estado_actual):
            return lista_movimientos

        # Buscamos qué hay alrededor (adyacentes)
        adyacentes = problem.getSuccessors(estado_actual)

        # Filtramos solo aquellos que no hemos visitado todavía
        opciones_nuevas = [(s, a, c) for s, a, c in adyacentes if s not in nodos_vistos]

        if opciones_nuevas:
            # Elegimos una dirección media de las disponibles
            proximo_estado, accion, coste = opciones_nuevas[opciones_nuevas.__len__()//2]

            # Calculamos el movimiento opuesto para poder regresar luego
            accion_contraria = Directions.REVERSE[accion]

            # Guardamos en la pila dónde estamos y cómo volver
            pila_regreso.append((estado_actual, accion_contraria))

            # Ejecutamos el movimiento
            lista_movimientos.append(accion)
            nodos_vistos.add(proximo_estado)
            estado_actual = proximo_estado

        elif pila_regreso:
            # Si no hay salida, sacamos el último paso de la pila para retroceder
            estado_padre, movimiento_retorno = pila_regreso.pop()

            # Pacman se mueve físicamente hacia atrás
            lista_movimientos.append(movimiento_retorno)
            estado_actual = estado_padre

        else:
            # Si la pila está vacía y no hay más donde ir, terminamos
            return lista_movimientos
        
def iterativeDeepeningSearch(problem):
    limit = 0
    
    while True:
        # Pila para el DFS de esta iteración. Guarda: (estado, ruta, profundidad)
        pila = util.Stack()
        inicio = problem.getStartState()
        pila.push((inicio, [], 0))
        
        # Diccionario para evitar ciclos en la misma rama. 
        # Guarda el estado y la profundidad mínima a la que fue visitado.
        visitados = {}

        while not pila.isEmpty():
            estado_actual, ruta, profundidad = pila.pop()

            # Si encontramos la meta, ¡terminamos!
            if problem.isGoalState(estado_actual):
                return ruta

            # Solo expandimos si no hemos alcanzado el límite de esta iteración
            if profundidad < limit:
                # Si no hemos visitado el estado, o lo visitamos antes pero por un camino más largo:
                if estado_actual not in visitados or visitados[estado_actual] > profundidad:
                    visitados[estado_actual] = profundidad
                    
                    for proximo_estado, accion, coste in problem.getSuccessors(estado_actual):
                        pila.push((proximo_estado, ruta + [accion], profundidad + 1))
        
        # Si la pila se vacía y no hemos devuelto nada, aumentamos el límite y repetimos
        limit += 1
# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
exp = exploracion
greedy = greedySearch
