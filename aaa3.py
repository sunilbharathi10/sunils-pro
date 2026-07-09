from textblob import TextBlob

text = "This movie is amazing"

analysis = TextBlob(text)

print(analysis.sentiment)