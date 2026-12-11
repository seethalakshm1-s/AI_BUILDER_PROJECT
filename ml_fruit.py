import math

# Training data
train = [
    ((150, 7.0, 7.5, 8, 6), "apple"),
    ((170, 7.4, 7.8, 8, 7), "apple"),
    ((140, 6.8, 7.2, 7, 6), "apple"),

    ((110, 4.0, 12.0, 9, 9), "banana"),
    ((120, 3.8, 13.0, 9, 9), "banana"),
    ((105, 4.2, 11.5, 8, 8), "banana"),

    ((180, 8.0, 8.5, 6, 5), "orange"),
    ((190, 8.2, 8.0, 7, 6), "orange"),
    ((175, 7.8, 8.2, 6, 5), "orange")
]

# KNN prediction
def predict(item, k=3):
    distances = []

    for features, fruit in train:
        distance = math.dist(item, features)
        distances.append((distance, fruit))

    distances.sort()

    nearest = distances[:k]

    votes = {}

    for distance, fruit in nearest:
        votes[fruit] = votes.get(fruit, 0) + 1

    return max(votes, key=votes.get)


# Test data
test = [
    ((160, 7.2, 7.6, 8, 6), "apple"),
    ((115, 4.0, 12.5, 9, 9), "banana"),
    ((185, 8.1, 8.3, 6, 5), "orange")
]

correct = 0

for features, actual in test:
    result = predict(features)

    print("Features:", features)
    print("Predicted:", result)
    print("Actual:", actual)

    if result == actual:
        correct += 1

    print("--------------------")

print("Correct Predictions:", correct)
print("Total Tests:", len(test))
print("Accuracy:", correct / len(test) * 100, "%")