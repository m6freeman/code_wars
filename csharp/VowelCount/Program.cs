using System.Linq;


// Return the number (count) of vowels in the given string.
// We will consider a, e, i, o, u as vowels for this Kata (but not y).
// The input string will only consist of lower case letters and/or spaces.

string input = "abcde";
string vowels = "aeiou";
int result = input.Count(c => vowels.Contains(char.ToLower(c)));
Console.WriteLine(result);
