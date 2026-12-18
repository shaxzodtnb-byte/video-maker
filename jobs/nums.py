"""Spoken number phrases -> digits in captions."""
NUMS = {"two thousand and two": "2002", "two thousand and six": "2006", "two thousand and seven": "2007", "twenty ten": "2010", "twenty eleven": "2011",
        "twenty twelve": "2012", "twenty sixteen": "2016", "twenty nineteen": "2019", "twenty twenty": "2020", "twenty twenty-three": "2023",
        "twenty twenty-four": "2024", "twenty twenty-five": "2025", "twenty twenty-six": "2026", "nineteen eighty-five": "1985", "nineteen sixty-four": "1964",
        "fifteen billion": "15 billion", "fifty-two billion": "52 billion", "three hundred and fifty million": "350 million", "twenty-one": "21", "twenty-nine": "29",
        "fifty-two": "52", "forty-eight": "48", "fifty-five point five percent": "55.5%", "fifty-five percent": "55%", "two thousand three hundred": "2,300",
        "six hundred thousand": "600,000", "twelve thirty-three": "12:33", "fifty million": "50 million", "one hundred thousand": "100,000", "ten million": "10 million",
        "eight hundred million": "800 million", "twenty-seven kilometres": "27 km", "fifty-seven kilometres": "57 km", "twenty-eight million": "28 million",
        "forty-five degrees Celsius": "45°C", "twelve": "12", "seventeen": "17", "fifteen": "15", "Eight": "8", "Nine": "9", "half a percent": "0.5%",
        "January first": "January 1", "June twenty-third": "June 23", "January thirty-first": "January 31", "May twenty-first": "May 21", "June third": "June 3",
        "April fifteenth": "April 15", "April twenty-eighth": "April 28", "December seventh": "December 7", "July fourth": "July 4", "June first": "June 1",
        "eleven at night": "11 PM"}
U = 'one two three four five six seven eight nine'.split()
T = 'ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
D = 'twenty thirty forty fifty sixty seventy eighty ninety'.split()
def two(n):
    if n < 10: return U[n - 1]
    if n < 20: return T[n - 10]
    return D[n // 10 - 2] + ('-' + U[n % 10 - 1] if n % 10 else '')
for y in range(1900, 2000): NUMS.setdefault(('nineteen ' + (two(y % 100) if y % 100 >= 10 else 'oh ' + two(y % 100))) if y % 100 else 'nineteen hundred', str(y))
for y in range(2001, 2010): NUMS.setdefault('two thousand and ' + U[y - 2001], str(y)); NUMS.setdefault('twenty oh ' + U[y - 2001], str(y))
for y in range(2010, 2031): NUMS.setdefault('twenty ' + two(y % 100), str(y))
NUMS.update({"nine hundred and twenty": "920", "sixteen twelve": "1612", "eighteen twenty-one": "1821", "eighteen twenty-three": "1823",
             "sixteen thousand": "16,000", "twenty-eight thousand": "28,000", "eight hundred": "800", "five million": "5 million", "one point three billion": "1.3 billion",
             "nine hundred": "900", "three percent": "3%", "sixty percent": "60%", "fifty-one point nine percent": "51.9%", "seventeen point four million": "17.4 million",
             "sixteen point one million": "16.1 million", "five hundred euro": "€500", "five cents": "5 cents", "twenty-first": "21st", "forty-seven": "47",
             "one thousand degrees": "1,000 degrees", "three hundred million": "300 million", "two thousand": "2000", "April fourteenth": "April 14",
             "April sixteenth": "April 16", "April eighteenth": "April 18", "April twenty-third": "April 23", "January first": "January 1"})
