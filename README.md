# Public *Acinetobacter baumannii* genomic surveillance data

## Frozen source cohort

This repository archives the original NCBI Pathogen Detection Isolates SNP Tree Viewer exports used for the study of weighting-unit dependence of reported antimicrobial resistance (AMR) annotation profiles in public *Acinetobacter baumannii* genomic surveillance data.

- Retrieval date: 29 December 2026 (study-recorded archival snapshot).
- Primary cohort: 40,723 distinct versioned Pathogen Detection Target (PDT) records, 83 selected SNP clusters and 970 BioProjects.
- Eligibility: a selected SNP-cluster export contains more than 99 member records. This is a record-count criterion, not a pairwise SNP-distance threshold.
- Source: [NCBI Pathogen Detection](https://www.ncbi.nlm.nih.gov/pathogens/), [data processing documentation](https://www.ncbi.nlm.nih.gov/pathogens/docs/data_processing/).

## Files and integrity

- [`raw_data/`](raw_data/): the 83 original TSV exports, with filenames and bytes preserved.
- [`data_manifest.tsv`](data_manifest.tsv): source filename, versioned SNP-cluster accession, record count, field count, SHA-256 and eligibility flag.
- [`verify_inputs.py`](verify_inputs.py): standard-library verification of the exact file set, original bytes (SHA-256), record counts and all 83 cluster accessions.

To verify a cloned or downloaded copy, run from the repository root:

```sh
python verify_inputs.py
```

The check fails for absent, unexpected, or modified TSVs. The `.gitattributes` file disables Git line-ending conversion for the original data files.

## Interpretation

The source data are NCBI-reported genomic annotations and archival metadata, not an independently sampled epidemiological population or validated antimicrobial susceptibility phenotypes. The cohort is a fixed selected archive and should not be interpreted as the global or national prevalence of phenotypic AMR. The archived files are attributed to NCBI Pathogen Detection and their original data submitters. Consult NCBI's source documentation for interpretation.

## Publication reproducibility package (v1.0.0)

The validated [complete publication package](publication/ab-83-cluster-v1.0.0/AB_83_Cluster_Publication_Reproducibility.zip) includes the original inputs, full-profile and marker analysis scripts, complete aggregate outputs, figure sources, instructions and validation records.

- Version: `ab-83-cluster-v1.0.0`.
- [Release notes](publication/ab-83-cluster-v1.0.0/RELEASE_NOTES.md).
- [ZIP SHA-256 checksum](publication/ab-83-cluster-v1.0.0/SHA256SUMS): `a4343840bdacee06a2cc18cf266467703099f7910e0d7a1205b4edcfbe07b6b7`.
- The embedded 83 source files and 36 aggregate output checksums were independently reverified before public deposition. Original archive bytes are preserved.
