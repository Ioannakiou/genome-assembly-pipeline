#!/bin/bash

# ================================================
# De Novo Genome Assembly Pipeline
# Sample: E. coli K-12 (SRR1553607)
# Tools: SPAdes, QUAST, FastQC
# ================================================

FASTQ1=data/SRR1553607_1.fastq
FASTQ2=data/SRR1553607_2.fastq
OUT=results

mkdir -p $OUT

echo "========================================="
echo "Step 1: Quality Control with FastQC"
echo "========================================="
fastqc $FASTQ1 $FASTQ2 -o $OUT

echo "========================================="
echo "Step 2: De Novo Assembly with SPAdes"
echo "========================================="
spades.py \
    -1 $FASTQ1 \
    -2 $FASTQ2 \
    --isolate \
    -o $OUT/spades_assembly \
    -t 2 \
    -m 2

echo "========================================="
echo "Step 3: Assembly Quality Assessment"
echo "========================================="
quast.py \
    $OUT/spades_assembly/contigs.fasta \
    -o $OUT/quast_report

echo "========================================="
echo "Pipeline finished!"
echo "Results are in the $OUT folder"
echo "========================================="
