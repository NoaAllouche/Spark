import sys
from pyspark import SparkContext, SparkConf

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: longest_word <input_folder>", file=sys.stderr)
        sys.exit(-1)

    conf = SparkConf().setAppName("exercise4")
    sc = SparkContext(conf=conf)

    text_file = sc.textFile("s3a://" + sys.argv[1])

    words = text_file.flatMap(lambda line: line.split()) \
        .map(lambda word: word.rstrip(",.")) \
        .filter(lambda word: word.isalpha())

    longest_word = words.reduce(
        lambda a, b: a if len(a) >= len(b) else b
    )

    print("--------------------------------------------")
    print("Longest word:", longest_word)
    print("Length:", len(longest_word))
    print("--------------------------------------------")

    sc.stop()
