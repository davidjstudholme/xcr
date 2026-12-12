"""Audit identifiers in this archive's unquoted FastTree output, offline."""
from pathlib import Path
import csv
import re
import sys

root = Path(__file__).resolve().parents[1]
tree, = (root / '05_workdir/results/trees').glob('*.fasttree')
with (root / '99_genomes_metadata/genomes-metadata.tsv').open() as handle:
    rows = list(csv.DictReader(handle, delimiter='\t'))
meta = {row['AssemblyAccession']: row for row in rows}
if len(meta) != len(rows):
    raise ValueError('Repeated metadata accession')
text = tree.read_text().strip()
tips = re.findall(r'[(,]([^(),:]+):', text)
if len(tips) != text.count(',') + 1 or not text.endswith(';'):
    raise ValueError('Unexpected Newick format')
out = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
out.writerow(['status','tree_label','tree_accession','metadata_accession','strain','biosample'])
seen = set()
for tip in tips:
    match = re.match(r'(GC[AF]_\d+)[_.](\d+)(?:_|$)', tip)
    if not match:
        out.writerow(['name_only',tip,'NA','NA','NA','NA'])
        continue
    acc = '.'.join(match.groups())
    alt = ('GCF' if acc.startswith('GCA') else 'GCA') + acc[3:]
    key = acc if acc in meta else alt if alt in meta else ''
    status = 'exact' if key == acc else 'prefix_candidate' if key else 'tree_only'
    row = meta.get(key, {})
    out.writerow([status,tip,acc,key or 'NA',row.get('Strain','NA'),row.get('BioSampleAccn','NA')])
    seen.add(key)
for key in sorted(meta.keys() - seen):
    out.writerow(['metadata_only','NA','NA',key,meta[key]['Strain'],meta[key]['BioSampleAccn']])
