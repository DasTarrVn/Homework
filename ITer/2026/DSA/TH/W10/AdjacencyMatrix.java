import java.io.*;
import java.util.*;

public class AdjacencyMatrix {
    private int[][] adj;
    private final int NUMBER_OF_VERTICES;

    public AdjacencyMatrix(int vertices) {
        NUMBER_OF_VERTICES = vertices;
        adj = new int[NUMBER_OF_VERTICES][NUMBER_OF_VERTICES];
    }

    public AdjacencyMatrix(String filePath) {
        int n = 0;
        int[][] matrix = null;
        try {
            Scanner sc = new Scanner(new File(filePath));
            if (sc.hasNextInt()) {
                n = sc.nextInt();
                matrix = new int[n][n];
                for (int i = 0; i < n; i++) {
                    for (int j = 0; j < n; j++) {
                        matrix[i][j] = sc.nextInt();
                    }
                }
            }
            sc.close();
        } catch (FileNotFoundException e) {
            System.out.println("File not found: " + filePath);
        }
        NUMBER_OF_VERTICES = n;
        adj = matrix != null ? matrix : new int[n][n];
    }

    public void setEdge(int u, int v, int weight) {
        try {
            adj[u][v] = weight;
            adj[v][u] = weight;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("The vertex is invalid");
        }
    }

    public int getEdge(int u, int v) {
        try {
            return adj[u][v];
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("The vertex is invalid");
        }
        return -1;
    }

    public void printGraph() {
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            for (int j = 0; j < NUMBER_OF_VERTICES; j++) {
                System.out.print(adj[i][j] + " ");
            }
            System.out.println();
        }
    }

    // a
    public void kruskal() {
        Vector<IntegerTriple> edges = new Vector<IntegerTriple>();
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            for (int j = i + 1; j < NUMBER_OF_VERTICES; j++) {
                if (adj[i][j] != 0) {
                    edges.add(new IntegerTriple(adj[i][j], i, j));
                }
            }
        }

        Collections.sort(edges);

        UnionFind uf = new UnionFind(NUMBER_OF_VERTICES);
        Vector<IntegerTriple> mst = new Vector<IntegerTriple>();
        int totalWeight = 0;

        for (IntegerTriple edge : edges) {
            int u = edge.getSource();
            int v = edge.getDest();
            if (!uf.isSameSet(u, v)) {
                uf.unionSet(u, v);
                mst.add(edge);
                totalWeight += edge.getWeight();
                if (mst.size() == NUMBER_OF_VERTICES - 1) {
                    break;
                }
            }
        }

        // Print
        System.out.println("Edge \tWeight");
        for (IntegerTriple edge : mst) {
            System.out.println(edge.getSource() + " - " + edge.getDest() + "\t" + edge.getWeight());
        }
        System.out.println("Total weight of MST: " + totalWeight);
    }

    // b
    public void prim(int s) {
        boolean[] visited = new boolean[NUMBER_OF_VERTICES];
        int[] parent = new int[NUMBER_OF_VERTICES];
        int[] cost = new int[NUMBER_OF_VERTICES];

        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            cost[i] = Integer.MAX_VALUE;
            parent[i] = -1;
            visited[i] = false;
        }

        cost[s] = 0;

        for (int count = 0; count < NUMBER_OF_VERTICES; count++) {
            int min_id = -1;
            int minCost = Integer.MAX_VALUE;
            for (int v = 0; v < NUMBER_OF_VERTICES; v++) {
                if (!visited[v] && cost[v] < minCost) {
                    minCost = cost[v];
                    min_id = v;
                }
            }

            if (min_id == -1)
                break;

            visited[min_id] = true;

            for (int v = 0; v < NUMBER_OF_VERTICES; v++) {
                if (adj[min_id][v] != 0 && !visited[v] && adj[min_id][v] < cost[v]) {
                    parent[v] = min_id;
                    cost[v] = adj[min_id][v];
                }
            }
        }

        // Print
        System.out.println("Edge \tWeight");
        int totalWeight = 0;
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            if (parent[i] != -1) {
                System.out.println(parent[i] + " - " + i + "\t" + adj[parent[i]][i]);
                totalWeight += adj[parent[i]][i];
            }
        }
        System.out.println("Total weight of MST: " + totalWeight);
    }

    public void prim() {
        prim(0);
    }
}
