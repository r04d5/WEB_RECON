# AUTO-FFUF - Guia Rápido

## 🚀 Instalação Rápida

### Kali Linux / Debian / Ubuntu
```bash
sudo apt-get install ffuf wordlists
```

### Verificar Instalação
```bash
ffuf -h          # Verificar ffuf
ls /usr/share/wordlists/ # Verificar wordlist
```

## ⚡ Uso Rápido

### Scan Básico
```bash
python3 auto-ffuf.py http://target.com
```

### Scan com Wordlist Medium (mais completo)
```bash
python3 auto-ffuf.py target.com -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
```

### Scan em Diretório Customizado
```bash
python3 auto-ffuf.py target.com -o ~/meus_scans/
```

## 📊 O que Acontece

```
1. Valida o target
2. Valida a wordlist  
3. Executa ffuf em PARALELO:
   ├─ Enumera diretórios (URL/FUZZ)
   └─ Enumera subdomínios (FUZZ.domain)
4. Exibe resultados ORGANIZADOS e COLORIDOS
5. Salva tudo em Markdown
```

## 🎨 Visualizar Saída

Você verá na tela:

```
================================================================================
AUTO-FFUF v1.0 - Web Enumeration Tool
================================================================================

✓ Target: http://target.com
✓ Wordlist: /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt

Executando scanning em paralelo...

================================================================================
RESULTADOS DO SCANNING
================================================================================

📁 DIRETÓRIOS (15 encontrados)
────────────────────────────────────────────────────────────────────────────
[200] http://target.com/api
[301] http://target.com/admin
[403] http://target.com/config
... mais ...

🌐 SUBDOMÍNIOS (3 encontrados)
────────────────────────────────────────────────────────────────────────────
[200] http://api.target.com
[301] http://admin.target.com
... mais ...

================================================================================

✓ Scan concluído em 45.32s
✓ Relatório salvo em: web_recon_output/scan_20260315_143022/REPORT.md
```

### Cores por Status:
- 🟢 **Verde** = 200-299 (Success)
- 🟡 **Amarelo** = 300-399 (Redirect)
- 🔵 **Azul** = 400-499 (Client Error)

## 📁 Resultado

```
web_recon_output/
└── scan_YYYYMMDD_HHMMSS/
    └── REPORT.md    # Relatório com resultados e comandos
```

## 💡 Exemplos Práticos

### CTF Rápido
```bash
python3 auto-ffuf.py target.ctf.local
```

### Análise Mais Profunda
```bash
python3 auto-ffuf.py target.com -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
```

### Salvar Resultado Específico
```bash
python3 auto-ffuf.py target.com -o ./ctf_scans/alvo1/
```

## 📝 Relatório Gerado

O `REPORT.md` contém:
- ✅ Todos os diretórios encontrados com status HTTP
- ✅ Todos os subdomínios encontrados com status HTTP
- ✅ Comandos utilizados (prontos para copiar)
- ✅ Data, hora e target do scan

## ❓ Troubleshooting

### "ffuf: command not found"
```bash
sudo apt-get install ffuf
```

### "Wordlist não encontrada"
```bash
python3 auto-ffuf.py target.com -w /seu/caminho/wordlist.txt
```

### Conexão recusada
```bash
curl -I http://target.com  # Verificar se está online
ping target.com            # Verificar conectividade
```

## 🎯 Próximos Passos

1. Execute um scan: `python3 auto-ffuf.py http://alvo.com`
2. Revise o REPORT.md gerado
3. Investigue URLs interessantes no navegador
4. Use ferramentas adicionais (nikto, sqlmap, etc)

---

**Versão:** 1.0 | **Simples, Rápido, Limpo** 🚀
