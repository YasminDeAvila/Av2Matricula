from django.shortcuts import render

# GET, POST, PUT, DELETE
# REQUEST <-> RESPONSE
# RENDER -> RENDERIZAR

# CRIANDO UMA VIEW PARA APRESENTAR A PÁGINA INDEX - USE FUNÇÃO
def index(request):  # É a request feita pelo usuário
    return render(
        request,
        'portal/index.html'  #Erro: Sendo uma boa prática de Django, é exigido uma subpasta com o nome do próprio app dentro da pasta para evitar erros.
# Correção: caminho corrigido para 'portal/index.html'
    )
