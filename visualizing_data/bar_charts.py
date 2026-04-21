from matplotlib import pyplot as plt

movies = ["Harry Potter", "Cars", "Barbie", "TLOR", "The Notebook"]
num_oscars = [0, 0, 1, 17, 0]

# bars default width 0.8, adding 0.1 to left coordinates
# each bar is centered
xs = [i + 0.1 for i, _ in enumerate(movies)]

plt.bar(xs, num_oscars)

plt.ylabel("# of Academy Awards")
plt.title("My Favorite Movies")

# x-axis with movie names
plt.xticks([i + 0.1 for i, _ in enumerate(movies)], movies)

plt.show()