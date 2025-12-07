using System;
using System.Threading;

public static class Program
{
    public static void Main(string[] args)
    {
        Node n1 = new(10, new Node(1), new Node(2));
        Console.WriteLine(SumOfAllNodeVals(n1));
    }


    public static int SumOfAllNodeVals(Node? n)
    {
        if (n is null) return 0;
        return n.Value + SumOfAllNodeVals(n.Left) + SumOfAllNodeVals(n.Right);
    }
}


public class Node
{
    public int Value;
    public Node? Left;
    public Node? Right;

    public Node(int value, Node? left = null, Node? right = null)
    {
        Value = value;
        Left = left;
        Right = right;
    }
}
