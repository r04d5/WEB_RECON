# AUTO-FFUF - Automatizador FFUF para Enumeração Web

Ferramenta simples que automatiza a execução de **ffuf** em paralelo para enumerar diretórios e subdomínios simultaneamente, com saída clara e organizada.

## 🚀 Uso Rápido

```bash
# Enumeração básica
python3 auto-ffuf.py http://target.com

# Com wordlist customizada
python3 auto-ffuf.py target.com --wordlist /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt

# Salvar output em outro diretório
python3 auto-ffuf.py target.com --output ~/scans/
```

## 📊 Saída Melhorada

A ferramenta agora exibe os resultados de forma **clara e organizada**:

```
================================================================================
AUTO-FFUF v1.0 - Web Enumeration Tool
================================================================================

✓ Target: http://variatype.htb
✓ Wordlist: /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt

Executando scanning em paralelo...

================================================================================
RESULTADOS DO SCANNING
================================================================================

📁 DIRETÓRIOS (15 encontrados)
────────────────────────────────────────────────────────────────────────────
[200] http://variatype.htb/api
[301] http://variatype.htb/admin
[403] http://variatype.htb/config
[200] http://variatype.htb/uploads
... mais resultados ...

🌐 SUBDOMÍNIOS (3 encontrados)
────────────────────────────────────────────────────────────────────────────
[200] http://api.variatype.htb
[301] http://admin.variatype.htb
[200] http://dev.variatype.htb

================================================================================

✓ Scan concluído em 45.32s
✓ Relatório salvo em: web_recon_output/scan_20260315_143022/REPORT.md
```

### Melhorias de Saída:
- ✅ **Resultados Separados** - Diretórios e subdomínios em seções distintas
- ✅ **Cores por Status HTTP** - Verde (2xx), Amarelo (3xx), Azul (4xx)
- ✅ **Contadores** - Mostra total de resultados encontrados
- ✅ **Sem Poluição** - Saída ffuf limpa, apenas resultados relevantes
- ✅ **Relatório Markdown** - Documenta todos os comandos usados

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
4. **Exibe lado a lado** - Resultados organizados sem mistura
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
python3 auto-ffuf.py target.com -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
```

### Salvar em diretório específico
```bash
python3 auto-ffuf.py target.com -o ~/meus_scans/alvo1/
```

## 🔍 Relatório Gerado

O arquivo `REPORT.md` contém:
- Data e hora do scan
- Target utilizado
- Wordlist utilizada
- **Todos os resultados encontrados** (diretórios e subdomínios)
- **Comandos executados** (prontos para copiar/colar)

Exemplo:

```markdown
# AUTO-FFUF Report

- **Data:** 15/03/2026 14:30:22
- **Target:** http://target.com
- **Wordlist:** /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt

## 📊 Resultados

# Diretórios Encontrados (Total: 15)
http://target.com/api [Status: 200]
http://target.com/admin [Status: 301]
...

# Subdomínios Encontrados (Total: 3)
http://api.target.com [Status: 200]
http://admin.target.com [Status: 301]
...

## 🛠️ Comandos Utilizados

```bash
ffuf -u 'http://target.com/FUZZ' -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt -mc 200,301,302,401,403 -s
ffuf -u 'http://FUZZ.target.com' -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt -mc 200,301,302,401,403 -s
```
```

## ⚙️ Como Funciona

```
1. Valida o target URL
2. Valida a wordlist
3. Executa em paralelo:
   ├─ ffuf para diretórios (URL/FUZZ)
   └─ ffuf para subdomínios (FUZZ.domain)
4. Exibe outputs organizados (sem mistura)
5. Salva relatório Markdown com tudo
```

## ⚠️ Importante

- **Use apenas em alvos autorizados** - CTF, labs, ou com permissão explícita
- Respeite rate limits - alguns servidores podem ser sensíveis
- Wordlists grandes gastam mais tempo e recursos

## 📝 Notas

- Ferramenta desenvolvida para CTF e pentest
- Utiliza ffuf - ferramenta rápida e eficiente de fuzzing web
- Saída clara com cores para melhor legibilidade
- Relatórios automáticos em Markdown para documentação

---

**Version:** 1.0 | **Compatible:** Python 3.7+ | **License:** Educational
