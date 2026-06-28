import matplotlib.pyplot as plt

def plot(x, y, path="outputs/result.png"):
    plt.figure()
    plt.plot(x, y)
    plt.savefig(path)
