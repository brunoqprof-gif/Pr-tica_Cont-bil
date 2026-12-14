# Laboratório Contábil

Ambiente de aprendizagem para praticar escrituração contábil em partidas dobradas: lançar fatos, acompanhar Livro Diário, Razão, balancete e demonstrações, e imprimir os livros em formato A4 com termo de abertura e encerramento.

É um simulador educacional independente, feito em um único arquivo HTML — sem servidor, sem banco de dados e sem dependências externas. Os dados ficam no `localStorage` do navegador e podem ser exportados e restaurados em JSON.

![Tela de entrada](https://private-us-east-1.manuscdn.com/sessionFile/QRtSM0vvRUVoSJbO3gur2d/sandbox/E58aFC5FLCC9wMzQxqdZcl-images_1797210864571_na1fn_L2hvbWUvdWJ1bnR1L2xhYm9yYXRvcmlvLWNvbnRhYmlsL2RvY3MvY2FwYQ.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvUVJ0U00wdnZSVVZvU0piTzNndXIyZC9zYW5kYm94L0U1OGFGQzVGTENDOXdNelF4cWRaY2wtaW1hZ2VzXzE3OTcyMTA4NjQ1NzFfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyeGhZbTl5WVhSdmNtbHZMV052Ym5SaFltbHNMMlJ2WTNNdlkyRndZUS5wbmciLCJDb25kaXRpb24iOnsiRGF0ZUxlc3NUaGFuIjp7IkFXUzpFcG9jaFRpbWUiOjE3OTg3NjE2MDB9fX1dfQ__&Key-Pair-Id=K2QY5QTL8JSY6C&Signature=MEUCIQCZlKmylIfI-7VUjgbj1nMOSWrcA0JDE-v0af2lpXqCrQIgZDVHa-E0XLbEJnaR0OKJff4lPYBiNSW4CdlC-RE24Rs_)

## Recursos

**Contábil**

- Plano de contas padrão editável, com inclusão e remoção de contas por grupo (Ativo, Passivo, PL, Receita, Despesa).
- Lançamentos em partidas dobradas com validação de débito = crédito, data, histórico e importação de lote.
- Encerramento do exercício com transferência do resultado para o patrimônio líquido.
- Livro Diário e Livro Razão com saldo anterior, movimento e saldo final por conta.
- Balancete de verificação com conferência de débitos e créditos.
- Balanço Patrimonial com fechamento automático (Ativo = Passivo + PL).
- DRE, DMPL, DFC (método indireto) e notas explicativas geradas a partir dos lançamentos.
- Impressão de cada livro ou de todos em sequência, com capa, termo de abertura, termo de encerramento e campos de assinatura.
- Múltiplas empresas, cada uma com seu plano de contas, lançamentos e perfil fiscal.

**Fiscal e tributos**

- Ficha comparativa de IRPJ, CSLL, PIS, COFINS, ICMS, ISS, IPI, CPP e Simples Nacional.
- Simples Nacional com as tabelas dos Anexos I a V, cálculo da alíquota efetiva, Fator R e repartição por tributo.
- Simulador que compara MEI, Simples Nacional, Lucro Presumido e Lucro Real para o faturamento e a folha informados.
- Agenda de obrigações federais, estaduais e municipais.
- Legislação com links para os textos oficiais.
- Painel de obrigações digitais (ECD, ECF, EFD ICMS/IPI, EFD-Reinf, DCTFWeb, eSocial).

**Apoio**

- Exercícios com caso prático e gabarito comentado.
- Backup e restauração do estado completo em arquivo JSON.

![Painel](https://private-us-east-1.manuscdn.com/sessionFile/QRtSM0vvRUVoSJbO3gur2d/sandbox/E58aFC5FLCC9wMzQxqdZcl-images_1797210864571_na1fn_L2hvbWUvdWJ1bnR1L2xhYm9yYXRvcmlvLWNvbnRhYmlsL2RvY3MvcGFpbmVs.png?Policy=eyJTdGF0ZW1lbnQiOlt7IlJlc291cmNlIjoiaHR0cHM6Ly9wcml2YXRlLXVzLWVhc3QtMS5tYW51c2Nkbi5jb20vc2Vzc2lvbkZpbGUvUVJ0U00wdnZSVVZvU0piTzNndXIyZC9zYW5kYm94L0U1OGFGQzVGTENDOXdNelF4cWRaY2wtaW1hZ2VzXzE3OTcyMTA4NjQ1NzFfbmExZm5fTDJodmJXVXZkV0oxYm5SMUwyeGhZbTl5WVhSdmNtbHZMV052Ym5SaFltbHNMMlJ2WTNNdmNHRnBibVZzLnBuZyIsIkNvbmRpdGlvbiI6eyJEYXRlTGVzc1RoYW4iOnsiQVdTOkVwb2NoVGltZSI6MTc5ODc2MTYwMH19fV19&Key-Pair-Id=K2QY5QTL8JSY6C&Signature=MEQCIBtSGIGkZoAWfjmLmC3uYaIyBgSsMW8Mkzp3voTK80MeAiBiSnAYq3emY2Xlx0eWAeg2FPodvzQtrfpPBtKggG7GTA__)

## Como usar

Não há instalação. Abra o arquivo `index.html` em qualquer navegador moderno (Chrome, Edge, Firefox ou Safari), ou publique a página como descrito abaixo.

O primeiro acesso já vem com a empresa de exemplo *Comercial Horizonte Ltda.* e cinco lançamentos que fecham o balanço em R$ 64.500,00. Para começar do zero, crie uma nova empresa em **Empresas** — ela nasce com o plano de contas padrão e sem lançamentos.

Os dados são gravados automaticamente a cada alteração. Use **Backup** para exportar um JSON antes de trocar de computador ou navegador.

## Publicar no GitHub Pages

1. Crie um repositório vazio no GitHub (pode ser público ou privado).
2. Envie o conteúdo desta pasta:

   ```bash
   git init
   git add .
   git commit -m "Laboratório Contábil: versão inicial"
   git branch -M main
   git remote add origin https://github.com/SEU-USUARIO/laboratorio-contabil.git
   git push -u origin main
   ```

3. No repositório, abra **Settings → Pages**, escolha **Deploy from a branch**, selecione a branch `main` e a pasta `/ (root)`. Salve.
4. Em alguns minutos o laboratório estará em `https://SEU-USUARIO.github.io/laboratorio-contabil/`.

O arquivo precisa se chamar `index.html` para o Pages abri-lo na raiz do endereço — por isso o nome foi mantido assim.

## Estrutura do repositório

```
laboratorio-contabil/
├── index.html        aplicação completa (HTML, CSS e JavaScript em um arquivo)
├── README.md         esta documentação
├── LICENSE           licença MIT
├── .gitignore        arquivos que não devem ser versionados
└── docs/             capturas de tela usadas neste README
```

Não existem outros arquivos necessários para o funcionamento: não há dependências de npm, CDN, fontes externas ou imagens obrigatórias. As capturas em `docs/` servem apenas à documentação.

## Dados e privacidade

Todo o processamento acontece no navegador. Nenhum lançamento, nome de aluno ou dado de empresa é enviado a servidores. As informações ficam na chave `contabilLabV1` do `localStorage` do navegador usado e podem ser apagadas ao limpar os dados de navegação — daí a importância do backup em JSON.

## Base normativa

As tabelas e regras seguem a legislação vigente em 2026, entre outras:

- Lei 6.404/1976 (Lei das S.A.) — demonstrações contábeis e DMPL.
- Lei Complementar 123/2006 — Simples Nacional, com as tabelas dos Anexos I a V.
- Lei Complementar 123/2006, art. 18-A — MEI e limite de faturamento.
- Lei 9.430/1996 e Decreto 9.580/2018 — IRPJ e adicional.
- Resolução CFC 1.330/2011 e ITG 1000 — escrituração contábil simplificada.
- Manual de Orientação da ECD (Receita Federal) e obrigações digitais correlatas.

## Limitações

Este é um laboratório didático, não um sistema de escrituração comercial. O plano de contas é simplificado, a DRE e o DFC seguem modelos reduzidos e não há apuração de impostos para recolhimento, emissão de notas ou integração com a Receita Federal. A reforma tributária (CBS e IBS) não está modelada; o simulador trabalha com ICMS e ISS no regime atual.

As alíquotas e datas da agenda devem ser conferidas na legislação oficial antes de qualquer uso prático.

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
