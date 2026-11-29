# LGN-Eye Benchmarks

## How to Run

```bash
python demos/benchmark.py
```

## Expected Results (CPU, reference)

The following numbers are retained estimates from the original experiment.
They are not measured acceptance receipts for the integrated repository.

| Resolution | Stage         | Median (ms) | FPS   |
|------------|---------------|-------------|-------|
| 320x240    | temporal      | ~14         | ~71   |
| 320x240    | roi           | ~1.4        | ~735  |
| 320x240    | flow          | ~1.2        | ~816  |
| 320x240    | full_pipeline | ~27         | ~37   |
| 640x480    | temporal      | ~28         | ~36   |
| 640x480    | roi           | ~3.5        | ~288  |
| 640x480    | flow          | ~5.8        | ~171  |
| 640x480    | full_pipeline | ~44         | ~23   |

## Expected Results (GPU, target: RTX 4070/4080)

GPU acceleration primarily benefits the temporal attention stage (Kornia gaussian
blur operations). Expected 5-10x speedup on temporal stage, achieving 30+ fps
at 640x480 for full pipeline.

## Speedup Ratio

The current `speedup_ratio` field divides frame pixels by processed ROI pixels.
It measures pixel work reduction; it does not time either implementation:

- 20% frame activity: 5x fewer processed pixels
- 10% frame activity: 10x fewer processed pixels
- 50% frame activity: 2x fewer processed pixels
