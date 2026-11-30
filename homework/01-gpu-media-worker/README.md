# Homework 1: GPU Media Worker

My solution for [Homework 1](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/blob/main/cohorts/2026/homework/01-consistent-media-generation-on-serverless-gpus/homework.md) of the course *Production AI Agents for Generative Media* (DataTalks.Club × Nebius, 2026 cohort).

**The idea:** a prehistoric family in their everyday life, as a cartoon adventure story for children. Ten prompts, Sana 1600M on a Nebius Serverless AI Endpoint (H100, preemptible).

## Samples

Prompt 10, 100 inference steps, 4 images from one request ([all prompts](prompts.txt)):

<p>
  <img src="samples/asset-009-0.png" width="200" alt="Prompt 10, image 1">
  <img src="samples/asset-009-1.png" width="200" alt="Prompt 10, image 2">
  <img src="samples/asset-009-2.png" width="200" alt="Prompt 10, image 3">
  <img src="samples/asset-009-3.png" width="200" alt="Prompt 10, image 4">
</p>

Time for one image against the number of inference steps:

![Time for one image vs inference steps](samples/summary.png)

## How to run

The notebook [`gpu-worker.ipynb`](gpu-worker.ipynb) is a copy of the lesson 02 laptop notebook. It uses the helpers from the course repository.

1. Clone the course repository into `upstream/` in the root of this repository:
   `git clone https://github.com/DataTalksClub/production-ai-agents-for-media-generation upstream`
2. Create a Sana Endpoint in the Nebius console (Serverless AI Cookbook template).
3. Start Jupyter from the root of this repository:
   `uv run --frozen --project upstream --extra notebooks jupyter lab`
4. Run the notebook. Step 1 asks for the Endpoint URL and token and keeps them in `upstream/.../code/.env`, which Git ignores.
5. Stop the Endpoint when the run is complete.

## The run

- 10 requests, 4 images in each request: 40 images. Run metrics: [`samples/metrics.json`](samples/metrics.json).
- Settings: Sana 1600M, 576x1024 (9:16), seed 7, guidance 4.5, inference steps increase from 20 (prompt 1) to 100 (prompt 10). Prompts: [`prompts.txt`](prompts.txt).
- Endpoint: H100, preemptible, eu-north1, 2026-11-30. The startup and the load come from the Endpoint logs of the first start (log times are UTC+1). The images come from later requests to the same running Endpoint.

### Measurements

| Item | Value | Source |
|---|---|---|
| Startup | 162.4 s | Endpoint logs: `Provisioning resources for the workload` (18:50:44.628) to `loading Efficient-Large-Model/...` (18:53:27.072) |
| Model load | 48.4 s | Endpoint log: `ready in 48.4s` (18:54:15.441) |
| Median time for one image | 2.688 s | [`metrics.json`](samples/metrics.json): median of `latency_s / 4`. Includes the network and the download of 4 PNG files |
| Price | $0.81 per hour | Cost estimate in the Endpoint create form, eu-north1, 2026-11-30 (compute and storage). The form also shows $0.03 per minute, but that value is rounded up. Check against Billing → Usage |

### Cost (lesson 05)

| Item | Calculation | Value |
|---|---|---|
| Price per second | $0.81 / 3600 | $0.000225 |
| Fixed cost per run `F` | (162.4 s + 48.4 s) × $0.000225 | $0.04743 |
| Cost per asset `c` | 2.688 s × $0.000225 | $0.0006048 |
| Projected cost per asset at N = 1000 | `F / 1000 + c` = $0.00004743 + $0.0006048 | $0.00065223 |

At N = 1000, `F / N` is approximately 7% of the cost per asset. Thus, faster generation decreases the cost more than a faster startup.

Limits of these numbers:

- The median mixes 20 to 100 inference steps. At 20 steps, one image took 1.36 s in the same run.
- The request time has much noise from the network: for example, 4.99 s for one image at 64 steps, but 2.01 s at 56 steps.
- The price is the estimate from the create form. The real price can be different: Billing → Usage shows it.

## Answers

### Question 1: the creative idea

The idea is to show our prehistoric ancestors in their everyday life, as a great adventure story for children. The pictures tell the story in a cartoon style. I chose this topic because it can become a good bedtime story for kids.

### Question 2: the model

Sana (`Efficient-Large-Model/Sana_1600M_1024px_diffusers`).

### Question 3: the modality

Image.

### Question 4: how did you run it?

Endpoint.

### Question 5: the GPU

H100.

### Question 6: median generation time per media asset, in seconds

2.688 s (see "Limits of these numbers").

### Question 7: projected cost per asset at N = 1000, in USD

$0.00065223.
