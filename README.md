# Customer Segmentation using RFM Analysis and K-Means

Segmenting 5,878 customers of a UK online retailer into 4 business-friendly
groups, to show where revenue comes from and what to do for each group.

## Business Problem

A retail company treats all customers the same. Some customers bring in most
of the revenue, while others have stopped buying. This project groups customers
by their buying behaviour so the business can decide who to reward, who to win
back, and where not to spend money.

## Key Findings

- The top **20%** of customers (Champions) generate about **74%** of total revenue.
- **34%** of customers (Lost Customers) generate under **4%** of revenue.
- Champions and At Risk customers together are 45% of customers but about 90% of revenue.
- At Risk customers are the best win-back target: they have a high past spend and have not left for good.

![Share of customers vs revenue](images/segment_share.png)

## The 4 Segments

| Segment | Customers | Avg Recency (days) | Avg Orders | Avg Spend (£) | Revenue Share |
|---|---|---|---|---|---|
| Champions | 1,196 | 27.7 | 19.3 | 10,731 | 73.9% |
| At Risk | 1,459 | 230.1 | 5.1 | 1,949 | 16.4% |
| Potential Loyalists | 1,250 | 28.3 | 3.1 | 858 | 6.2% |
| Lost Customers | 1,973 | 394.9 | 1.4 | 317 | 3.6% |

![Customer segments](images/segment_scatter.png)

## Dataset

Online Retail II dataset from the UCI Machine Learning Repository: real
transactions of a UK online retailer over two years (about 1 million rows).

## Approach

1. **Data cleaning:** removed rows with no Customer ID, cancelled orders,
   zero or negative quantities and prices, and duplicates
   (from 1,067,371 rows to 779,425 rows, about 27% removed).
2. **RFM features:** for each customer, calculated Recency (days since last
   purchase), Frequency (number of orders) and Monetary (total spend).
3. **Exploration:** found that the data is heavily right-skewed, so applied a
   log transformation.
4. **Scaling:** standardised the three features so each one counts equally.
5. **Choosing K:** compared the elbow method and silhouette scores. K = 2 had
   the highest silhouette score (0.439) but was too coarse to act on, so I
   chose K = 4 (silhouette 0.365).
6. **Clustering:** ran K-Means with K = 4 and named the segments from their
   average RFM values.
7. **Recommendations:** wrote an action plan for each segment (see
   [recommendations.md](recommendations.md)).

## Tools Used

Python, Pandas, NumPy, Matplotlib, Seaborn, scikit-learn, PyCharm

## Project Files

| File | What it does |
|---|---|
| `segmentation.py` | Loads and cleans the data |
| `rfm.py` | Builds the RFM table |
| `eda.py` | Exploration charts and log transformation |
| `kmeans.py` | Scaling, choosing K and running K-Means |
| `name_segments.py` | Names the clusters and calculates revenue share |
| `segments.py` | Segment charts |
| `recommendations.md` | Business recommendations for each segment |
| `images/` | All charts |

## Limitations

- Covers about two years of data from one UK retailer, so results may not
  apply to other businesses.
- RFM uses only purchase behaviour and ignores product type, age or location.
- Segments are a snapshot and should be re-run regularly.
