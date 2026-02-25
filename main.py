import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_json('/home/gpahomov/Nextcloud/Yakov/dz9/events.json')

signature_counts = df['signature'].value_counts()
print("Распределение типов событий:")
print(signature_counts)

plt.figure(figsize=(10, 6))
sns.countplot(data=df, y='signature', order=signature_counts.index)
plt.title('Распределение типов событий информационной безопасности')
plt.xlabel('Количество событий')
plt.ylabel('Тип события')
plt.tight_layout()
plt.show()
