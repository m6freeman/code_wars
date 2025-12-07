// See https://aka.ms/new-console-template for more information

Console.WriteLine(SquareDigits(9119).ToString());

static int SquareDigits(int n)
{

	string output = "";
	foreach (char digit in n.ToString())
	{
		int.TryParse(digit.ToString(), out int dint);
		dint = dint * dint;
		output += dint.ToString();
	}

	int.TryParse(output, out int out_int);
	return out_int;
}
