#Q2. A bookstore records these transactions:
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

transactions = [
    ['Book', 'Pen', 'Notebook'],
    ['Book', 'Pen'],
    ['Book', 'Notebook'],
    ['Pen', 'Notebook'],
    ['Book', 'Pen', 'Notebook']
]

te = TransactionEncoder()
data = te.fit(transactions).transform(transactions)

df = pd.DataFrame(data, columns=te.columns_)

freq = apriori(df, min_support=0.5, use_colnames=True)

print("Frequent Itemsets:")
print(freq)

rules = association_rules(freq, metric='confidence', min_threshold=0.6)

print("\nAssociation Rules:")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
