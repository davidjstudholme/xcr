# Interpreting the two historical Xcr groups

The February 2024 slide annotations divide the material into Xcr clades I and II. They include tentative race labels and observations qualified by question marks. Race 3 appears in comments on both groups, with uncertainty in group I. A clade number therefore cannot serve as a race code. The slide numbering has no verified correspondence to nodes in the later accession-labelled tree.

### German collection records

The draft collection account associates the following WHRI identifiers with three plant sources. Assembly identifiers come from the [archived metadata](../99_genomes_metadata/genomes-metadata.tsv). A repeated collection number does not establish that two BioSamples represent identical material.

| WHRI | Reported source | Metadata assemblies |
| --- | --- | --- |
| 10003 | Wallflower | GCF_003410125.1, GCF_035011725.1 |
| 10004 | Shepherd’s purse | GCF_003410095.1, GCF_035011325.1 |
| 10005 | Shepherd’s purse | GCF_035011585.1 |
| 10006 | Rucola | GCF_003410105.1, GCF_035012085.1 |

The historical alias for WHRI 10006 is Xcr138rucF. The two WHRI records have distinct BioSamples (SAMN09828752 and SAMN36315908). The bare strain name 10006 on GCF_028750395.1 lacks the WHRI prefix. Keep it separate. WHRI 10004 also illustrates a metadata difference. One record says *campestris* and the other leaves the pathovar empty. A blank field supplies no biological evidence.

[Inoue, Fujikawa and Takikawa (2021)](https://doi.org/10.1007/s00253-021-11159-4) discuss distinguishing pv. *campestris* and pv. *raphani*. The paper does not establish race assignments for the archive.

## Historical labels shared by both archives

The [historical index](historical_labels.tsv) transcribes seven Xci and four Xcr entries from a working accession list. All eleven have candidates in both repositories with matching strain text, accession digits and version. The original list uses GenBank and the metadata use RefSeq. Confirm the pairing from an assembly report before merging records. These selected entries do not define the full study population.

## Tree identifier audit

Of 687 tips, 684 match metadata accessions exactly. GCA_035026385.1 and GCA_035026585.1 have no corresponding metadata row. The remaining tip is labelled WHRI_5212__NCPPB_528__campestris. GCA_035026865.1 (WHRI 6383, NCPPB 2857) occurs only in the metadata comparison. Preserve these three similar accession numbers separately.

GCA_035023825.1 also appears as an accession tip and maps to WHRI 5212 (NCPPB 528). The separate named tip may represent the reference. Retain both tips until input provenance resolves the apparent duplication.

The [tip ledger](tree_labels.tsv) compares the later tree directly with metadata. The [earlier audit](../ARCHIVE_AUDIT.md) compares an accession list with metadata. These are separate comparisons. NA indicates a missing identifier or field. A prefix candidate is a lead for review, not a verified assembly pair.

Run from the repository root with Python 3 to check the archived ledger. The parser expects the unquoted labels and branch lengths in this tree.

```bash
python3 scripts/audit_tree_labels.py | diff -u docs/tree_labels.tsv -
```
