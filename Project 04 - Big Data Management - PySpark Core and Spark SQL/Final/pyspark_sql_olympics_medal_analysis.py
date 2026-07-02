# Importing the system module "sys", which provides access to system-specific functions 
# such as handling command-line arguments, exiting programs, and interacting with standard I/O.
import sys

# Importing "SparkConf" and "SparkContext" from the "pyspark" package.
# - "SparkConf" is used to configure settings for a Spark application (e.g., app name, execution mode).
# - "SparkContext" serves as the main entry point to Spark, managing distributed computations
#   and interactions with a Spark cluster. Only **one** instance of "SparkContext" should exist per application.
from pyspark import SparkConf, SparkContext

# Importing the "sqrt" function from the "math" module, which calculates the square root of a given number.
from math import sqrt

# Defining a user-defined function named "loadMovieNames" using the "def" keyword.
def loadMovieNames():
    # Initializing an empty dictionary "movieNames" to store movie ID as keys and movie names as values.
    movieNames = {}

    # Using the "with open()" statement to safely open and read the file.
    # - "itemfile.txt" is located in "/home/cloudera/moviedata/".
    # - The "with" keyword ensures the file is automatically closed after execution.
    with open("/home/cloudera/moviedata/itemfile.txt") as f:
        
        # Iterating over each line in the file using a "for" loop.
        for line in f:
            # Splitting the line into multiple parts based on the delimiter '|'.
            # - This creates a list "fields", where each element represents a different piece of movie metadata.
            fields = line.split('|')

            # Storing the movie ID (first field) as an integer and mapping it to the movie name (second field).
            # - The dictionary "movieNames" uses movie ID as keys and movie names as values.
            # - The movie name is processed to ensure ASCII compatibility by encoding and decoding it.
            #   (Note: In Python 3, decoding may not be necessary unless dealing with non-ASCII characters.)
            movieNames[int(fields[0])] = fields[1].encode('ascii', 'ignore').decode('ascii')

    # Returning the constructed dictionary containing movie IDs and their corresponding names.
    return movieNames

# Define a function to create movie pairs from a single user's ratings
def makePairs((user, ratings)):
    # Extract the first movie and its rating
    (movie1, rating1) = ratings[0]
    # Extract the second movie and its rating
    (movie2, rating2) = ratings[1]
    # Return a key-value pair:
    # - Key: tuple of movie IDs (movie1, movie2)
    # - Value: tuple of their ratings (rating1, rating2)
    return ((movie1, movie2), (rating1, rating2))

# Define a function to filter out duplicate or self-comparison movie pairs
def filterDuplicates((userID, ratings)):
    # Extract the first movie and its rating
    (movie1, rating1) = ratings[0]
    # Extract the second movie and its rating
    (movie2, rating2) = ratings[1]
    # Return True only if movie1 ID is less than movie2 ID
    # This avoids self-pairs and ensures each pair is considered once (A,B but not B,A)
    return movie1 < movie2
  

# Define a function to compute cosine similarity between two movies based on ratings
def computeCosineSimilarity(ratingPairs):
    # Initialize the number of rating pairs
    numPairs = 0
    # Initialize accumulators for vector magnitude and dot product calculations
    sum_xx = sum_yy = sum_xy = 0
    # Loop over all rating pairs
    for ratingX, ratingY in ratingPairs:
        # Accumulate square of ratingX for movie1
        sum_xx += ratingX * ratingX
        # Accumulate square of ratingY for movie2
        sum_yy += ratingY * ratingY
        # Accumulate product of ratingX and ratingY
        sum_xy += ratingX * ratingY
        # Increment the number of rating pairs
        numPairs += 1

    # Compute the numerator for cosine similarity (dot product)
    numerator = sum_xy
    # Compute the denominator (product of vector magnitudes)
    denominator = sqrt(sum_xx) * sqrt(sum_yy)

    # Initialize cosine similarity score to 0
    score = 0
    # If denominator is non-zero, calculate cosine similarity
    if (denominator):
        score = (numerator / (float(denominator)))

    # Return the similarity score and number of rating pairs used
    return (score, numPairs)

# Creating a SparkConf object to configure the Spark application.
# - setMaster("local[*]") tells Spark to run locally using all available CPU cores.
# - setAppName("MovieSimilarities") sets the name of the Spark application.
conf = SparkConf().setMaster("local[*]").setAppName("MovieSimilarities")

# Initializing the SparkContext with the above configuration.
# This connects the program to the Spark cluster and acts as the entry point to Spark functionality.
sc = SparkContext(conf = conf)

# Printing a message on the console to indicate the start of movie names loading.
# Print message - Loading movie names...
print "\nLoading movie names..."

# Calling the "loadMovieNames" function to load movie names into a dictionary (movie ID → movie name) as key - value pairs.
nameDict = loadMovieNames()

# Reading the raw ratings data file into an RDD using "textFile".
# Each line contains a userID, movieID, and rating.
data = sc.textFile("file:///home/cloudera/moviedata/datafile2.txt")

