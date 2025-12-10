# Implementation Steps: Streamlit Stable Diffusion App

This document outlines the steps to refactor `demo08g.py` into a modern Streamlit application based on the requirements in `ref/idea.md`.

## Phase 1: Setup & Core Logic

### 1.1 Environment Preparation
- [ ] Create a `requirements.txt` file (or install directly) with:
    - `streamlit`
    - `diffusers`
    - `torch`
    - `transformers`
    - `accelerate`
    - `deep_translator`
    - `safetensors` (implied by `use_safetensors=True`)

### 1.2 Model Loading Optimization
- [ ] Create `app.py`.
- [ ] Import necessary libraries (`streamlit`, `torch`, `diffusers`, `gc`).
- [ ] Implement a function `load_pipeline()` decorated with `@st.cache_resource`.
    - Load `digiplay/majicMIX_realistic_v6`.
    - Use `torch_dtype=torch.float16`.
    - Move to CUDA.
    - Configure `UniPCMultistepScheduler`.

### 1.3 Style Preset System
- [ ] Define a dictionary `STYLE_PRESETS` in `app.py`.
- [ ] Add at least 4 styles:
    - **Cinematic/Realistic**: High detail, lighting focus.
    - **Anime/2.5D**: Anime style keywords.
    - **Cyberpunk**: Neon, futuristic.
    - **Oil Painting**: Artistic, textured.
- [ ] Each style should have `template` (suffix prompts) and `negative_prompt`.

### 1.4 Smart Prompt Processing
- [ ] Import `GoogleTranslator` from `deep_translator`.
- [ ] Create a helper function `process_prompt(user_input, style_name)`:
    - Check if `user_input` contains Chinese characters.
    - If yes, translate to English.
    - Append the selected style's `template`.
    - Return the `final_prompt`, `translated_text` (if any), and `style_negative_prompt`.

## Phase 2: UI & Integration

### 2.1 Sidebar Configuration
- [ ] Use `st.sidebar` for generation parameters:
    - **Style Selection**: `st.selectbox` using keys from `STYLE_PRESETS`.
    - **Dimensions**: `st.selectbox` for Height/Width (512, 768, 1024).
    - **Steps**: `st.slider` (10-50).
    - **Number of Images**: `st.slider` (1-4).
    - **Seed**: `st.number_input` (optional/random).

### 2.2 Main Interface
- [ ] Add Title and Description.
- [ ] Add `st.text_area` for User Prompt input.
- [ ] Add a "Generate" button (`st.button`).

### 2.3 Generation Workflow
- [ ] On button click:
    - Call `process_prompt`.
    - Display "Processing..." spinner.
    - Run the generation loop (handling seeds manually like in `demo08g.py`).
    - Perform memory cleanup (`gc.collect()`, `torch.cuda.empty_cache()`).

### 2.4 Result Display
- [ ] Use `st.expander` to show:
    - Original Input.
    - Translated Text (if applicable).
    - Final Augmented Prompt.
    - Negative Prompt used.
- [ ] Display images:
    - Use `st.columns` to create a grid layout if multiple images are generated.
    - Show Seed information for each image.

## Phase 3: Testing & Refinement
- [ ] Verify translation works for Chinese input.
- [ ] Verify style presets are applied correctly.
- [ ] Check memory usage (ensure model isn't reloading).
