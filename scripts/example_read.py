"""Read one year of class probabilities with the inventory classes (run from the repository root).
Usage: python scripts/example_read.py [design] [year]   e.g. python scripts/example_read.py SPEC4t 2025"""
import sys
import pandas as pd
design = sys.argv[1] if len(sys.argv) > 1 else 'SPEC4t'; year = int(sys.argv[2]) if len(sys.argv) > 2 else 2025
cls = pd.read_parquet('data/points/nfi_classes.parquet')
p = pd.read_parquet(f'data/probabilities/{design}/prob_{design}_{year}.parquet')
d = cls.merge(p, on='pid')
d = d[d.n_obs >= 3]
print(f'{design} {year}: {len(d):,} points with at least 3 usable observations')
print(d.groupby('nfi4_class')[['p_CON', 'p_BRD', 'p_BAM', 'p_NF']].mean().round(3))
