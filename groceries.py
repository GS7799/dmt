#Q1.A supermarket provides Groceries_dataset.csv containing customer transactions (Member_number and itemDescription).

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv("Groceries_dataset.csv")

transactions = df.groupby('Member_number')['itemDescription'].apply(list)

items = transactions.tolist()

from mlxtend.preprocessing import TransactionEncoder

te = TransactionEncoder()
data = te.fit(items).transform(items)

df1 = pd.DataFrame(data, columns=te.columns_)

freq = apriori(df1, min_support=0.05, use_colnames=True)

print("Frequent Itemsets:")
print(freq)

rules = association_rules(freq, metric='confidence', min_threshold=0.6)

rules = rules.sort_values('confidence', ascending=False)

print("\nTop 5 Rules:")
print(rules[['antecedents', 'consequents', 'support',
             'confidence', 'lift']].head(5))
