#!/usr/bin/env python3
"""
auto-ffuf.py - Automatizador de FFUFpara Enumeração Web
Executa ffuf em paralelo para diretórios e subdomínios
"""

import argparse
import subprocess
import sys
import os
import time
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
        
        print(f"{Colors.GREEN}[+] Target validado: {self.target}{Colors.RESET}")
    
    def _validate_wordlist(self):
        """Verifica se a wordlist existe"""
        if not os.path.exists(self.wordlist):
            print(f"{Colors.YELLOW}[!] Wordlist não encontrada: {self.wordlist}{Colors.RESET}")
            alternatives = [
                "/usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt",
                "/usr/share/wordlists/dirbuster/directory-list-2.3-medium.txt",
            ]
            
            for alt in alternatives:
                if os.path.exists(alt):
                    self.wordlist = alt
                    print(f"{Colors.GREEN}[+] Usando: {alt}{Colors.RESET}")
                    return
            
            print(f"{Colors.YELLOW}[!] Nenhuma wordlist padrão encontrada{Colors.RESET}")
        else:
            print(f"{Colors.GREEN}[+] Wordlist validada{Colors.RESET}")
    
    def _run_ffuf(self, url_pattern, description):
        """Executa ffuf e exibe saída em tempo real"""
        command = f"ffuf -u '{url_pattern}' -w {self.wordlist} -mc 200,301,302,401,403"
        
        print(f"\n{Colors.CYAN}[*] {description}{Colors.RESET}")
        print(f"{Colors.YELLOW}$ {command}{Colors.RESET}\n")
        
        self.commands.append(command)
        
        try:
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1
            )
            
            output = ""
            for line in process.stdout:
                print(f"{Colors.GREEN}{line.rstrip()}{Colors.RESET}")
                self.output.append(line)
                output += line
            
            process.wait()
            return output
            
        except Exception as e:
            print(f"{Colors.YELLOW}[!] Erro: {e}{Colors.RESET}")
            return ""
    
    def _run_parallel(self):
        """Executa ffuf em paralelo para diretórios e subdomínios"""
        domain = urlparse(self.target).netloc
        
        with ThreadPoolExecutor(max_workers=2) as executor:
            # Enumerar diretórios
            future_dirs = executor.submit(
                self._run_ffuf,
                f"{self.target}/FUZZ",
                "Enumerando diretórios..."
            )
            
            # Enumerar subdomínios
            future_subs = executor.submit(
                self._run_ffuf,
                f"http://FUZZ.{domain}",
                "Enumerando subdomínios..."
            )
            
            future_dirs.result()
            future_subs.result()
    
    def _save_report(self):
        """Salva relatório em Markdown"""
        report_file = os.path.join(self.session_dir, "REPORT.md")
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("# AUTO-FFUF Report\n\n")
            f.write(f"- **Data:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"- **Target:** {self.target}\n")
            f.write(f"- **Wordlist:** {self.wordlist}\n\n")
            
            f.write("## Output\n\n")
            f.write("```\n")
            f.writelines(self.output)
            f.write("```\n\n")
            
            f.write("## Comandos Utilizados\n\n")
            f.write("```bash\n")
            for cmd in self.commands:
                f.write(f"{cmd}\n")
            f.write("```\n")
        
        print(f"\n{Colors.GREEN}[+] Relatório salvo: {report_file}{Colors.RESET}")
    
    def run(self):
        """Execute scan"""
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
        print(f"{Colors.BOLD}{Colors.CYAN}AUTO-FFUF v1.0{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")
        
        self._validate_target()
        self._validate_wordlist()
        
        start_time = time.time()
        self._run_parallel()
        elapsed_time = time.time() - start_time
        
        self._save_report()
        
        print(f"\n{Colors.GREEN}[+] Scan concluído em {elapsed_time:.2f}s{Colors.RESET}")


def main():
    parser = argparse.ArgumentParser(
        description='AUTO-FFUF - Automatizador de FFUFpara Enumeração Web'
    )
    
    parser.add_argument("target", help="Target URL ou domínio")
    parser.add_argument(
        "-w", "--wordlist",
        help="Caminho para wordlist (padrão: /usr/share/wordlists/common.txt)"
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
