import java.io.*;
import java.util.*;

public class EdgeList {
    private Vector<IntegerTriple> edges;

    public EdgeList() {
        edges = new Vector<IntegerTriple>();
    }

    public EdgeList(String filePath) {
        edges = new Vector<IntegerTriple>();
        try {
            Scanner sc = new Scanner(new File(filePath));
            while (sc.hasNextInt()) {
                int w = sc.nextInt();
                int u = sc.nextInt();
                int v = sc.nextInt();
                addEdge(w, u, v);
            }
            sc.close();
        } catch (FileNotFoundException e) {
            System.out.println("File not found: " + filePath);
        }
    }

    public void addEdge(int w, int u, int v) {
        edges.add(new IntegerTriple(w, u, v));
    }

    public void printGraph() {
        for (int i = 0; i < edges.size(); i++) {
            System.out.println(edges.get(i));
        }
    }

    // 3
    public int countVertices() {
        HashSet<Integer> vertices = new HashSet<Integer>();
        for (IntegerTriple edge : edges) {
            vertices.add(edge.getSource());
            vertices.add(edge.getDest());
        }
        return vertices.size();
    }

    public int countEdges() {
        return edges.size();
    }

    public void enumerateNeighbors(int u) {
        System.out.print("Neighbors of " + u + ": ");
        for (IntegerTriple edge : edges) {
            if (edge.getSource() == u) {
                System.out.print(edge.getDest() + " ");
            } else if (edge.getDest() == u) {
                System.out.print(edge.getSource() + " ");
            }
        }
        System.out.println();
    }

    public boolean hasEdge(int u, int v) {
        for (IntegerTriple edge : edges) {
            if ((edge.getSource() == u && edge.getDest() == v) ||
                    (edge.getSource() == v && edge.getDest() == u)) {
                return true;
            }
        }
        return false;
    }

    public boolean checkEdge(int u, int v) {
        return hasEdge(u, v);
    }
}
