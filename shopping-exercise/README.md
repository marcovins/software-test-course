# Sistema de carrinho de compras e pagamento

Implementação da atividade de testes de integração. O sistema combina um
repositório de produtos em JSON, carrinho de compras e serviço de pagamento.
O `BankApi` representa a API externa; nos testes ela é substituída por
`Mock`, mantendo o teste determinístico e sem chamadas financeiras reais.

## Executar

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r shopping-exercise/requirements-dev.txt
python -m pytest shopping-exercise -v
```

Os testes unitários verificam persistência, regras de pagamento e interação
com a API mockada. Os testes de integração exercitam o fluxo entre produtos,
carrinho, checkout e pagamento aprovado ou negado.
