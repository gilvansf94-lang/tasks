from rest_framework import serializers
from .models import Projeto, Tarefa

class TarefaSerializer(serializers.ModelSerializer):
    atribuido_a = serializers.ReadOnlyField(source='atribuido_a.username') 

    class Meta:
        model = Tarefa
        fields = (
            'id', 
            'projeto', 
            'titulo', 
            'descricao', 
            'status', 
            'prioridade', 
            'prazo', 
            'atribuido_a'
        )

class ProjetoSerializer(serializers.ModelSerializer):
    tarefas = TarefaSerializer(many=True, read_only=True) 
    
    class Meta:
        model = Projeto
        fields = ('id', 'nome', 'descricao', 'data_criacao', 'tarefas')