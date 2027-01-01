import sys

short = "Mia"
long = "Maximilian Alexander the Great"
print("Mia:", sys.getsizeof(short), "bytes")
print("the long name:", sys.getsizeof(long), "bytes")

print("a list with the short name:", sys.getsizeof([short]), "bytes")
print("a list with the long name:", sys.getsizeof([long]), "bytes")
