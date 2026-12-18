# 🎨 ImageAgent: Autonomous Multi-Model Parallel Image & Vector Studio

An autonomous visual intelligence studio that synthesizes high-fidelity artwork, photorealistic scenes, and brand identities simultaneously across **Hugging Face ZeroGPU diffusion clusters** (FLUX.1, SD 3.5, Z-Image-Turbo), **Cloudflare Workers AI edge GPUs** (< 2.5s sub-second latency), and a **precision 4-layer Vector SVG Logo Engine**, guided by **Google Gemini 3.1 visual prompt engineering** and **Pillow vector wordmark typesetting**.

---

## 🏛️ System Architecture

![ImageAgent Minimalist Architecture Diagram](workflow_diagram.png)

---

## 🖥️ CLI Studio & Generated Output Screenshots

### Rich Terminal UI (`python cli.py`)
![ImageAgent Rich CLI UI](docs/cli_ui_screenshot.png)

### Sample Outputs: Edge Diffusion (`--cf --wordmark`) & Vector SVG (`--svg`)
| Cloudflare FLUX.1-schnell + Wordmark Pill | Gemini Vector SVG Logo (Rasterized) |
| :---: | :---: |
| <img src="docs/sample_cf_wordmark.png" width="380" alt="Cloudflare Edge Diffusion + Wordmark"/> | <img src="docs/sample_svg_logo.png" width="380" alt="Vector SVG Logo Rasterized"/> |

```mermaid
flowchart TD
    User["User Prompt / Logo Concept / Reference Image"] --> Classifier{"Intent Analyzer & Prompt Enhancer\n(Gemini 3.1 Flash Lite)"}
    
    Classifier -->|Diffusion Art / Photorealism| EnhancedPrompt["Enhanced Visual Prompt\n(Optics, Volumetrics, Materials)"]
    Classifier -->|Logo / Icon / Vector Request| SVGEngine["Vector SVG Logo Engine\n(Saltice Architectural Blueprint)"]
    Classifier -->|Edge GPU Acceleration| CFEngine["Cloudflare Workers AI\n(@cf/flux-1-schnell & SDXL-Lightning)"]
    
    subgraph SVG_Architecture["Vector Logo & Geometry Subsystem"]
        SVGEngine --> L1["Layer 1: Gemini 3.1 Semantic SVG Synthesis\n(Pure XML, Gradients, Filters, Paths)"]
        SVGEngine --> L2["Layer 2: Iconify Open-Source Registry\n(Lucide, Tabler, MDI - 200,000+ Free Vectors)"]
        SVGEngine --> L3["Layer 3: Curated Offline Presets & Blueprints\n(Falcon, Rocket, Shield, Drone, Neural Brain)"]
        SVGEngine --> L4["Layer 4: SVG-to-PNG Vector Rasterizer\n(svglib + reportlab)"]
    end
    
    L4 -.->|Structural Geometry Reference| Dispatcher
    EnhancedPrompt --> Dispatcher["Parallel Multi-Model Dispatcher\n(ThreadPoolExecutor)"]
    
    subgraph ZeroGPU_Cluster["Hugging Face ZeroGPU Spaces"]
        Dispatcher --> M1["FLUX.1-schnell (12B)"]
        Dispatcher --> M2["FLUX.1-dev (12B)"]
        Dispatcher --> M3["Stable Diffusion 3.5 Large (8B)"]
        Dispatcher --> M4["Z-Image-Turbo (6B)"]
    end
    
    subgraph Failover["Resilient Multi-Provider Failover Layer"]
        M1 -.->|Quota Exceeded| CFEngine
        M2 -.->|Quota Exceeded| CFEngine
        M3 -.->|Quota Exceeded| FB1["Pollinations FLUX Engine"]
        M4 -.->|Quota Exceeded| FB2["Pollinations Sana Engine"]
    end
    
    subgraph PostProcessor["Quality Sentinel & Typography Layer"]
        Q1["Integrity Sentinel\n(std-dev > 8.0 blank screen check)"]
        Q2["Pillow Wordmark Typesetting\n(Anti-aliased vector font on frosted glass pill)"]
        Q3["Brand Palette Extractor\n(Dominant 5-color hex extraction)"]
    end
    
    M1 --> PostProcessor
    M2 --> PostProcessor
    CFEngine --> PostProcessor
    L1 --> Collector["Results Collector & Manifest Logger"]
    L3 --> Collector
    PostProcessor --> Collector

    Collector --> Output["Generated Images & Vector Assets\n(generated_images/*.png & *.svg)"]
```

---

## ✨ Key Features

