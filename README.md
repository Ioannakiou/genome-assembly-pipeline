# De Novo Genome Assembly Pipeline

A reproducible de novo genome assembly pipeline implemented using Bash 
and Python, demonstrating a complete assembly workflow on real 
*E. coli* K-12 sequencing data (NCBI SRA: SRR1553607).

## What is De Novo Assembly?

De novo assembly reconstructs a genome sequence purely from sequencing 
reads, without using a reference genome as a guide. This is essential 
when working with novel organisms or poorly characterised genomes.

## Pipeline Overview
```
FASTQ reads (SRR1553607)
        ↓
Quality Control (FastQC)
        ↓
De Novo Assembly (SPAdes --isolate)
        ↓
Assembly Quality Assessment (QUAST)
        ↓
Contig Analysis & Visualisation (Python)
```

## Tools Used

| Tool | Version | Purpose |
|------|---------|---------|
| FastQC | 0.12+ | Sequencing quality control |
| SPAdes | 3.15.5 | De novo genome assembly |
| QUAST | 5.2.0 | Assembly quality assessment |
| Python | 3.x | Contig analysis & visualisation |
| pandas | 2.x | Data analysis |
| matplotlib | 3.x | Visualisation |
| Biopython | 1.x | FASTA file parsing |

## Dataset

- **Sample:** E. coli K-12 (SRR1553607) from NCBI SRA
- **Reference genome size:** ~4.6 Mb
- **Reads used:** 203,445 paired-end reads (~101bp)
- **Estimated coverage:** ~4.5x

## Project Structure
```
genome-assembly-pipeline/
│
├── data/                         # Raw FASTQ files (not tracked by git)
├── results/                      # Pipeline outputs (not tracked by git)
│   ├── spades_assembly/          # SPAdes assembly output
│   ├── quast_report/             # QUAST quality report
│   ├── assembly_summary.csv      # Parsed contig statistics
│   ├── contig_lengths.png        # Contig length distribution
│   ├── gc_content.png            # GC content distribution
│   └── cumulative_length.png     # Cumulative assembly length plot
│
├── scripts/
│   ├── assembly_pipeline.sh      # Main Bash pipeline
│   └── assembly_stats.py         # Python contig analysis
│
├── requirements.txt              # Python dependencies
└── README.md
```

## Results

- **Total contigs:** 174
- **Total assembly length:** 2,108,981 bp (~46% of E. coli genome)
- **Largest contig:** 18,810 bp
- **N50:** 725 bp
- **Mean GC content:** ~55.9%

### Assembly Visualisations

![Contig lengths](results/contig_lengths.png)
![GC content](results/gc_content.png)
![Cumulative length](results/cumulative_length.png)

## Limitations & Learnings

Assembly coverage of ~4.5x was below the recommended 20-50x for 
complete genome reconstruction. This demonstrates a key principle 
of de novo assembly: sequencing depth directly determines assembly 
quality and completeness. Higher coverage would produce fewer, 
longer contigs and a more complete genome.

## How to Run

### 1. Install system dependencies
```bash
sudo apt install fastqc spades
pip install quast
```

### 2. Set up Python environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Download data
```bash
cd data
fastq-dump --split-files -X 203445 SRR1553607
cd ..
```

### 4. Run the pipeline
```bash
bash scripts/assembly_pipeline.sh
```

### 5. Analyse assembly
```bash
python scripts/assembly_stats.py
```

## Key Concepts Demonstrated

- De novo genome assembly (no reference genome required)
- Difference between reference-based and de novo approaches
- Impact of sequencing coverage on assembly quality
- Contig statistics interpretation (N50, L50, total length)
- Assembly quality assessment with QUAST
- Python-based genomic data analysis with Biopython

## Relationship to Project 1

This project complements the 
[NGS Variant Calling Pipeline](https://github.com/Ioannakiou/ngs-variant-calling-pipeline) 
by demonstrating the alternative reference-free approach:

| Approach | When used |
|---|---|
| Reference-based (Project 1) | Known organism with existing reference genome |
| De novo assembly (Project 2) | Novel organism or no reference available |
