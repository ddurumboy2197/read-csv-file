import csv

def chiqar_csv(fayl_nomi):
    with open(fayl_nomi, 'r') as f:
        reader = csv.reader(f)
        for satr in reader:
            print(satr)

chiqar_csv('ma'lumotlar.csv')
```

```python
import pandas as pd

def chiqar_csv(fayl_nomi):
    df = pd.read_csv(fayl_nomi)
    print(df)

chiqar_csv('ma'lumotlar.csv')
