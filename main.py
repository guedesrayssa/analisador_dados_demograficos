# Arquivo principal para desenvolvimento e teste do analisador demográfico
import demographic_data_analyzer
from unittest import main

# Executa a função principal para visualizar os resultados
demographic_data_analyzer.calcular_dados_demograficos()

# Executa automaticamente os testes unitários
main(module='test_module', exit=False)