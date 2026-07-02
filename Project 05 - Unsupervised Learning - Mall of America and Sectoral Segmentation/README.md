# Unsupervised Learning — Behavioral and Sectoral Segmentation

**Term:** Term 1 · **Subject:** Machine Learning

## Situation / Objective
Two segmentation problems: (1) group mall visitors by device dwell-time and engagement patterns from a real device-tracking dataset (7,705 devices, 3,533 unique — including an Apple vs. non-Apple split), and (2) group pharmaceutical companies by financial performance using ratios sourced from Screener.in.

## Task
- Clean and filter the raw device logs (remove employees and short-duration records).
- Segment visitors using unsupervised clustering and profile each segment.
- Engineer financial ratios for the pharma companies and cluster them into interpretable performance groups.

## Actions
- Filtered out employee devices and sub-1800-second visits from the Mall of America dataset before clustering.
- Applied k-means with the elbow method and silhouette score to select cluster count, then profiled segments (e.g., Apple vs. non-Apple visitor behavior).
- Built ratio-based features for the pharma sector data and applied a parallel segmentation approach to group companies by performance profile.

## Results / Summary
Distinct, interpretable visitor-behavior segments for the mall dataset and company-performance clusters for the pharma sector, each validated with standard cluster-quality diagnostics.

## Repository contents
- `Final submission/mall_visitor_behavioral_segmentation.ipynb`
- `Final submission/pharma_company_segmentation_part1.ipynb`
- `Final submission/pharma_company_segmentation_part2.ipynb`

