import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# 🎯 1. داده‌ی نمونه دوبعدی (مثل دو خوشه جدا)
X = np.array([
    [1, 2],
    [1, 4],
    [1, 0],
    [10, 2],
    [10, 4],
    [10, 0],
    [5, 2],
    [6, 2],
    [4, 3],
    [9, 1]
])

# 🎯 2. امتحان مقدارهای مختلف برای k
inertias = []  # مقدار تابع هزینه (جمع فاصله‌ها)
K_values = range(1, 10)

for k in K_values:
    kmeans = KMeans(n_clusters=k, random_state=0, n_init=10)
    kmeans.fit(X)
    inertias.append(kmeans.inertia_)

# 🎯 3. رسم نمودار Elbow (آرنج)
plt.figure(figsize=(8, 5))
plt.plot(K_values, inertias, 'o-', color='royalblue')
plt.title("روش آرنج برای انتخاب تعداد خوشه‌ها")
plt.xlabel("تعداد خوشه‌ها (k)")
plt.ylabel("تابع هزینه (Inertia)")
plt.grid(True)
plt.show()

# 🎯 4. انتخاب k مناسب (مثلاً جایی که نمودار شکست واضح داره)
best_k = 2  # با چشم دیده می‌شه در این داده‌ها k=2 مناسب است
kmeans = KMeans(n_clusters=best_k, random_state=0, n_init=10)
kmeans.fit(X)

# 🎯 5. رسم خوشه‌ها و مراکز نهایی
plt.figure(figsize=(7, 5))
plt.scatter(X[:, 0], X[:, 1], c=kmeans.labels_, cmap='rainbow', s=80)
plt.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
            color='black', marker='X', s=200, label='مراکز خوشه')
plt.title(f"خوشه‌بندی K-Means با k = {best_k}")
plt.xlabel("ویژگی ۱")
plt.ylabel("ویژگی ۲")
plt.legend()
plt.grid(True)
plt.show()
