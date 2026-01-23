from transformers import GPT2LMHeadModel, GPT2Tokenizer

# Load pre-trained GPT-2 model and tokenizer
model_name = "gpt2"
tokenizer = GPT2Tokenizer.from_pretrained(model_name)
model = GPT2LMHeadModel.from_pretrained(model_name)


# Function to generate response
def generate_response(user_input, max_length=50):
    # Encode user input
    input_ids = tokenizer.encode(user_input, return_tensors="pt")

    # Generate output
    output_ids = model.generate(
        input_ids,
        max_length=max_length,
        num_return_sequences=1,
        no_repeat_ngram_size=2,
        pad_token_id=tokenizer.eos_token_id
    )

    # Decode output
    response = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return response


# Example usage
user_query = input("You: ")
bot_reply = generate_response(user_query)
print("Bot:", bot_reply)
