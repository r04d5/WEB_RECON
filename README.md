# AUTO-FFUF - Automatizador FFUFpara Enumeração Web

Ferramenta simples que automatiza a execução de **ffuf** em paralelo para enumerar diretórios e subdomínios simultaneamente.

## 🚀 Uso Rápido

```bash
# Enumeração básica
python3 auto-ffuf.py http://target.com

# Com wordlist customizada
python3 auto-ffuf.py target.com --wordlist /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt

# Salvar output em outro diretório
python3 auto-ffuf.py target.com --output ~/scans/
```

## 📋 Opções

```
Uso: python3 auto-ffuf.py <target> [opções]

Posicionais:
  target              Target URL ou domínio

Opções:
  -h, --help          Mostra ajuda
  -w, --wordlist      Caminho para wordlist
  -o, --output        Diretório de saída
```

## 📊 O que faz

1. **Enumera diretórios** - Executa `ffuf` com padrão `/FUZZ`
2. **Enumera subdomínios** - Executa `ffuf` com padrão `FUZZ.domain`
3. **Em paralelo** - Ambas execuções rodam simultaneamente
4. **Exibe saída em tempo real** - Mostra resultados do ffuf enquanto executa
5. **Salva relatório** - Gera `REPORT.md` com todos os comandos e outputs

## 📁 Output

```
web_recon_output/
└── scan_20260315_143022/
    └── REPORT.md              # Relatório com comandos e outputs
```

## 📦 Requisitos

- Python 3.7+
- ffuf ([instalação](https://github.com/ffuf/ffuf))
- Wordlist (ex: `/usr/share/wordlists/common.txt`)

### Instalar em Kali Linux

```bash
sudo apt-get update
sudo apt-get install -y ffuf wordlists
```

## 💡 Exemplos

### Scan básico
```bash
python3 auto-ffuf.py http://testphp.vulnweb.com
```

### Com Dirbuster wordlist (mais abrangente)
```bash
python3 auto-ffuf.py target.com --wordlist /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
```

### Salvar em diretório específico
```bash
python3 auto-ffuf.py target.com --output ~/meus_scans/alvo1/
```

## 🔍 Relatório Gerado

O arquivo `REPORT.md` contém:
- Data e hora do scan
- Target utilizado
- Wordlist utilizada
- **Todos os outputs do ffuf** (diretórios e subdomínios encontrados)
- **Comandos executados** (prontos para copiar/colar)

Exemplo:

```markdown
# AUTO-FFUF Report

- **Data:** 15/03/2026 14:30:22
- **Target:** http://target.com
- **Wordlist:** /usr/share/wordlists/common.txt

## Output

[... saída completa do ffuf ...]

## Comandos Utilizados

```bash
ffuf -u 'http://target.com/FUZZ' -w /usr/share/wordlists/common.txt -mc 200,301,302,401,403
ffuf -u 'http://FUZZ.target.com' -w /usr/share/wordlists/common.txt -mc 200,301,302,401,403
```
```

## ⚙️ Como Funciona

```
1. Valida o target URL
2. Valida a wordlist
3. Executa em paralelo:
   ├─ ffuf para diretórios (URL/FUZZ)
   └─ ffuf para subdomínios (FUZZ.domain)
4. Exibe outputs em tempo real (colorizado)
5. Salva relatório Markdown com tudo
```

## ⚠️ Importante

- **Use apenas em alvos autorizados** - CTF, labs, ou com permissão explícita
- Respei rate limits - reduza frequência de requisições se necessário
- Alguns alvos podem ter WAF/proteção - ajuste conforme necessário

## 📝 Notas

- Ferramenta desenvolvida para CTF e pentest
- Utiliza ffuf - ferramenta rápida e eficiente
- Outputs em cores para melhor legibilidade
- Relatórios em Markdown para fácil documentação

---

**Version:** 1.0 | **Compatible:** Python 3.7+ | **License:** Educational
