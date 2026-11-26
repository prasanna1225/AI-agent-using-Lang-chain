from langchain.chat_models import init_chat_model

GOOGLE_API_KEY = "Keep_your_key_here"
model = init_chat_model(
    model = "gemini-3-flash-preview",
    model_provider="google-genai",
    api_key=GOOGLE_API_KEY)

response=model.invoke("HI, How are you doing?")  #we can send prompt by using this invoke() method.
print(response.content[0]['text']) #it is a dict so we are writing to get only response
