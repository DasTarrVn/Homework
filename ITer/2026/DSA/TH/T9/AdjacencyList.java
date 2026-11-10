import java.io.*;
import java.util.*;

public class AdjacencyList {
    private int V;
    private ArrayList<LinkedList<Integer>> adj;

    public AdjacencyList(int v) {
        V = v;
        adj = new ArrayList<LinkedList<Integer>>();
        for (int i = 0; i < v; ++i) {
            adj.add(new LinkedList<Integer>());
        }
    }

    public AdjacencyList(String filePath) {
        try {
            Scanner sc = new Scanner(new File(filePath));
            if (sc.hasNextLine()) {
                String firstLine = sc.nextLine().trim();
                while (firstLine.isEmpty() && sc.hasNextLine()) {
                    firstLine = sc.nextLine().trim();
                }
                V = Integer.parseInt(firstLine);
                adj = new ArrayList<LinkedList<Integer>>();
                for (int i = 0; i < V; ++i) {
                    adj.add(new LinkedList<Integer>());
                }
                while (sc.hasNextLine()) {
                    String line = sc.nextLine().trim();
                    if (line.isEmpty())
                        continue;
                    Scanner lineSc = new Scanner(line);
                    int u = lineSc.nextInt();
                    while (lineSc.hasNextInt()) {
                        int v = lineSc.nextInt();
                        adj.get(u).add(v);
                    }
                    lineSc.close();
                }
            }
            sc.close();
        } catch (FileNotFoundException e) {
            System.out.println("File not found: " + filePath);
        }
    }

    public void addEdge(int u, int v) {
        adj.get(u).add(v);
    }

    public void printGraph() {
        for (int i = 0; i < V; i++) {
            System.out.print("Vertex " + i + ": ");
            System.out.print("head");
            for (Integer v : adj.get(i)) {
                System.out.print("->" + v);
            }
            System.out.println();
        }
    }

    // 2
    public int countVertices() {
        return V;
    }

    public int countEdges() {
        int count = 0;
        for (int u = 0; u < V; u++) {
            for (int v : adj.get(u)) {
                if (u <= v) {
                    count++;
                }
            }
        }
        return count;
    }

    public void enumerateNeighbors(int u) {
        if (u >= 0 && u < V) {
            System.out.print("Neighbors of " + u + ": ");
            for (Integer v : adj.get(u)) {
                System.out.print(v + " ");
            }
            System.out.println();
        } else {
            System.out.println("The vertex is invalid");
        }
    }

    public boolean hasEdge(int u, int v) {
        if (u >= 0 && u < V) {
            return adj.get(u).contains(v);
        }
        return false;
    }

    public boolean checkEdge(int u, int v) {
        return hasEdge(u, v);
    }
}
