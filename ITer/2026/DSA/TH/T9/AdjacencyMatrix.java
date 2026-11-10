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

    public void setEgde(int vertexSource, int vertexDestination, int weight) {
        try {
            adj[vertexSource][vertexDestination] = weight;
            adj[vertexDestination][vertexSource] = weight;
        } catch (ArrayIndexOutOfBoundsException indexBounce) {
            System.out.println("The vertex is invalid");
        }
    }

    public void setEdge(int vertexSource, int vertexDestination, int weight) {
        setEgde(vertexSource, vertexDestination, weight);
    }

    public int getEgde(int vertexSource, int vertexDestination) {
        try {
            return adj[vertexSource][vertexDestination];
        } catch (ArrayIndexOutOfBoundsException indexBounce) {
            System.out.println("The vertex is invalid");
        }
        return -1;
    }

    public int getEdge(int vertexSource, int vertexDestination) {
        return getEgde(vertexSource, vertexDestination);
    }

    public void printGraph() {
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            for (int j = 0; j < NUMBER_OF_VERTICES; j++) {
                System.out.print(adj[i][j] + " ");
            }
            System.out.println();
        }
    }

    // 1
    public int countVertices() {
        return NUMBER_OF_VERTICES;
    }

    public int countEdges() {
        int count = 0;
        boolean isSymmetric = true;
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            for (int j = 0; j < NUMBER_OF_VERTICES; j++) {
                if (adj[i][j] != adj[j][i]) {
                    isSymmetric = false;
                    break;
                }
            }
        }
        if (isSymmetric) {
            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                for (int j = i; j < NUMBER_OF_VERTICES; j++) {
                    if (adj[i][j] != 0) {
                        count++;
                    }
                }
            }
        } else {
            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                for (int j = 0; j < NUMBER_OF_VERTICES; j++) {
                    if (adj[i][j] != 0) {
                        count++;
                    }
                }
            }
        }
        return count;
    }

    public void enumerateNeighbors(int u) {
        if (u >= 0 && u < NUMBER_OF_VERTICES) {
            System.out.print("Neighbors of " + u + ": ");
            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                if (adj[u][i] != 0) {
                    System.out.print(i + " ");
                }
            }
            System.out.println();
        } else {
            System.out.println("The vertex is invalid");
        }
    }

    public boolean hasEdge(int u, int v) {
        if (u >= 0 && u < NUMBER_OF_VERTICES && v >= 0 && v < NUMBER_OF_VERTICES) {
            return adj[u][v] != 0;
        }
        return false;
    }

    public boolean checkEdge(int u, int v) {
        return hasEdge(u, v);
    }

    // 4
    public AdjacencyList convertToAL() {
        AdjacencyList al = new AdjacencyList(NUMBER_OF_VERTICES);
        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            for (int j = 0; j < NUMBER_OF_VERTICES; j++) {
                if (adj[i][j] != 0) {
                    al.addEdge(i, j);
                }
            }
        }
        return al;
    }

    // 5a
    public void BFS(int s) {
        if (s < 0 || s >= NUMBER_OF_VERTICES)
            return;
        boolean visited[] = new boolean[NUMBER_OF_VERTICES];
        Queue<Integer> queue = new LinkedList<Integer>();

        visited[s] = true;
        queue.add(s);

        while (!queue.isEmpty()) {
            int x = queue.poll();
            System.out.print(x + " ");

            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                if (adj[x][i] != 0 && visited[i] == false) {
                    queue.add(i);
                    visited[i] = true;
                }
            }
        }
        System.out.println();
    }

    // 5b
    public void DFS_recur(int v, boolean[] visited) {
        visited[v] = true;
        System.out.print(v + " ");

        for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
            if (adj[v][i] != 0 && visited[i] == false) {
                DFS_recur(i, visited);
            }
        }
    }

    public void DFS(int s) {
        if (s < 0 || s >= NUMBER_OF_VERTICES)
            return;
        boolean[] visited = new boolean[NUMBER_OF_VERTICES];
        DFS_recur(s, visited);
        System.out.println();
    }

    // 5c
    public void DFS_stack(int s) {
        if (s < 0 || s >= NUMBER_OF_VERTICES)
            return;
        boolean[] visited = new boolean[NUMBER_OF_VERTICES];
        Stack<Integer> stack = new Stack<Integer>();

        stack.push(s);
        visited[s] = true;
        System.out.print(s + " ");

        while (!stack.isEmpty()) {
            int current = stack.peek();
            boolean hasUnvisitedNeighbor = false;

            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                if (adj[current][i] != 0 && !visited[i]) {
                    visited[i] = true;
                    System.out.print(i + " ");
                    stack.push(i);
                    hasUnvisitedNeighbor = true;
                    break;
                }
            }

            if (!hasUnvisitedNeighbor) {
                stack.pop();
            }
        }
        System.out.println();
    }

    // 5d
    public boolean isReachable(int u, int v) {
        if (u < 0 || u >= NUMBER_OF_VERTICES || v < 0 || v >= NUMBER_OF_VERTICES) {
            return false;
        }
        if (u == v)
            return true;

        boolean[] visited = new boolean[NUMBER_OF_VERTICES];
        Queue<Integer> queue = new LinkedList<Integer>();

        visited[u] = true;
        queue.add(u);

        while (!queue.isEmpty()) {
            int x = queue.poll();
            if (x == v)
                return true;

            for (int i = 0; i < NUMBER_OF_VERTICES; i++) {
                if (adj[x][i] != 0 && !visited[i]) {
                    if (i == v)
                        return true;
                    visited[i] = true;
                    queue.add(i);
                }
            }
        }
        return false;
    }

    public boolean IsReachable(int u, int v) {
        return isReachable(u, v);
    }
}
