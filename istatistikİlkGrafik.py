import matplotlib.pyplot as plt

x = ["fiyat", "satıcı d.", "yıldız", "yorum", "site g.", "ürün g."]
y = [4, 2, 3, 1, 1, 1]

plt.bar(x, y, color="pink")
plt.title("Satın alma faktörleri")
plt.xlabel("faktörler")
plt.ylabel("frekanslar")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.show()
