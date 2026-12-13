#Q1. A supermarket has the following transactions:
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

transactions = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter', 'Beer'],
    ['Milk', 'Bread', 'Butter', 'Beer'],
    ['Milk', 'Bread'],
    ['Bread', 'Butter']
]

te = TransactionEncoder()
data = te.fit(transactions).transform(transactions)

df = pd.DataFrame(data, columns=te.columns_)

freq = apriori(df, min_support=0.6, use_colnames=True)

print("Frequent Itemsets:")
print(freq)

rules = association_rules(freq, metric='confidence', min_threshold=0.7)

print("\nStrong Rules:")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