# Splitting each line into components (userID, movieID, rating) using map and split.
# Then converting:
# - userID to int,
# - movieID to int,
# - rating to float,
# and storing them as (userID, (movieID, rating)) tuples.
# Sample Output Format: [(userID 1, (movieID1, rating1)), 
# (userID 2, (movieID2, rating2)), 
# (userID 3, (movieID3, rating3))]
ratings = data.map(lambda l: l.split()).map(lambda l: (int(l[0]), (int(l[1]), float(l[2]))))

# Joining the ratings RDD with itself on userID.
# This creates all possible movie pairs rated by the same user.
# Sample Output format: [(userID 1, ((movie1, rating1), (movie2, rating2))), 
# (userID 1, ((movie1, rating1), (movie3, rating3))),
# (userID 1, ((movie1, rating1), (movie4, rating4)))]
joinedRatings = ratings.join(ratings)

# Filtering out duplicate and self-pairs (e.g., (movieA, movieA)) using "filterDuplicates".
# Only pairs where movie1 < movie2 are retained to avoid redundant comparisons - Only unique pairs.
# Sample Output format: [(userID 1, ((movie1, rating1), (movie2, rating2))), 
# (userID 1, ((movie1, rating1), (movie3, rating3))),
# (userID 1, ((movie1, rating1), (movie4, rating4)))]
uniqueJoinedRatings = joinedRatings.filter(filterDuplicates)

# Transforming the RDD into key-value pairs of ((movie1, movie2), (rating1, rating2)).
# This is needed to group ratings by movie pairs.
# Sample Output Format: [((movie1, movie2), (rating1, rating2)),
# ((movie1, movie3), (rating1, rating3)),
# ((movie1, movie4), (rating1, rating4))]
moviePairs = uniqueJoinedRatings.map(makePairs)

# Grouping all rating pairs by movie pair key.
# Sample Output Format: ((movie1, movie2), [ (rating1, rating2), (rating1, rating2), ... ])
moviePairRatings = moviePairs.groupByKey()

# For each movie pair, compute the cosine similarity based on rating vectors.
# Sample Output Format: ((movie1, movie2), (similarityScore, number of rating pairs used))
# The result is cached in memory for repeated access.
moviePairSimilarities = moviePairRatings.mapValues(computeCosineSimilarity).cache()

# Checking if a movie ID has been passed as a command-line argument.
if (len(sys.argv) > 1):

    # Minimum similarity score required to consider a movie pair as similar.
    scoreThreshold = 0.10

    # Minimum number of users who must have rated both movies.
    coOccurenceThreshold = 2

    # Parsing the movie ID from the command-line argument.
    movieID = int(sys.argv[1])

    # Filtering results to:
    # - Only include movie pairs involving the input movie.
    # - Ensure similarity score and co-occurrence exceed thresholds.
    filteredResults = moviePairSimilarities.filter(lambda((pair,sim)): \
        (pair[0] == movieID or pair[1] == movieID) \
        and sim[0] > scoreThreshold and sim[1] > coOccurenceThreshold)

    # Reformatting (sim, pair) so we can sort by similarity score.
    # Sorting results in descending order by similarity score.
    # Taking top 10 most similar movies.
    results = filteredResults.map(lambda((pair,sim)): (sim, pair)).sortByKey(ascending = False).take(10)

    # Printing a header indicating which movie's similar results are being shown.
    print "Top 10 similar movies for " + nameDict[movieID]

    # Iterating through the top 10 similar movies.
    for result in results:

        # Extracting similarity score and movie pair from result.
        (sim, pair) = result

        # Getting the first element of the list of the movie pairs.
        similarMovieID = pair[0]

        # If the current movie ID is the one we’re comparing to using "if" statement.
        if (similarMovieID == movieID):

            # If similarMovieID matches the value of movieID, then change the value of similarmovieID to that of the 
            # 2nd element of the movie pairs list.
            similarMovieID = pair[1]

        # Printing the name of the similar movie along with similarity score and co-occurrence strength.
        print nameDict[similarMovieID] + "\tscore: " + str(sim[0]) + "\tstrength: " + str(sim[1])

#Sample Final Output of print nameDict Looping for 10 times:
# Movie Name 1		score: 0.9996		strength: 3  - Iteration 1
# Movie Name 2		score: 0.9995		strength: 4  - Iteration 2
# Movie Name 3		score: 0.9995		strength: 7  - Iteration 3
# Movie Name 4		score: 0.9992		strength: 3  - Iteration 4
# Movie Name 5		score: 0.9992		strength: 3  - Iteration 5
# Movie Name 6		score: 0.9963		strength: 3  - Iteration 6
# Movie Name 7		score: 0.9959		strength: 5  - Iteration 7
# Movie Name 8		score: 0.9952		strength: 5  - Iteration 8
# Movie Name 9		score: 0.9949		strength: 3  - Iteration 9
# Movie Name 10   score: 0.9949		strength: 3  - Iteration 10
