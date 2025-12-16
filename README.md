# Automação de Coleta de PDFs e Extração de Dados

Projeto de automação desenvolvido em Python para coletar PDFs a partir de um site com restrições a robôs, extrair dados tabulares desses arquivos e armazenar as informações em uma planilha do Google Sheets.

---

## 🎯 Objetivo

Automatizar um processo manual e repetitivo de:
- Navegação em múltiplas camadas de um site
- Download de arquivos PDF
- Extração de dados tabulares com estruturas variáveis
- Envio e organização dos dados em uma planilha do Google Sheets

---

## ⚙️ Como funciona (visão geral)

1. A automação navega pelo site utilizando **simulação de ações humanas (mouse e teclado)**  
2. O acesso ocorre em **múltiplos níveis/páginas do site**
3. Os arquivos PDF são baixados localmente
4. Os dados tabulares dos PDFs são extraídos, mesmo com **estruturas diferentes entre arquivos**
5. Os dados tratados são enviados para o **Google Sheets via API**

> ⚠️ O site não permite acesso por métodos tradicionais de scraping, sendo necessário o uso de automação gráfica.

---

## 🛠️ Tecnologias utilizadas

- Python 3.x
- PyAutoGUI (automação por mouse e teclado)
- OCR / extração de dados em PDF
- Google Sheets API
- Bibliotecas auxiliares para tratamento de dados

---

## 🧠 Desafios técnicos

- Site com **bloqueio a robôs**
- PDFs com **estruturas de tabelas diferentes**
- Necessidade de decisões manuais em determinados fluxos
- Sincronização entre navegação, download e leitura dos arquivos
- Tratamento de dados inconsistentes

---

## ⚠️ Limitações conhecidas

- Parte do processo exige **interação visual** (não 100% headless)
- A automação depende da resolução de tela e layout do site
- PDFs fora do padrão esperado podem exigir ajustes no parser

---

## ▶️ Como executar

```bash
pip install -r requirements.txt
python main.py