1. **Precision Vector SVG Logo Engine (Saltice Blueprint)**:
   - **Solves Diffusion Pitfalls**: Diffusion models struggle with crisp geometric lines, sharp typography, and mathematical vector scaling. ImageAgent includes a native Vector SVG engine for logos, app icons, geometric emblems, and brand marks.
   - **4-Layer Resilient Synthesis**:
     - *Layer 1 (Gemini Vector Synthesis)*: Dynamically generates complete, valid, styled SVG XML with `<defs>`, linear/radial gradients, drop-shadow glow filters (`<filter id="glow">`), and balanced composition.
     - *Layer 2 (Iconify Vector Registry)*: Direct zero-credential queries to 200,000+ open-source vector silhouettes (Lucide, Tabler, MDI, SimpleIcons).
     - *Layer 3 (Curated Offline Presets)*: Built-in vector presets for high-demand symbols (Cyber Falcon, Aerospace Rocket, Cyber Shield, Neural Brain, Quadcopter Drone).
     - *Layer 4 (SVG-to-PNG Rasterization)*: Rasterizes SVGs on-the-fly via `svglib` + `reportlab` to serve as reference images for diffusion.
   - **Diffusion Reference Mode (`--svg-reference`)**: Feeds the vector logo geometry into image-to-image diffusion models (`FLUX.1-Kontext-dev`, `Qwen-Image-Edit`) to render photorealistic 3D embossing, chrome textures, or cinematic lighting over mathematically exact logo outlines!
   - **Zero-Failure Fallback**: If upstream ZeroGPU queues are congested or rate-limited, the vector logo engine generates in `< 1 second` with 100% reliability.

2. **Intelligent Prompt Engineering (Google Gemini 3.1 Flash Lite)**:
   - Transforms concise user prompts into rich, photographic/artistic briefs with camera optics (e.g., 35mm f/1.4, anamorphic widescreen), volumetric atmosphere, three-point lighting, and fine detail.
   - Includes heuristic local fallback if API credentials are unavailable.

3. **Parallel Multi-Model Execution**:
   - Queries 3–4 cutting-edge models simultaneously via asynchronous thread pools:
     - **`black-forest-labs/FLUX.1-schnell`**: 12B transformer, 4-step ultra-fast synthesis.
     - **`black-forest-labs/FLUX.1-dev`**: 12B transformer with guidance distillation.
     - **`stabilityai/stable-diffusion-3.5-large`**: 8B MMDiT model with complex typography and spatial coherence.
     - **`Tongyi-MAI/Z-Image-Turbo`**: 6B high-speed multi-aspect generative model.

4. **Cloudflare Workers AI Edge Acceleration (< 2.5s Latency)**:
   - Built-in integration with Cloudflare's serverless edge network using `@cf/black-forest-labs/flux-1-schnell` and `@cf/bytedance/stable-diffusion-xl-lightning`.
   - Generates production-grade diffusion imagery with sub-second network dispatch and acts as an immediate automatic failover if Hugging Face ZeroGPU queues face congestion.

5. **Pillow Wordmark Typesetting & Quality Sentinel Engine**:
   - **Vector Typography Overlay (`--wordmark`)**: Eliminates garbled AI text by stamping crisp, anti-aliased typographic wordmarks on frosted glass pills.
   - **Integrity Sentinel**: Automatically verifies image file size and standard deviation variance (`std_dev > 8.0`) to catch blank/flat black screens or truncated byte streams before outputting.
   - **Brand Palette Extractor**: Extracts 5 dominant brand colors in Hex and RGB formats with luminance calculation.
   - **LLM-as-a-Judge**: Evaluates visual compositions against C.R.A.P. principles (Contrast, Repetition, Alignment, Proximity) using Gemini.

6. **Image-to-Image & Style Transfer Support**:
   - Accepts a local reference image (`--reference <path>`) for iterative concept editing and style adaptation using:
     - `black-forest-labs/FLUX.1-Kontext-dev`
     - `Qwen/Qwen-Image-Edit`
     - `black-forest-labs/FLUX.2-dev`

7. **Fault-Tolerant Failover Engine**:
   - Detects ZeroGPU quota limits and dynamically routes requests to Cloudflare Workers AI edge GPUs and backup engines, guaranteeing 100% synthesis uptime.

8. **Session Manifest Logging**:
   - Every generation run records the original prompt, Gemini enhanced prompt, model durations, timestamps, and target image/vector paths into structured JSON session logs.

---

## 🚀 Quickstart & Usage

### 1. Interactive Studio Mode
Launch the rich interactive CLI with real-time spinners, status badges, and side-by-side comparison tables:
```powershell
python cli.py --interactive
# or via shortcut:
.\image_agent.cmd
```

