from rest_framework import viewsets
from .models import Projeto, Tarefa
from .serializers import ProjetoSerializer, TarefaSerializer

class TarefaViewSet(viewsets.ModelViewSet):
    queryset = Tarefa.objects.select_related('projeto', 'atribuido_a').all()
    serializer_class = TarefaSerializer

class ProjetoViewSet(viewsets.ModelViewSet):
    queryset = Projeto.objects.prefetch_related('tarefas').all()
    serializer_class = ProjetoSerializer