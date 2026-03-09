import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from Bio import SeqIO
import os

# ── Load assembly ─────────────────────────────────────────
assembly_file = "results/spades_assembly/contigs.fasta"

contigs = []

for record in SeqIO.parse(assembly_file, "fasta"):
    contigs.append({
        "id":     record.id,
        "length": len(record.seq),
        "gc":     round((record.seq.count("G") + record.seq.count("C")) / len(record.seq) * 100, 2)
    })

df = pd.DataFrame(contigs)
df = df.sort_values("length", ascending=False).reset_index(drop=True)

# ── Summary ───────────────────────────────────────────────
total_length = df["length"].sum()
n50_threshold = total_length / 2
cumulative = 0
n50 = 0
for length in df["length"]:
    cumulative += length
    if cumulative >= n50_threshold:
        n50 = length
        break

print("=================================")
print("      ASSEMBLY SUMMARY")
print("=================================")
print(f"Total contigs:       {len(df)}")
print(f"Total length:        {total_length:,} bp")
print(f"Largest contig:      {df['length'].max():,} bp")
print(f"Smallest contig:     {df['length'].min():,} bp")
print(f"Mean contig length:  {int(df['length'].mean()):,} bp")
print(f"N50:                 {n50:,} bp")
print(f"Mean GC content:     {df['gc'].mean():.2f}%")
print("=================================")

# ── Save CSV ──────────────────────────────────────────────
os.makedirs("results", exist_ok=True)
df.to_csv("results/assembly_summary.csv", index=False)
print("CSV saved to results/assembly_summary.csv")

# ── Plot 1: Contig length distribution ────────────────────
plt.figure(figsize=(10, 4))
plt.hist(df["length"], bins=50, color="steelblue", edgecolor="navy", alpha=0.7)
plt.xlabel("Contig Length (bp)")
plt.ylabel("Count")
plt.title("Contig Length Distribution — E. coli K-12 Assembly")
plt.axvline(n50, color="red", linestyle="--", label=f"N50 = {n50:,} bp")
plt.legend()
plt.tight_layout()
plt.savefig("results/contig_lengths.png", dpi=150)
plt.close()
print("Plot saved to results/contig_lengths.png")

# ── Plot 2: GC content distribution ──────────────────────
plt.figure(figsize=(10, 4))
plt.hist(df["gc"], bins=30, color="steelblue", edgecolor="navy", alpha=0.7)
plt.xlabel("GC Content (%)")
plt.ylabel("Count")
plt.title("GC Content Distribution — E. coli K-12 Assembly")
plt.axvline(df["gc"].mean(), color="red", linestyle="--",
            label=f"Mean GC = {df['gc'].mean():.2f}%")
plt.legend()
plt.tight_layout()
plt.savefig("results/gc_content.png", dpi=150)
plt.close()
print("Plot saved to results/gc_content.png")

# ── Plot 3: Cumulative assembly length ────────────────────
plt.figure(figsize=(10, 4))
cumulative_lengths = df["length"].cumsum()
plt.plot(range(1, len(df)+1), cumulative_lengths,
         color="steelblue", linewidth=2)
plt.axhline(total_length/2, color="red", linestyle="--",
            label=f"50% of assembly = N50 threshold")
plt.xlabel("Number of Contigs (sorted by length)")
plt.ylabel("Cumulative Length (bp)")
plt.title("Cumulative Assembly Length — E. coli K-12")
plt.legend()
plt.tight_layout()
plt.savefig("results/cumulative_length.png", dpi=150)
plt.close()
print("Plot saved to results/cumulative_length.png")

print("\nAll done! ✅")