### 2. Standalone Vector SVG Logo Generation
Generate crisp, scalable vector SVG files directly into `generated_images/`:
```powershell
python cli.py "Cybernetic Falcon tech company logo" --svg
```

### 3. Ultra-Fast Cloudflare Edge Generation (`--cf`)
Synthesize images via Cloudflare Workers AI edge GPUs in < 2.5 seconds:
```powershell
python cli.py "A minimalist geometric cyber-falcon on dark background" --cf
```

### 4. Vector Wordmark Typesetting (`--wordmark`)
Overlay a clean typographic brand pill to avoid diffusion text artifacts:
```powershell
python cli.py "A luxury coffee brand packaging" --wordmark "SALTICE ROASTERY"
```

### 5. Hybrid Vector-to-Diffusion (3D Styled Logo)
Generate a mathematically precise SVG vector logo and use it as a reference for diffusion models to render 3D textures, metallic chrome, and cinematic lighting:
```powershell
python cli.py "Futuristic Aerospace Rocket logo in embossed metallic chrome" --svg-reference
```

### 6. Single-Shot Text-to-Image Generation
```powershell
python cli.py "A cyberpunk samurai standing in a neon Tokyo alley in the rain"
```

### 7. Image-to-Image with Reference Image
```powershell
python cli.py "Transform this character into an anime watercolor painting" --reference "portrait.png"
```

### 8. Custom Model Selection
```powershell
python cli.py "A futuristic orbital space station" --models black-forest-labs/FLUX.1-schnell Tongyi-MAI/Z-Image-Turbo
```

---

## 📁 Directory Structure & Organization

```text
ImageAgent/
├── .env.example                            # Template environment configuration (copy to .env)
├── .gitignore                              # Protects secrets, caches, and runtime artifacts
├── requirements.txt                        # Python runtime dependencies (svglib, reportlab, Pillow, rich)
├── agent.py                                # High-level orchestrator (diffusion, Cloudflare, SVG, wordmarks)
├── cli.py                                  # Interactive Rich CLI studio (--cf, --svg, --wordmark, --svg-reference)
├── image_engines.py                        # Cloudflare Workers AI (<2.5s), HF ZeroGPU Spaces & Parallel Generator
├── image_intelligence.py                   # Gemini prompt engineer, Pillow wordmarks, integrity & C.R.A.P. audit
├── svg_generator.py                        # 4-layer Vector SVG Logo Engine (Gemini XML, Iconify, Presets, svglib)
├── image_agent.cmd                         # Windows Command Prompt launcher
├── image_agent.ps1                         # PowerShell launcher script
├── workflow_diagram.png                    # Architecture flowchart (PNG)
├── workflow_diagram.svg                    # Architecture flowchart (SVG)
├── docs/                                   # Verified CLI UI & output showcase screenshots
│   ├── cli_ui_screenshot.png
│   ├── sample_cf_wordmark.png
│   ├── sample_svg_logo.png
│   └── sample_logo.svg
├── tests/
│   └── test_image_agent.py                 # Automated test suite (ZeroGPU, Cloudflare, SVG, Wordmark, Integrity)
└── generated_images/                       # Local runtime output folder (git-ignored)
```

---

## 📊 Sample Generation Showcase

| Sample # | Input Idea / Prompt | Engine / Model Backend | Output File | Status |
| :---: | :--- | :--- | :--- | :---: |
| **01** | *"Minimalist geometric cyber-falcon"* | `Cloudflare Edge (FLUX.1-schnell)` | `20261024_005550_CF_flux_1_schnell.png` | **✓ SUCCESS (2.36s)** |
| **02** | *"Cybernetic Falcon tech company logo"* | `Vector-SVG (Gemini Synthesis)` | `20261024_001733_cybernetic_falcon...logo.svg` | **✓ SUCCESS (3.0s)** |
| **03** | *"Cybernetic Falcon tech logo"* (Curated Preset) | `Vector-SVG (Offline Blueprint)` | `20261024_001423_cybernetic_falcon...logo.svg` | **✓ SUCCESS (0.4s)** |
| **04** | *"A sleek obsidian sports car driving on a futuristic highway, cinematic lighting, 8k"* | `black-forest-labs/FLUX.1-schnell` | `unit_test_schnell.png` | **✓ SUCCESS** |
| **05** | *"A cute astronaut cat on Mars looking at Earth"* (Gemini enhanced) | `black-forest-labs/FLUX.1-schnell` | `20261023_131551_FLUX_1-schnell.png` | **✓ SUCCESS** |
| **06** | *"A glowing magical tree with luminescent leaves, digital art, highly detailed"* | `FLUX.1-schnell` & `Z-Image-Turbo` (Parallel) | Multiple parallel variations | **✓ SUCCESS** |
