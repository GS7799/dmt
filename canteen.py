#Q2.Collect a small dataset of 10–15 transactions from your surroundings (e.g., students buying snacks in a canteen). Apply the Apriori algorithm to find frequent combinations. Interpret rules in simple words (e.g., “If students buy Samosa → they also buy Tea”).

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

transactions = [
    ['Samosa', 'Tea'],
    ['Samosa', 'Tea', 'Biscuit'],
    ['Tea', 'Biscuit'],
    ['Samosa', 'Tea'],
    ['Samosa', 'Cold Drink'],
    ['Tea', 'Biscuit'],
    ['Samosa', 'Tea', 'Biscuit'],
    ['Tea', 'Samosa'],
    ['Cold Drink', 'Biscuit'],
    ['Samosa', 'Tea']
]

te = TransactionEncoder()
data = te.fit(transactions).transform(transactions)

df = pd.DataFrame(data, columns=te.columns_)

freq = apriori(df, min_support=0.3, use_colnames=True)

print("Frequent Itemsets:")
print(freq)

rules = association_rules(freq, metric='confidence', min_threshold=0.6)

print("\nAssociation Rules:")
print(rules[['antecedents', 'consequents', 'support', 'confidence']])
