#!/usr/bin/env python3
"""
auto-ffuf.py - Automatizador de FFUF para Enumeração Web
Executa ffuf em paralelo para diretórios e subdomínios
"""

import argparse
import subprocess
import sys
import os
import time
import re
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse


class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


class AutoFFUF:
    def __init__(self, target, wordlist=None, output_dir="web_recon_output"):
        self.target = target
        self.wordlist = wordlist or "/usr/share/wordlists/common.txt"
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.session_dir = os.path.join(output_dir, f"scan_{self.timestamp}")
        self.commands = []
        self.output = []
        
        Path(self.session_dir).mkdir(parents=True, exist_ok=True)
    
    def _validate_target(self):
        """Valida o target URL"""
        if not self.target.startswith(('http://', 'https://')):
            self.target = f"http://{self.target}"
        
        try:
            result = urlparse(self.target)
            if not result.netloc:
                raise ValueError("URL inválida")
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Erro ao processar target: {e}{Colors.RESET}")
            sys.exit(1)
        
        print(f"{Colors.GREEN}✓ Target: {self.target}{Colors.RESET}")
    
    def _validate_wordlist(self):
        """Verifica se a wordlist existe"""
        if not os.path.exists(self.wordlist):
            alternatives = [
                "/usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt",
                "/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt",
            ]
            
            found = False
            for alt in alternatives:
                if os.path.exists(alt):
                    self.wordlist = alt
                    found = True
                    break
            
            if not found:
                print(f"{Colors.YELLOW}[!] Nenhuma wordlist padrão encontrada{Colors.RESET}")
                sys.exit(1)
        
        print(f"{Colors.GREEN}✓ Wordlist: {self.wordlist}{Colors.RESET}")
    
    def _run_ffuf(self, url_pattern, description):
        """Executa ffuf e captura resultados"""
        command = f"ffuf -u '{url_pattern}' -w {self.wordlist} -mc 200,301,302,401,403 -s"
        
        self.commands.append(command)
        
        try:
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1
            )
            
            output = ""
            stderr = ""
            for line in process.stdout:
                output += line
            
            _, err = process.communicate()
            stderr += err
            
            return output, description
            
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Erro: {e}{Colors.RESET}")
            return "", description
    
    def _parse_results(self, output):
        """Extrai URLs encontradas da saída ffuf"""
        results = []
        
        # ffuf com -s (silent) mostra apenas os resultados encontrados
        # Formato: URL [Status: XXX]
        pattern = r'(https?://\S+)\s+\[Status:\s*(\d+)'
        
        for match in re.findall(pattern, output):
            url = match[0].strip()
            status = match[1]
            results.append((url, status))
        
        return results
    
    def _run_parallel(self):
        """Executa ffuf em paralelo para diretórios e subdomínios"""
        domain = urlparse(self.target).netloc
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}Executando scanning em paralelo...{Colors.RESET}\n")
        
        with ThreadPoolExecutor(max_workers=2) as executor:
            # Enumerar diretórios
            future_dirs = executor.submit(
                self._run_ffuf,
                f"{self.target}/FUZZ",
                "Diretórios"
            )
            
            # Enumerar subdomínios
            future_subs = executor.submit(
                self._run_ffuf,
                f"http://FUZZ.{domain}",
                "Subdomínios"
            )
            
            dirs_output, dirs_desc = future_dirs.result()
            subs_output, subs_desc = future_subs.result()
        
        # Parse resultados
        dirs_results = self._parse_results(dirs_output)
        subs_results = self._parse_results(subs_output)
        
        # Exibir resultados formatados
        self._display_results(dirs_results, subs_results)
        
        # Salvar em self.output para relatório
        self.output.append(f"# Diretórios Encontrados (Total: {len(dirs_results)})\n")
        for url, status in dirs_results:
            self.output.append(f"{url} [Status: {status}]\n")
        
        self.output.append(f"\n# Subdomínios Encontrados (Total: {len(subs_results)})\n")
        for url, status in subs_results:
            self.output.append(f"{url} [Status: {status}]\n")
    
    def _display_results(self, dirs, subs):
        """Exibe resultados em formato organizado"""
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.GREEN}RESULTADOS DO SCANNING{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
        
        # Coluna de diretórios
        print(f"{Colors.BOLD}{Colors.GREEN}📁 DIRETÓRIOS{Colors.RESET} ({len(dirs)} encontrados)")
        print(f"{Colors.CYAN}{'-'*80}{Colors.RESET}")
        
        if dirs:
            for url, status in dirs:
                status_color = self._get_status_color(status)
                print(f"{status_color}[{status}]{Colors.RESET} {url}")
        else:
            print(f"{Colors.YELLOW}Nenhum diretório encontrado{Colors.RESET}")
        
        print()
        
        # Coluna de subdomínios
        print(f"{Colors.BOLD}{Colors.GREEN}🌐 SUBDOMÍNIOS{Colors.RESET} ({len(subs)} encontrados)")
        print(f"{Colors.CYAN}{'-'*80}{Colors.RESET}")
        
        if subs:
            for url, status in subs:
                status_color = self._get_status_color(status)
                print(f"{status_color}[{status}]{Colors.RESET} {url}")
        else:
            print(f"{Colors.YELLOW}Nenhum subdomínio encontrado{Colors.RESET}")
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
    
    def _get_status_color(self, status):
        """Retorna cor baseada no status HTTP"""
        status_int = int(status)
        if 200 <= status_int < 300:
            return Colors.GREEN
        elif 300 <= status_int < 400:
            return Colors.YELLOW
        elif 400 <= status_int < 500:
            return '\033[94m'  # BLUE
        else:
            return Colors.RESET
    
    def _save_report(self):
        """Salva relatório em Markdown"""
        report_file = os.path.join(self.session_dir, "REPORT.md")
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("# AUTO-FFUF Report\n\n")
            f.write(f"- **Data:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"- **Target:** {self.target}\n")
            f.write(f"- **Wordlist:** {self.wordlist}\n\n")
            
            f.write("## 📊 Resultados\n\n")
            f.writelines(self.output)
            f.write("\n\n")
            
            f.write("## 🛠️ Comandos Utilizados\n\n")
            f.write("```bash\n")
            for cmd in self.commands:
                f.write(f"{cmd}\n")
            f.write("```\n")
    
    def run(self):
        """Execute scan"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}AUTO-FFUF v1.0 - Web Enumeration Tool{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}{'='*80}{Colors.RESET}\n")
        
        self._validate_target()
        self._validate_wordlist()
        
        start_time = time.time()
        self._run_parallel()
        elapsed_time = time.time() - start_time
        
        self._save_report()
        
        print(f"{Colors.BOLD}{Colors.GREEN}✓ Scan concluído em {elapsed_time:.2f}s{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.GREEN}✓ Relatório salvo em: {os.path.join(self.session_dir, 'REPORT.md')}{Colors.RESET}\n")


def main():
    parser = argparse.ArgumentParser(
        description='AUTO-FFUF - Automatizador de FFUF para Enumeração Web',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python3 auto-ffuf.py http://target.com
  python3 auto-ffuf.py target.com -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt
  python3 auto-ffuf.py target.com -o ~/scans/

Saída:
  ✓ Resultados coloridos no terminal
  ✓ Relatório Markdown com comandos utilizados
  ✓ Diretórios e subdomínios encontrados separados
        """
    )
    
    parser.add_argument("target", help="Target URL ou domínio")
    parser.add_argument(
        "-w", "--wordlist",
        help="Caminho para wordlist"
    )
    parser.add_argument(
        "-o", "--output",
        default="web_recon_output",
        help="Diretório de saída"
    )
    
    args = parser.parse_args()
    
    scanner = AutoFFUF(
        target=args.target,
        wordlist=args.wordlist,
        output_dir=args.output
    )
    scanner.run()


if __name__ == "__main__":
    main()
