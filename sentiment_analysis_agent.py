#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Agente de Análise de Sentimentos
Analisa sentimentos de textos em português usando análise baseada em palavras-chave
"""

import re
from typing import Dict, List, Tuple
from collections import Counter


class SentimentAnalysisAgent:
    """Agente para análise de sentimentos em textos em português"""

    def __init__(self):
        # Dicionário de palavras positivas
        self.positive_words = {
            'adorei', 'incrível', 'melhor', 'feliz', 'maravilha', 'excelente',
            'ótimo', 'bom', 'boa', 'perfeito', 'amei', 'fantástico', 'legal',
            'alegre', 'satisfeito', 'positivo', 'sucesso', 'conquistar', 'alcançar',
            'superou', 'expectativas', 'consegui', 'finalmente', 'objetivo'
        }

        # Dicionário de palavras negativas
        self.negative_words = {
            'horrível', 'péssimo', 'pior', 'terrível', 'ruim', 'frustrado',
            'decepcionado', 'nunca mais', 'errado', 'triste', 'mal', 'ódio',
            'detesto', 'problema', 'defeito', 'falha', 'fria', 'frio',
            'absolutamente terrível', 'decepção'
        }

        # Dicionário de palavras neutras
        self.neutral_words = {
            'ok', 'normal', 'esperado', 'especificações', 'prazo', 'cumpriu',
            'interessante', 'informações', 'relevantes', 'objetivo'
        }

        # Intensificadores
        self.intensifiers = {
            'muito', 'extremamente', 'absolutamente', 'completamente',
            'totalmente', 'super', 'demais', 'bastante'
        }

        # Negações
        self.negations = {'não', 'nunca', 'nem', 'jamais', 'nada'}

    def preprocess_text(self, text: str) -> str:
        """Preprocessa o texto para análise"""
        # Converte para minúsculas
        text = text.lower()
        # Remove pontuação extra, mantendo espaços
        text = re.sub(r'[^\w\s]', ' ', text)
        return text

    def calculate_sentiment_score(self, text: str) -> Tuple[str, float, Dict[str, int]]:
        """
        Calcula o score de sentimento do texto

        Returns:
            Tuple com (classificação, confiança, contadores)
        """
        processed_text = self.preprocess_text(text)
        words = processed_text.split()

        # Contadores
        positive_count = 0
        negative_count = 0
        neutral_count = 0

        # Detecta intensificadores e negações
        for i, word in enumerate(words):
            # Verifica se há intensificador antes
            intensifier_multiplier = 1.0
            if i > 0 and words[i-1] in self.intensifiers:
                intensifier_multiplier = 1.5

            # Verifica se há negação antes
            is_negated = False
            if i > 0 and words[i-1] in self.negations:
                is_negated = True

            # Conta palavras positivas
            if word in self.positive_words:
                if is_negated:
                    negative_count += intensifier_multiplier
                else:
                    positive_count += intensifier_multiplier

            # Conta palavras negativas
            elif word in self.negative_words:
                if is_negated:
                    positive_count += intensifier_multiplier
                else:
                    negative_count += intensifier_multiplier

            # Conta palavras neutras
            elif word in self.neutral_words:
                neutral_count += 1

        # Calcula o score total
        total_score = positive_count - negative_count
        total_words = positive_count + negative_count + neutral_count

        # Classifica o sentimento
        if total_score > 0.5:
            sentiment = "POSITIVO"
            confidence = min(positive_count / max(total_words, 1) * 100, 100)
        elif total_score < -0.5:
            sentiment = "NEGATIVO"
            confidence = min(negative_count / max(total_words, 1) * 100, 100)
        else:
            sentiment = "NEUTRO"
            confidence = min(neutral_count / max(total_words, 1) * 100, 50)

        counters = {
            'positivas': int(positive_count),
            'negativas': int(negative_count),
            'neutras': neutral_count
        }

        return sentiment, confidence, counters

    def analyze_file(self, filepath: str) -> List[Dict]:
        """Analisa todos os textos de um arquivo"""
        results = []

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                texts = f.readlines()

            for idx, text in enumerate(texts, 1):
                text = text.strip()
                if not text:
                    continue

                sentiment, confidence, counters = self.calculate_sentiment_score(text)

                results.append({
                    'id': idx,
                    'texto': text,
                    'sentimento': sentiment,
                    'confianca': confidence,
                    'contadores': counters
                })

        except FileNotFoundError:
            print(f"Erro: Arquivo '{filepath}' não encontrado!")
            return []
        except Exception as e:
            print(f"Erro ao processar arquivo: {e}")
            return []

        return results

    def generate_report(self, results: List[Dict]) -> str:
        """Gera um relatório formatado dos resultados"""
        if not results:
            return "Nenhum resultado para exibir."

        report = []
        report.append("=" * 80)
        report.append("RELATÓRIO DE ANÁLISE DE SENTIMENTOS")
        report.append("=" * 80)
        report.append("")

        # Estatísticas gerais
        total = len(results)
        sentiments = [r['sentimento'] for r in results]
        sentiment_counts = Counter(sentiments)

        report.append(f"Total de textos analisados: {total}")
        report.append(f"  - Positivos: {sentiment_counts.get('POSITIVO', 0)} ({sentiment_counts.get('POSITIVO', 0)/total*100:.1f}%)")
        report.append(f"  - Negativos: {sentiment_counts.get('NEGATIVO', 0)} ({sentiment_counts.get('NEGATIVO', 0)/total*100:.1f}%)")
        report.append(f"  - Neutros: {sentiment_counts.get('NEUTRO', 0)} ({sentiment_counts.get('NEUTRO', 0)/total*100:.1f}%)")
        report.append("")
        report.append("-" * 80)
        report.append("ANÁLISE DETALHADA")
        report.append("-" * 80)

        # Detalhes de cada texto
        for result in results:
            report.append("")
            report.append(f"Texto #{result['id']}:")
            report.append(f"  \"{result['texto'][:70]}{'...' if len(result['texto']) > 70 else ''}\"")
            report.append(f"  Sentimento: {result['sentimento']}")
            report.append(f"  Confiança: {result['confianca']:.1f}%")
            report.append(f"  Palavras: +{result['contadores']['positivas']} / -{result['contadores']['negativas']} / ={result['contadores']['neutras']}")

        report.append("")
        report.append("=" * 80)

        return "\n".join(report)


def main():
    """Função principal"""
    print("🤖 Iniciando Agente de Análise de Sentimentos...\n")

    # Cria o agente
    agent = SentimentAnalysisAgent()

    # Analisa o arquivo
    filepath = 'sample_texts.txt'
    print(f"📄 Analisando arquivo: {filepath}\n")

    results = agent.analyze_file(filepath)

    if results:
        # Gera e exibe o relatório
        report = agent.generate_report(results)
        print(report)

        # Salva o relatório em arquivo
        report_file = 'sentiment_analysis_report.txt'
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"\n✅ Relatório salvo em: {report_file}")
    else:
        print("❌ Nenhum texto foi analisado.")


if __name__ == "__main__":
    main()
