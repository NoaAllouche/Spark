# Spark Assignment - Noa & Mor

Introduction to Big Data

## Technologies
- Apache Spark
- Python (PySpark)
- AWS EMR
- HDFS
- Amazon S3

## Exercise 1 - Number of Tasks

Changed the number of partitions in the second stage to 5.

![Exercise 1](screenshots/exercise1_output.png)

## Exercise 2 - Distinct Words and Caching

Counted all distinct words and used caching to avoid
reading the input files again.

Total distinct words: 77,927

![Exercise 2](screenshots/exercise2_output.png)

## Exercise 3 - Amazon S3

Changed the input source from HDFS to Amazon S3
using the s3a protocol.

![Exercise 3](screenshots/exercise3_output.png)

## Exercise 4 - Longest Word

Used Spark's reduce function to find the longest
word containing only alphabetic characters.

Longest word: straightforwardness

Length: 19

![Exercise 4](screenshots/exercise4_output.png)

## Exercise 5 - Count Words in Line

Found the line containing the largest number of words
across all three books.

Maximum number of words: 51

![Exercise 5](screenshots/exercise5_output.png)
