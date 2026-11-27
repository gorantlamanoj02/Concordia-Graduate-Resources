INSE 6120 - Step 4 Domain Classification

Files:
- domain_classification.csv: each observed host, request count, category, confidence, and classification basis.
- domain_category_counts.csv: request totals by category.
- domain_category_counts.png: bar chart of category totals.

Classification is based on hostnames and available capture context, not a full inspection of each service's purpose or data practices. Confidence is included to make uncertainty visible. A domain's presence does not prove that sensitive information was transmitted. The HAR metadata does not establish what third-party scripts did internally.

Primary dataset scope: 12 selected captures, 983 requests.
