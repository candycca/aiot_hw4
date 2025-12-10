import streamlit as st
import torch
from diffusers import StableDiffusionPipeline, UniPCMultistepScheduler
import gc
from translate import Translator
import io
import random

# --- 1. Configuration & Style Presets ---

STYLE_PRESETS = {
    "Cinematic/Realistic": {
        "model_id": "digiplay/majicMIX_realistic_v6",
        "template": ", masterpiece, ultra high quality, intricate skin details, cinematic lighting, photorealistic, detailed texture",
        "negative_prompt": "bad anatomy, blurry, disfigured, poorly drawn hands, extra fingers, mutated hands, low quality, worst quality, cartoon, illustration, 3d render"
    },
   "Anime/2D": {
        "model_id": "stablediffusionapi/anything-v5",
        "template": ", anime style, 2D, official art, anime key visual, cel shading, clean lines, detailed eyes",
        "negative_prompt": "photorealistic, real life, realistic texture, 3d render, sketch, watercolor, oil painting, ugly, bad anatomy, blurry, low quality, extra limbs, missing fingers"
    },
    "Cyberpunk": {
        "model_id": "digiplay/majicMIX_realistic_v6",
        "template": ", cyberpunk, neon lights, futuristic, high tech, detailed city background, glowing, sci-fi, synthwave style",
        "negative_prompt": "natural, rustic, old, vintage, low quality, blurry, bad anatomy"
    },
    "Oil Painting": {
        "model_id": "dreamlike-art/dreamlike-diffusion-1.0",
        "template": ", oil painting, thick brushstrokes, textured, artistic, impressionist, canvas texture, detailed",
        "negative_prompt": "photorealistic, digital art, 3d render, smooth, cartoon, low quality"
    }
}

SAMPLE_PROMPTS = [
    "一個在森林裡的精靈",
    "A cute cat sitting on a windowsill, sunny day",
]

# --- 2. Model Loading Optimization ---

def get_device_config():
    if torch.cuda.is_available():
        return "cuda", torch.float16
    elif torch.backends.mps.is_available():
        return "mps", torch.float16
    else:
        return "cpu", torch.float32

@st.cache_resource
def load_pipeline(model_name="digiplay/majicMIX_realistic_v6"):
    device, dtype = get_device_config()
    pipe = StableDiffusionPipeline.from_pretrained(
        model_name,
        torch_dtype=dtype,
        use_safetensors=True
    )
    pipe.scheduler = UniPCMultistepScheduler.from_config(pipe.scheduler.config)
    pipe.to(device)
    return pipe

# --- 3. Smart Prompt Processing ---

def process_prompt(user_input, style_name):
    """
    Translates input if Chinese is detected, and appends style template.
    """
    translated_text = ""
    final_prompt = user_input
    
    # Simple check for Chinese characters
    if any(u'\u4e00' <= c <= u'\u9fff' for c in user_input):
        try:
            translator = Translator(to_lang="en", from_lang="zh")
            translated_text = translator.translate(user_input)
            final_prompt = translated_text
        except Exception as e:
            st.error(f"Translation failed: {e}")
            final_prompt = user_input # Fallback

    # Handle missing "None" key safely
    default_style = {"template": "", "negative_prompt": ""}
    style_config = STYLE_PRESETS.get(style_name, default_style)
    
    final_prompt += style_config["template"]
    
    return final_prompt, translated_text, style_config["negative_prompt"]

# --- 4. UI & Main Application ---

st.set_page_config(page_title="TextToImage Streamlit Generator", layout="wide")

st.title("🎨 TextToImage Streamlit Generator")

with st.expander("📖 網站功能與使用說明 (點擊展開)", expanded=True):
    st.markdown("""
    ### 🌟 功能特色
    - **多種風格模型**：支援寫實、動漫、油畫、Cyberpunk 多種風格，自動切換最適合的模型。
    - **智慧翻譯**：支援中文輸入，系統會自動翻譯成英文 Prompt。
    - **一鍵生成**：提供範例，激發你的靈感。

    ### 🛠️ 使用方法
    1. **選擇風格**：在左側側邊欄選擇喜歡的風格 (如 Anime, Oil Painting) 與圖片尺寸。
    2. **輸入描述**：在下方輸入框輸入想要生成的畫面描述，支援 **中文** 或 **英文**。
    3. **開始生成**：點擊 **🚀 Generate Images** 按鈕，稍等片刻即可獲得高品質圖片！
    """)

