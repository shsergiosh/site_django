from django.http import HttpResponse
from django.template import loader
from members.models import members
from members.models import PessoaForm
from django.shortcuts import render
def members(request):
    template = loader.get_template('membros.html')
    if request.method == "POST":
        form = PessoaForm(request.POST)

        if form.is_valid():
            nome = form.cleaned_data["nome"]
            cpf = form.cleaned_data["cpf"]
            mensagem = f"Cadastro realizado com sucesso! Nome: {nome} | CPF: {cpf}"
            form = PessoaForm()

    else:
        form = PessoaForm()

    return render(request, "membros.html", {
        "form": form,
        "mensagem":mensagem
    })