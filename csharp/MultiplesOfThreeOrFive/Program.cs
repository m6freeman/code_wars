// If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.
// Finish the solution so that it returns the sum of all the multiples of 3 or 5 below the number passed in.
// Additionally, if the number is negative, return 0.
// Note: If the number is a multiple of both 3 and 5, only count it once.

using System.Diagnostics;
using System.Linq;

public class Program
{
    private static System.Int64 Arg;


    public static void Main(string[] args)
    {
        Trace.Assert(args.Count() == 1);
        Trace.Assert(System.Int64.TryParse(args[0], out Arg));
        Stopwatch stopwatch = new();
        stopwatch.Start();
        System.Int64 result = SumOfMultiples(Arg);
        stopwatch.Stop();
        Console.WriteLine($"{nameof(SumOfMultiples)} completed in {stopwatch.ElapsedMilliseconds} ms:\t{result}");
        stopwatch.Start();
        result = Solution(Arg);
        stopwatch.Stop();
        Console.WriteLine($"{nameof(Solution)} completed in {stopwatch.ElapsedMilliseconds} ms:\t{result}");
    }


    private static System.Int64 SumOfMultiples(System.Int64 arg)
    {
        return Enumerable.LongRange(0, arg).Where(j => j % 3 == 0 || j % 5 == 0).Sum();
    }


    public static System.Int64 Solution(System.Int64 v)
    {
        System.Int64 d = --v / 3, b = v / 5, O = d / 5;
        return v > 0 ? (d++ * d * -~-~-~0 + (b++ * b - O * ++O * -~-~-~0) * 5) >> 1 : 0;
    }
}
