# Sistema Escolar Django
- Projeto acadêmico de sistema escolar para matricular pessoas, com estrutura baseada em aplicativos Django.
foco principal: Corrigir erros e fazer manutenção do sistema para que este funcione corretamente.

# Erros Principais Encontrados
Erro 1 | portal/models.py
problema: O módulo timezone usado no arquivo models.py não foi importado e gera NomeError.

Erro 2 | portal/models.py
problema: Campos como matricula são numerações que não precisam ser calculadas, CharField é a opção correta, pois IntegerField não preservaria a formatação, como números com zeros na frente.
Antes: matricula = models.IntegerField()
Depois: matricula = models.CharField(max_length=10)

Erro 3 | portal/views.py
problema: Sendo uma boa prática de Django, é exigido uma subpasta com o nome do próprio app dentro da pasta para evitar erros.
Antes: 'templates/portal/index.html'
Depois: 'portal/index.html'

Erro 4 | portal/forms.py
problema: importação relativa geralmente falha no django.
Correção: adicionado importação a partir da raiz do projeto 
Antes: from models import Professor
Depois: from portal.models import Professor

Erro 5 | portal/admin.py
problema: Foi exibido 'especialiadade' no admin, o que não bate com o projeto de matricula(e não bate com o modelo) e sim com o sistema médico. O correto seria 'disciplina'.

Erro 6 | portal/urls.py
problema: Foi registrado a rota 'cadastro/' que aponta para views.cadastro. Entretanto, esta função não existe em views.py.

Erro 7 | sistema/urls.py
problema: Erro de sintaxe por conter texto livre dentro de urlpatterns.

Erro 8 | sistema/settings.py
problema: Sem o app 'portal'no INSTALLED_APPS, o Django não reconhece o app e o ignora.

# Instrução de como rodar o projeto localmente
python -m pip install django pillow
python manage.py migrate
python manage.py runserver



YASMIN DE AVILA CHAGAS 🤺