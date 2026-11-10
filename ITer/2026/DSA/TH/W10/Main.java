public class Main {
    public static void main(String[] args) {
        String filePath = (args.length > 0) ? args[0] : "input.txt";
        AdjacencyMatrix graph = new AdjacencyMatrix(filePath);

        System.out.println("AM:");
        graph.printGraph();
        System.out.println();

        System.out.println("a.");
        graph.kruskal();
        System.out.println();

        System.out.println("b");
        graph.prim(0);
    }
}
