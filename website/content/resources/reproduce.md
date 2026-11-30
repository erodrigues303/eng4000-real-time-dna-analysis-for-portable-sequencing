# Run the basecallers

How to get the test data, run each basecaller we have benchmarked, score the output against a reference, and record power. Each section says which experiments used it. Commands marked *from upstream documentation* follow the tool's own instructions and have not been rerun by the team in exactly that form.

## Get the data

**D5, *Acinetobacter pittii* (R9.4, 4 kHz, FAST5, with reference).** Used for every accuracy result and the SoCall TX2 D5 runs. Use the figshare links; the Monash pages block command-line downloads.

```sh
mkdir -p data/D5 && cd data/D5
curl -L -o reads.tar.gz https://ndownloader.figshare.com/files/14260511     # 1.6 GB
curl -L -o reference.fasta.gz https://ndownloader.figshare.com/files/14260217
sha256sum reads.tar.gz          # 76eb8649431d7f075f4b8a1f8a1d7d01acf0a5b4a0eed6633ac3a4b7bd1931c1
tar -xzf reads.tar.gz && gunzip reference.fasta.gz
```

**D1, DeepMod2 sample (R10.4.1, 5 kHz, 59 reads, POD5).** Used for Dorado and the SoCall TX2 throughput runs. It ships with the [DeepMod2 v0.3.0 release](https://github.com/WGLab/DeepMod2/releases/tag/v0.3.0). It has no reference, so use it for speed only.

Other datasets, with checksums and licences, are in the [dataset catalogue](../datasets/index.md).

## Dorado

Used in DORADO-001 to 006 (Windows CUDA and CPU, macOS Metal). Download the release archive for your platform from the [Dorado repository](https://github.com/nanoporetech/dorado) and unpack it; the `bin/` folder contains the executable. We recorded Dorado 2.1.2 with model `dna_r10.4.1_e8.2_400bps_hac@v6.0.0`.

```sh
# NVIDIA GPU (DORADO-003)
dorado basecaller "hac@v6.0.0" data/D1/sample.pod5 --device cuda:0 --output-dir out_gpu -v
# CPU only (DORADO-002)
dorado basecaller hac data/D1/sample.pod5 --device cpu --output-dir out_cpu
# With 5mC/5hmC detection (DORADO-004)
dorado basecaller "hac@v6.0.0" data/D1/sample.pod5 --device cuda:0 --modified-bases 5mCG_5hmCG --output-dir out_mod -v
# Apple Silicon, timed with peak memory (DORADO-005)
/usr/bin/time -l dorado basecaller hac --models-directory models data/D1/ > hac.bam
```

Throughput is signal samples ÷ basecalling time. Use `-v` to print the basecalling interval, and record the full command time separately. On Windows use `.\bin\dorado.exe`. Current Dorado does not support the Jetson TX2 software stack (JetPack 4.6 / CUDA 10.2).

## DeepNano-Blitz

Used in BLITZ-003 to 010 (Ubuntu or WSL2 on x86, and an ARM64 port on the TX2 CPU). Build from [fmfi-compbio/deepnano-blitz](https://github.com/fmfi-compbio/deepnano-blitz) following its README. The team's working build used commit `15bd04b`, Python 3.9, Rust `nightly-2021-01-03` and the Intel MKL libraries from conda-forge. The build's original MKL download link now returns HTTP 403.

```sh
git clone https://github.com/fmfi-compbio/deepnano-blitz && cd deepnano-blitz
git checkout 15bd04b94c291debac75823811a2c86820dda589
conda create -n blitz -c conda-forge python=3.9 mkl-static mkl-include h5py && conda activate blitz
rustup toolchain install nightly-2021-01-03 && rustup override set nightly-2021-01-03
python setup.py install         # from upstream documentation
```

Run with the 64-wide network and beam 5, as in every recorded Blitz test (BLITZ-003 command):

```sh
time env OMP_NUM_THREADS=1 deepnano2_caller.py --output calls.fastq \
  --reads data/D5/*.fast5 --network-type 64 --beam-size 5 --threads 8 --output-format fastq
```

Vary `--threads` for scaling tests. Keep `OMP_NUM_THREADS=1` so threads come only from the caller. The TX2 ARM64 port replaced MKL with an ARM64 BLAS library; its patch has not been published.

## SoCall on the Jetson TX2

Used in SOCALL-003 to 021. The SoCall model, weights and the team's wrapper scripts are private to the lab and are not in this repository. Lab members can request them. The steps below are the recorded workflow.

**1. Prepare the board** (once, see the [Jetson TX2 platform notes](../docs/platforms/jetson-tx2.md)): flash JetPack 4.6.6 (CUDA 10.2, cuDNN 8.2.1, TensorRT 8.2.1, Python 3.6), install NVIDIA's PyTorch 1.10.0 wheel for JetPack 4.6, then set maximum performance before every session:

```sh
sudo nvpmodel -m 0 && sudo jetson_clocks
```

**2. PyTorch baseline** (FP32, GPU greedy decoding; SOCALL-011):

```sh
python3 run_socall_v2.py --weights weights_30.pt --device cuda --chunk 4800 --overlap 0 --batch 64 \
  --decoder greedy --decode-mode gpu --fast5 data/D5 --warmup 1 --warmup-reads 50 --min-seconds 0 \
  --out d5.fastq --stats-json run-stats.json --runs-csv runs.csv --timing timing.csv
```

**3. TensorRT engine** (SOCALL-018 to 021): fold BatchNorm into the convolutions, export the folded model to ONNX (opset 13), then build an engine on the TX2 itself. The recorded build settings were a batch profile of 1–64 (optimized for 64), 4,800-sample inputs and a 1 GiB workspace. With `trtexec` that is:

```sh
/usr/src/tensorrt/bin/trtexec --onnx=socall-bnfold.onnx --fp16 --workspace=1024 \
  --minShapes=<input>:1x1x4800 --optShapes=<input>:64x1x4800 --maxShapes=<input>:64x1x4800 \
  --saveEngine=socall-v1-bnfold-fp16.plan
python3 trt_socall.py --engine socall-v1-bnfold-fp16.plan --engine-precision fp16 --weights weights_30.pt \
  --device cuda --chunk 4800 --overlap 0 --batch 64 --decoder greedy --decode-mode gpu --fast5 data/D5 \
  --warmup 1 --warmup-reads 50 --min-seconds 0 --out d5.fastq --stats-json run-stats.json --runs-csv runs.csv --timing timing.csv
```

`<input>` is the input tensor name in your ONNX export. Drop `--fp16` for the FP32 engine. The wrapper checks the engine against the folded FP32 PyTorch model each time it loads.

The wrappers write per-stage timings (read, normalize, inference, decode, stitch) and per-pass throughput to `run-stats.json`. The real-time reference is 2,048,000 samples/s at 4 kHz and 2,560,000 at 5 kHz (512 channels).

## Score accuracy against a reference

Used for BLITZ-010 and every SoCall D5 accuracy result. Works on FASTQ from any basecaller. It aligns each read to the reference with minimap2 (`map-ont`, primary alignments only) and keeps unmapped reads in the denominator.

```sh
python -m pip install -r requirements-analysis.txt
python harness/analysis/reference_accuracy.py calls.fastq data/D5/reference.fasta --out-dir scored/
```

It writes `accuracy.json` (mapped fraction, median/mean/pooled identity, substitution, insertion and deletion rates) and `alignments.csv` (one row per read). Identity is M / (M + S + I + D). [Methodology](../docs/methodology.md#correctness-and-reference-accuracy)

## Record power

**Jetson TX2** (SOCALL experiments, BLITZ-009): `tegrastats` reads the board's INA3221 sensor. `VDD_IN` is module input power, not wall power.

```sh
sudo tegrastats --interval 1000 --logfile "$PWD/tegrastats.log" --start
# ... run the basecaller ...
sudo tegrastats --stop
```

Record an idle reading on the same board (3.29 W for our TX2) so power above idle can be reported.

**NVIDIA desktop GPUs** (from upstream documentation): `nvidia-smi --query-gpu=timestamp,power.draw --format=csv -lms 500 > gpu-power.csv` while the run is active. This measures GPU board power only.

## Convert POD5 to BLOW5

Used for the POD5 vs BLOW5 comparison (D6/D7). From upstream documentation, using [blue-crab](https://github.com/Psy-Fer/blue-crab):

```sh
pip install blue-crab
blue-crab p2s data/D6/ -o data/D7/reads.blow5
```

The team's original conversion command was not recorded.

## Check the records

Before committing a new run, validate the metadata and rebuild the catalogue pages:

```sh
python -m pip install -r requirements-dev.txt
python harness/analysis/validate_metadata.py
python harness/analysis/render_summaries.py --check
```

Add the experiment's configuration under `configs/experiments/` and its raw outputs under `results/raw/<system>/<tool>/<scenario>/<ID>/`, following the existing SOCALL records.
