# Agente de Análise de Sentimentos 🤖

Um agente inteligente para análise de sentimentos em textos em português, utilizando processamento de linguagem natural baseado em palavras-chave e regras linguísticas.

## Descrição

Este projeto implementa um agente de análise de sentimentos que classifica textos em português em três categorias: **positivo**, **negativo** ou **neutro**. O agente utiliza dicionários de palavras, detecta intensificadores e negações, e calcula um score de confiança para cada análise.

## Características

- ✅ Análise de sentimentos em português
- ✅ Classificação em 3 categorias (positivo, negativo, neutro)
- ✅ Detecção de intensificadores (muito, extremamente, etc.)
- ✅ Tratamento de negações (não, nunca, jamais, etc.)
- ✅ Cálculo de confiança da classificação
- ✅ Relatório detalhado com estatísticas
- ✅ Exportação de resultados em arquivo texto
- ✅ Interface de linha de comando simples

## Requisitos

- Python 3.6 ou superior
- Nenhuma biblioteca externa necessária (usa apenas bibliotecas padrão)

## Instalação

- Clone o Rep.

## Como Usar

### Uso Básico

1. Certifique-se de que o arquivo `sample_texts.txt` existe com os textos a serem analisados (um texto por linha)

2. Execute o agente:

```bash
python3 sentiment_analysis_agent.py
```

3. O agente irá:
   - Ler todos os textos do arquivo
   - Analisar cada texto
   - Exibir o relatório no console
   - Salvar o relatório em `sentiment_analysis_report.txt`

### Uso Programático

Você também pode usar o agente no seu próprio código:

```python
from sentiment_analysis_agent import SentimentAnalysisAgent

# Criar instância do agente
agent = SentimentAnalysisAgent()

# Analisar um texto individual
texto = "Adorei este produto! Superou minhas expectativas."
sentimento, confianca, contadores = agent.calculate_sentiment_score(texto)

print(f"Sentimento: {sentimento}")
print(f"Confiança: {confianca:.1f}%")
print(f"Contadores: {contadores}")

# Analisar arquivo completo
resultados = agent.analyze_file('meus_textos.txt')
relatorio = agent.generate_report(resultados)
print(relatorio)
```

## Formato do Arquivo de Entrada

O arquivo `sample_texts.txt` deve conter um texto por linha:

```
Eu adorei esse filme! Foi incrível.
Que dia horrível, tudo deu errado.
O produto chegou dentro do prazo esperado.
```

## Exemplo de Saída

```
================================================================================
RELATÓRIO DE ANÁLISE DE SENTIMENTOS
================================================================================

Total de textos analisados: 10
  - Positivos: 4 (40.0%)
  - Negativos: 4 (40.0%)
  - Neutros: 2 (20.0%)

--------------------------------------------------------------------------------
ANÁLISE DETALHADA
--------------------------------------------------------------------------------

Texto #1:
  "Eu adorei esse filme! Foi incrível, a melhor experiência que tive no c..."
  Sentimento: POSITIVO
  Confiança: 100.0%
  Palavras: +3 / -0 / =0

...
```

## Como Funciona

### 1. Pré-processamento

O texto é convertido para minúsculas e a pontuação é removida, mantendo apenas palavras.

### 2. Análise de Palavras

O agente utiliza três dicionários principais:

- **Palavras Positivas**: adorei, incrível, melhor, feliz, maravilha, excelente, etc.
- **Palavras Negativas**: horrível, péssimo, pior, terrível, ruim, frustrado, etc.
- **Palavras Neutras**: ok, normal, esperado, interessante, etc.

### 3. Detecção de Modificadores

- **Intensificadores**: Multiplicam o peso da palavra (muito, extremamente, absolutamente)
- **Negações**: Invertem o sentimento da palavra seguinte (não, nunca, jamais)

### 4. Cálculo do Score

```
score_total = palavras_positivas - palavras_negativas

Se score > 0.5  → POSITIVO
Se score < -0.5 → NEGATIVO
Caso contrário   → NEUTRO
```

### 5. Cálculo de Confiança

A confiança é calculada com base na proporção de palavras relevantes encontradas no texto.

## Personalização

### Adicionar Novas Palavras

Edite o arquivo `sentiment_analysis_agent.py` e adicione palavras aos dicionários:

```python
self.positive_words = {
    'adorei', 'incrível', 'melhor', 'feliz',
    'sua_palavra_positiva',  # Adicione aqui
}

self.negative_words = {
    'horrível', 'péssimo', 'pior', 'terrível',
    'sua_palavra_negativa',  # Adicione aqui
}
```

### Ajustar Sensibilidade

Modifique os limiares de classificação na função `calculate_sentiment_score`:

```python
if total_score > 0.5:  # Altere este valor (0.5)
    sentiment = "POSITIVO"
elif total_score < -0.5:  # Altere este valor (-0.5)
    sentiment = "NEGATIVO"
```

### Customizar Intensificadores

Ajuste o multiplicador de intensificadores:

```python
if i > 0 and words[i-1] in self.intensifiers:
    intensifier_multiplier = 1.5  # Altere este valor
```

## Limitações

- **Baseado em regras**: Não utiliza machine learning, portanto pode não capturar nuances complexas
- **Dependente do dicionário**: Palavras não presentes nos dicionários não são consideradas
- **Contexto limitado**: Analisa principalmente palavras individuais e pares simples
- **Sarcasmo e ironia**: Não detecta sarcasmo ou ironia
- **Idioma**: Otimizado apenas para português brasileiro

## Melhorias Futuras

- [ ] Implementar análise de contexto mais avançada
- [ ] Adicionar suporte para frases idiomáticas
- [ ] Integrar com modelos de machine learning
- [ ] Suportar múltiplos idiomas
- [ ] Interface web interativa
- [ ] API REST para integração
- [ ] Visualização gráfica dos resultados
- [ ] Exportação em JSON e CSV

## Suporte

Para reportar bugs ou sugerir melhorias, abra uma issue no repositório.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!
