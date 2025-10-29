from transformers import AutoModelForCausalLM, AutoTokenizer
from src.prompt.config_state import get_current_system_prompt
from llama_cpp import Llama
import torch

class LLMCaller:
    def __init__(self, model_name: str, device: str = None):
        self.model_name = model_name
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name, 
                                                          torch_dtype="auto", 
                                                          device_map="auto")
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
        self.device = device
        self.model.to(self.device)

    def generate(self, chat_input: str, 
                 temperature: float = 1.0,
                 max_new_tokens: int = 128,
                 **generate_kwargs):
        
        full_prompt  = get_current_system_prompt()
        messages = [
            {"role": "system", "content": full_prompt},
            {"role": "user", "content": chat_input}
        ]
        
        print(f"messages: {messages}")
        
        text = self.tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True
        )
        
        model_inputs = self.tokenizer([text], return_tensors="pt").to(self.device)
        
        output_ids = self.model.generate(
            **model_inputs,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            pad_token_id=self.tokenizer.eos_token_id,
            **generate_kwargs
        )

        input_len = model_inputs['input_ids'].shape[1]
        output_text = self.tokenizer.decode(output_ids[0, input_len:], skip_special_tokens=True)
        return output_text

class GGUFCaller:
    def __init__(self, model_path: str, context_size: int = 512):
        self.model = Llama(model_path=model_path, n_ctx=context_size, verbose=False)

    def generate(self, prompt: str, max_tokens: int = 128, **generate_kwargs):
        output = self.model(
            prompt,
            max_tokens=max_tokens,
            **generate_kwargs
        )
        return output['choices'][0]['text'].strip()