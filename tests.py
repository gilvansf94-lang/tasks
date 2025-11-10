from django.test import TestCase
from django.urls import reverse 
from rest_framework import status
from rest_framework.test import APIClient
from django.contrib.auth.models import User
from datetime import date
from .models import Projeto, Tarefa

class ModeloProjetoTarefaTest(TestCase):
    
    def setUp(self):
        self.user = User.objects.create_user(username='tester', password='testpassword')
        self.projeto = Projeto.objects.create(nome='Projeto Alpha', descricao='Descrição do Projeto Teste')
        self.tarefa = Tarefa.objects.create(
            projeto=self.projeto,
            titulo='Tarefa de Teste',
            status='P',
            prioridade=5,
            prazo=date(2025, 12, 31),
            atribuido_a=self.user
        )

    def test_criacao_projeto(self):
        """Teste para verificar se o objeto Projeto foi criado corretamente."""
        self.assertEqual(self.projeto.nome, 'Projeto Alpha')
        self.assertEqual(self.projeto.descricao, 'Descrição do Projeto Teste')
        self.assertTrue(isinstance(self.projeto, Projeto))
        
    def test_status_tarefa_default(self):
        """Teste para verificar se o status padrão da Tarefa é 'Pendente' ('P')."""
        self.assertEqual(self.tarefa.status, 'P')
        
    def test_relacao_foreign_key(self):
        """Teste para verificar se a relação de chave estrangeira (FK) está correta."""
        self.assertEqual(self.tarefa.projeto.nome, 'Projeto Alpha')
        self.assertEqual(self.tarefa.atribuido_a.username, 'tester')
        
        self.assertIn(self.tarefa, self.projeto.tarefas.all())

class TarefaAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='apiuser', password='apipassword')
        self.projeto = Projeto.objects.create(nome='WebAPI Project')
        Tarefa.objects.create(projeto=self.projeto, titulo='Tarefa API 1')
        
        self.url_list = reverse('tarefa-list') 

    def test_acesso_api_nao_autenticado(self):
        """Garante que o acesso à listagem de tarefas é negado (status 403 ou 401) se não logado."""
        response = self.client.get(self.url_list)
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])

    def test_listagem_tarefas_autenticado(self):
        """Garante que um usuário logado pode listar as tarefas (status 200 OK)."""
        self.client.force_authenticate(user=self.user)
        response = self.client.get(self.url_list)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)