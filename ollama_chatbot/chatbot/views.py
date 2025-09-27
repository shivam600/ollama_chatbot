

from django.shortcuts import render
from django.http import JsonResponse
from langchain_community.chat_models import ChatOllama
from langchain.schema import HumanMessage

def index(request):
    return render(request, "chatbot.html")

def chatbot_response(request):
    user_input = request.GET.get("q", "")
    if not user_input:
        return JsonResponse({"response": "Please type a message."})

    try:
        #chat = ChatOllama(model="llama2")
        chat = ChatOllama(model="llama2-mini")
        response = chat([HumanMessage(content=user_input)])
        return JsonResponse({"response": response.content})
    except Exception as e:
        return JsonResponse({"response": f"Error: {str(e)}"})
