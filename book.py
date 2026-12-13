#Q1. File: bookstore.csv

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

df = pd.read_csv("bookstore.csv")

transactions = df['Items'].apply(lambda x: x.split(','))

te = TransactionEncoder()
data = te.fit(transactions).transform(transactions)

df1 = pd.DataFrame(data, columns=te.columns_)

freq = apriori(df1, min_support=0.4, use_colnames=True)

print("Frequent Itemsets:")
print(freq)

rules = association_rules(freq, metric='confidence', min_threshold=0.6)

print("\nStrong Rules:")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(5))
