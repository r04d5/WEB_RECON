# AUTO-FFUF - Guia Rápido

## 🚀 Instalação Rápida

### Kali Linux / Debian / Ubuntu
```bash
sudo apt-get install ffuf wordlists
```

### Verificar Instalação
```bash
ffuf -h          # Verificar ffuf
ls /usr/share/wordlists/common.txt  # Verificar wordlist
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
4. Exibe TUDO em tempo real
5. Salva relatório em Markdown
```

## 📁 Resultado

```
web_recon_output/
└── scan_YYYYMMDD_HHMMSS/
    └── REPORT.md    # Relatório com tudo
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
- ✅ Todos os outputs do ffuf
- ✅ Comandos utilizados (prontos para copiar)
- ✅ Data, hora e target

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
```

## 🎯 Próximos Passos

1. Execute um scan: `python3 auto-ffuf.py http://alvo.com`
2. Revise o REPORT.md gerado
3. Investigue URLs interessantes

---

**Versão:** 1.0 | **Simples, Rápido, Eficiente** 🚀
