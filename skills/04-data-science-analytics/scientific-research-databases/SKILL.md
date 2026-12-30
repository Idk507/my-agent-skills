---
name: scientific-research-databases
description: "Query biomedical, genomics, protein structure, and literature databases (PubMed, arXiv, OpenAlex, UniProt, PDB, AlphaFold, ClinVar, ChEMBL, gnomAD). Do not invent citations or IDs."
domain: 04-data-science-analytics
source: https://github.com/google-deepmind/science-skills
license: "Apache-2.0 / CC-BY-4.0"
---
<!-- Attribution: Synthesized from google-deepmind/science-skills (https://github.com/google-deepmind/science-skills) | License: Apache-2.0 / CC-BY-4.0 -->
# Scientific Research Databases

> **Source**: [google-deepmind/science-skills](https://github.com/google-deepmind/science-skills) &nbsp;|&nbsp; **Domain**: `04-data-science-analytics` &nbsp;|&nbsp; **License**: `Apache-2.0 / CC-BY-4.0`

## Coverage (34 Verified Upstream Skills Consolidated)
- **Literature**: `literature-search-arxiv`, `literature-search-biorxiv`, `literature-search-europepmc`, `literature-search-openalex`, `pubmed-database`.
- **Proteins & Structure**: `alphafold-database-fetch-and-analyze`, `foldseek-structural-search`, `pdb-database`, `protein-sequence-msa`, `protein-sequence-similarity-search`, `uniprot-database`, `interpro-database`, `pymol`.
- **Genomics & Variants**: `alphagenome-single-variant-analysis`, `clinvar-database`, `dbsnp-database`, `encode-ccres-database`, `ensembl-database`, `gnomad-database`, `gtex-database`, `jaspar-database`, `ncbi-sequence-fetch`, `ucsc-conservation-and-tfbs`, `unibind-database`.
- **Drugs, Pathways & Clinical**: `chembl-database`, `clinical-trials-database`, `embl-ebi-ols`, `human-protein-atlas-database`, `openfda-database`, `opentargets-database`, `pubchem-database`, `quickgo-database`, `reactome-database`, `string-database`.

## Environment & Execution
- Use `uv` for isolated Python environments; store optional keys (e.g., `ALPHAGENOME_API_KEY`) in `~/.env`.
- Always cite exact accession IDs, DOIs, PMIDs, or URLs returned by live API responses.
