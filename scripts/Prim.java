
import java.util.*;

public class Prim {

    // Representación de una arista
    static class Edge implements Comparable<Edge> {
        int origen;
        int destino;
        int peso;

        public Edge(int origen, int destino, int peso) {
            this.origen = origen;
            this.destino = destino;
            this.peso = peso;
        }

        @Override
        public int compareTo(Edge otra) {
            return Integer.compare(this.peso, otra.peso);
        }
    }

    private int V;

    // Lista de adyacencia
    private ArrayList<ArrayList<Edge>> adyacencias;

    public Prim(int V) {
        this.V = V;
        adyacencias = new ArrayList<>();

        for (int i = 0; i < V; i++) {
            adyacencias.add(new ArrayList<>());
        }
    }

    // Agregar una arista al grafo no dirigido
    public void agregarArista(int origen, int destino, int peso) {
        adyacencias.get(origen).add(
            new Edge(origen, destino, peso)
        );

        adyacencias.get(destino).add(
            new Edge(destino, origen, peso)
        );
    }

    // Algoritmo de Prim
    public ArrayList<Edge> prim(int inicio) {

        boolean[] visited = new boolean[V];

        ArrayList<Edge> T = new ArrayList<>();

        PriorityQueue<Edge> Q = new PriorityQueue<>();

        // Marcar el vértice inicial como visitado
        visited[inicio] = true;

        // Insertar las aristas salientes del vértice inicial
        Q.addAll(adyacencias.get(inicio));

        // Mientras existan aristas y no se complete el árbol
        while (!Q.isEmpty() && T.size() < V - 1) {

            // Extraer la arista de menor peso
            Edge actual = Q.poll();

            int u = actual.origen;
            int v = actual.destino;

            // Si el destino ya fue visitado, continuar
            if (visited[v]) {
                continue;
            }

            // Agregar la arista al árbol de expansión mínima
            T.add(actual);

            // Marcar el destino como visitado
            visited[v] = true;

            // Insertar las aristas del nuevo vértice
            for (Edge arista : adyacencias.get(v)) {

                if (!visited[arista.destino]) {
                    Q.add(arista);
                }
            }
        }

        return T;
    }

    // Mostrar el árbol de expansión mínima
    public void mostrarResultado(ArrayList<Edge> T) {

        int pesoTotal = 0;

        System.out.println("ARBOL DE EXPANSION MINIMA - PRIM");
        System.out.println("--------------------------------");

        for (Edge arista : T) {

            System.out.println(
                arista.origen + " -- " +
                arista.destino + " : " +
                arista.peso
            );

            pesoTotal += arista.peso;
        }

        System.out.println("--------------------------------");
        System.out.println("Peso total: " + pesoTotal);
    }

    // Método principal para probar el algoritmo
    public static void main(String[] args) {

        Prim grafo = new Prim(5);

        // Agregar aristas (origen, destino, peso)
        grafo.agregarArista(0, 1, 2);
        grafo.agregarArista(0, 2, 3);
        grafo.agregarArista(1, 2, 1);
        grafo.agregarArista(1, 3, 4);
        grafo.agregarArista(2, 3, 5);
        grafo.agregarArista(2, 4, 6);
        grafo.agregarArista(3, 4, 2);

        // Ejecutar Prim desde el vértice 0
        ArrayList<Edge> resultado = grafo.prim(0);

        grafo.mostrarResultado(resultado);
    }
}