# Sidebar Configuration
with st.sidebar:
    st.header("Settings")
    
    selected_style = st.selectbox(
        "Choose Style",
        options=list(STYLE_PRESETS.keys()),
        index=0
    )
    
    col1, col2 = st.columns(2)
    with col1:
        height = st.selectbox("Height", [512, 768, 1024], index=0)
    with col2:
        width = st.selectbox("Width", [512, 768, 1024], index=0)
        
    steps = st.slider("Inference Steps", min_value=10, max_value=50, value=10, step=5)
    num_images = st.slider("Number of Images", min_value=1, max_value=4, value=1)
    
    use_custom_seed = st.checkbox("Use Custom Seed")
    custom_seed = st.number_input("Seed", value=42, disabled=not use_custom_seed)

# Main Interface
if "prompt" not in st.session_state:
    st.session_state.prompt = ""

def set_random_prompt():
    st.session_state.prompt = random.choice(SAMPLE_PROMPTS)

col_input, col_btn = st.columns([6, 1])
with col_input:
    user_input = st.text_area("Enter your prompt (Chinese or English):", height=100, placeholder="e.g., 一個漂亮的女孩在公園裡", key="prompt")
with col_btn:
    st.markdown("<br>", unsafe_allow_html=True) # Align button
    st.button("範例", on_click=set_random_prompt, help="一鍵生成提示詞")

if st.button("🚀 Generate Images", type="primary"):
    if not user_input:
        st.warning("Please enter a prompt first.")
    else:
        try:
            # Determine Model
            style_config = STYLE_PRESETS.get(selected_style, STYLE_PRESETS["Cinematic/Realistic"])
            model_id = style_config.get("model_id", "digiplay/majicMIX_realistic_v6")

            # Load Model
            with st.spinner(f"Loading Model ({model_id})..."):
                pipe = load_pipeline(model_id)
            
            # Process Prompt
            final_prompt, translated_text, negative_prompt = process_prompt(user_input, selected_style)
            
            # Prepare Seeds
            if use_custom_seed:
                base_seed = int(custom_seed)
            else:
                base_seed = torch.randint(0, 2**32 - 1, (1,)).item()
            
            seeds = [base_seed + i for i in range(num_images)]
            
            # Generate
            images = []
            device, _ = get_device_config()
            with st.spinner(f"Generating {num_images} image(s)..."):
                for seed in seeds:
                    generator = torch.Generator(device).manual_seed(seed)
                    image = pipe(
                        prompt=final_prompt,
                        negative_prompt=negative_prompt,
                        height=height,
                        width=width,
                        num_inference_steps=steps,
                        guidance_scale=7.5,
                        generator=generator
                    ).images[0]
                    images.append(image)
            
            # Memory Cleanup
            gc.collect()
            torch.cuda.empty_cache()
            
            # Display Results
            st.success("Generation Complete!")
            
            with st.expander("See Prompt Details"):
                st.markdown(f"**Original Input:** {user_input}")
                if translated_text:
                    st.markdown(f"**Translated:** {translated_text}")
                st.markdown(f"**Final Prompt:** {final_prompt}")
                st.markdown(f"**Negative Prompt:** {negative_prompt}")
            
            # Grid Display
            cols = st.columns(2 if num_images > 1 else 1)
            for idx, img in enumerate(images):
                with cols[idx % 2] if num_images > 1 else cols[0]:
                    st.image(img, caption=f"Seed: {seeds[idx]}", use_container_width=True)
                    
                    # Convert image to bytes for download
                    buf = io.BytesIO()
                    img.save(buf, format="PNG")
                    byte_im = buf.getvalue()
                    
                    st.download_button(
                        label=f"⬇️ Download Image {idx+1}",
                        data=byte_im,
                        file_name=f"generated_image_{seeds[idx]}.png",
                        mime="image/png",
                        key=f"download_{idx}"
                    )
                    
        except Exception as e:
            st.error(f"An error occurred: {e}")
