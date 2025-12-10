Act as a Senior Python Developer specializing in Generative AI web apps. 

Please refactor the provided Gradio script (`demo08g.py`) into a modern **Streamlit** application (`st`). 

### 🎯 Objective
Convert the existing Stable Diffusion workflow into a user-friendly Streamlit interface with advanced prompt engineering features.

### 🛠️ Technical Requirements
1.  **Framework Migration**: Replace all Gradio components with Streamlit widgets. Use `st.sidebar` for parameters (height, width, steps, seed) and the main area for prompt input and image display.
2.  **Performance Optimization**: 
    - Use `@st.cache_resource` to load the Stable Diffusion pipeline. This is critical to prevent reloading the model on every interaction.
    - Include memory management (`gc.collect()`, `torch.cuda.empty_cache()`) after generation.
3.  **Library**: Use `deep_translator` for the translation feature (it's free and reliable) instead of requiring an OpenAI API key for basic translation, but structure the code so an LLM API could be added later.

### ✨ Key Features to Implement
1.  **Style Preset System (The "LLM Optimization" Logic)**:
    - Create a dictionary/configuration called `STYLE_PRESETS`.
    - Keys: Style names (e.g., "Cinematic/Realistic", "Anime/2.5D", "Cyberpunk", "Oil Painting").
    - Values: Each style must contain:
        - `template`: A string of high-quality "magic words" to append to the prompt.
        - `negative_prompt`: A specific negative prompt optimized for that style.
2.  **Smart Prompt Processing**:
    - **Auto-Translation**: Detect if the user input contains Chinese characters. If yes, automatically translate it to English using `deep_translator`.
    - **Prompt Enhancement**: Combine the (translated) user input with the selected Style's `template`.
3.  **UI Layout**:
    - Display the "Translation result" and "Final Full Prompt" in an `st.expander` so the user can see how the AI modified their text.
    - Use `st.columns` to display generated images in a grid if `num_images > 1`.

### 📂 Input Code Reference
(Here, paste the content of demo08g.py)