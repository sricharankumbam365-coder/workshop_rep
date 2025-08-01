with open("source.txt", "r") as src, open("dest.txt", "w") as dst:
    dst.write(src.read().upper())
