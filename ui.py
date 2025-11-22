"""
Módulo de interface visual para o Scriptum.
Fornece funções para cores, formatação e elementos visuais no terminal.
"""

import os
import sys


class Colors:
    """Códigos ANSI para cores no terminal."""
    # Cores básicas
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Cores de texto
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    # Cores de fundo
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Cores brilhantes
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'
    
    # Cores personalizadas do Scriptum
    PRIMARY = BRIGHT_CYAN
    SECONDARY = BRIGHT_BLUE
    SUCCESS = BRIGHT_GREEN
    WARNING = BRIGHT_YELLOW
    ERROR = BRIGHT_RED
    INFO = BRIGHT_MAGENTA
    HIGHLIGHT = BRIGHT_WHITE


class UI:
    """Classe para gerenciar a interface visual do terminal."""
    
    @staticmethod
    def clear_screen():
        """Limpa a tela do terminal."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(text, color=Colors.PRIMARY):
        """Imprime um cabeçalho formatado."""
        width = 70
        border = "═" * width
        print(f"\n{Colors.BOLD}{color}{border}{Colors.RESET}")
        centered = text.center(width)
        print(f"{Colors.BOLD}{color}{centered}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}{border}{Colors.RESET}\n")
    
    @staticmethod
    def print_subheader(text, color=Colors.SECONDARY):
        """Imprime um subcabeçalho formatado."""
        width = 70
        border = "─" * width
        print(f"\n{Colors.BOLD}{color}{border}{Colors.RESET}")
        centered = text.center(width)
        print(f"{Colors.BOLD}{color}{centered}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}{border}{Colors.RESET}\n")
    
    @staticmethod
    def print_success(message):
        """Imprime uma mensagem de sucesso."""
        print(f"{Colors.SUCCESS}{Colors.BOLD}✓ {message}{Colors.RESET}")
    
    @staticmethod
    def print_error(message):
        """Imprime uma mensagem de erro."""
        print(f"{Colors.ERROR}{Colors.BOLD}✗ {message}{Colors.RESET}")
    
    @staticmethod
    def print_warning(message):
        """Imprime uma mensagem de aviso."""
        print(f"{Colors.WARNING}{Colors.BOLD}⚠ {message}{Colors.RESET}")
    
    @staticmethod
    def print_info(message):
        """Imprime uma mensagem informativa."""
        print(f"{Colors.INFO}{Colors.BOLD}ℹ {message}{Colors.RESET}")
    
    @staticmethod
    def print_menu_item(number, text, icon="", color=Colors.WHITE):
        """Imprime um item de menu formatado."""
        if icon:
            print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}[{number}]{Colors.RESET} {color}{icon} {text}{Colors.RESET}")
        else:
            print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}[{number}]{Colors.RESET} {color}{text}{Colors.RESET}")
    
    @staticmethod
    def print_separator(char="─", color=Colors.BRIGHT_BLACK):
        """Imprime um separador."""
        print(f"{color}{char * 70}{Colors.RESET}")
    
    @staticmethod
    def print_box(text, color=Colors.PRIMARY):
        """Imprime texto em uma caixa formatada."""
        lines = text.split('\n')
        max_width = max(len(line) for line in lines) + 4
        border = "═" * max_width
        
        print(f"{Colors.BOLD}{color}╔{border}╗{Colors.RESET}")
        for line in lines:
            padding = max_width - len(line) - 2
            print(f"{Colors.BOLD}{color}║{Colors.RESET} {line}{' ' * padding} {Colors.BOLD}{color}║{Colors.RESET}")
        print(f"{Colors.BOLD}{color}╚{border}╝{Colors.RESET}")
    
    @staticmethod
    def print_table_header(headers, widths):
        """Imprime o cabeçalho de uma tabela."""
        header_line = ""
        separator_line = ""
        
        for i, header in enumerate(headers):
            header_line += f"{Colors.BOLD}{Colors.BRIGHT_WHITE}{header:<{widths[i]}}{Colors.RESET} │ "
            separator_line += "─" * widths[i] + "─┼─"
        
        print(f"{Colors.BRIGHT_CYAN}{Colors.BOLD}┌─{separator_line[:-3]}─┐{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}{Colors.BOLD}│ {header_line[:-2]} │{Colors.RESET}")
        print(f"{Colors.BRIGHT_CYAN}{Colors.BOLD}├─{separator_line[:-3]}─┤{Colors.RESET}")
    
    @staticmethod
    def _strip_ansi(text):
        """Remove códigos ANSI de uma string para calcular o comprimento real."""
        import re
        ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
        return ansi_escape.sub('', str(text))
    
    @staticmethod
    def print_table_row(data, widths, color=Colors.WHITE):
        """Imprime uma linha de tabela."""
        row_parts = []
        for i, item in enumerate(data):
            item_str = str(item)
            has_color = '\033[' in item_str
            
            if has_color:
                # Se já tem cor, usa como está mas ajusta padding
                real_length = len(UI._strip_ansi(item_str))
                if real_length > widths[i]:
                    # Trunca mantendo cores (simplificado)
                    display_text = item_str
                    while len(UI._strip_ansi(display_text)) > widths[i]:
                        # Remove último caractere visível
                        if display_text.endswith(Colors.RESET):
                            display_text = display_text[:-len(Colors.RESET)]
                        else:
                            display_text = display_text[:-1]
                    if not display_text.endswith(Colors.RESET):
                        display_text += Colors.RESET
                else:
                    display_text = item_str
                # Padding baseado no comprimento real
                padding = widths[i] - real_length
                row_parts.append(f"{display_text}{' ' * padding}")
            else:
                # Sem cor, aplica cor padrão
                display_text = item_str[:widths[i]] if len(item_str) > widths[i] else item_str
                row_parts.append(f"{color}{display_text:<{widths[i]}}{Colors.RESET}")
        
        row_line = " │ ".join(row_parts)
        print(f"{Colors.BRIGHT_CYAN}{Colors.BOLD}│ {row_line} │{Colors.RESET}")
    
    @staticmethod
    def print_table_footer():
        """Imprime o rodapé de uma tabela."""
        print(f"{Colors.BRIGHT_CYAN}{Colors.BOLD}└─{'─' * 68}─┘{Colors.RESET}")
    
    @staticmethod
    def input_colored(prompt, color=Colors.BRIGHT_CYAN):
        """Solicita entrada do usuário com prompt colorido."""
        return input(f"{color}{Colors.BOLD}{prompt}{Colors.RESET}")
    
    @staticmethod
    def print_stat_card(label, value, icon="", color=Colors.PRIMARY):
        """Imprime um cartão de estatística."""
        if icon:
            print(f"{Colors.BOLD}{color}┌─ {icon} {label}{Colors.RESET}")
        else:
            print(f"{Colors.BOLD}{color}┌─ {label}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}│  {Colors.BRIGHT_WHITE}{value}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}└─{Colors.RESET}")
    
    @staticmethod
    def print_book_info(livro, color=Colors.PRIMARY):
        """Imprime informações de um livro formatadas."""
        print(f"\n{Colors.BOLD}{color}╔═══════════════════════════════════════════════════════════╗{Colors.RESET}")
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.BRIGHT_WHITE}{Colors.BOLD}📖 INFORMAÇÕES DO LIVRO{Colors.RESET}")
        print(f"{Colors.BOLD}{color}╠═══════════════════════════════════════════════════════════╣{Colors.RESET}")
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.WHITE}ID:{Colors.RESET}     {Colors.BRIGHT_WHITE}{livro['id']}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.WHITE}Título:{Colors.RESET} {Colors.BRIGHT_WHITE}{livro['titulo']}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.WHITE}Autor:{Colors.RESET}  {Colors.BRIGHT_WHITE}{livro['autor']}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.WHITE}Gênero:{Colors.RESET} {Colors.BRIGHT_WHITE}{livro['genero']}{Colors.RESET}")
        
        status_color = Colors.SUCCESS if livro['status'] == 'Disponível' else Colors.WARNING
        status_icon = "✅" if livro['status'] == 'Disponível' else "📤"
        print(f"{Colors.BOLD}{color}║{Colors.RESET} {Colors.WHITE}Status:{Colors.RESET} {status_color}{status_icon} {livro['status']}{Colors.RESET}")
        print(f"{Colors.BOLD}{color}╚═══════════════════════════════════════════════════════════╝{Colors.RESET}\n")
    
    @staticmethod
    def print_welcome():
        """Imprime a mensagem de boas-vindas."""
        UI.clear_screen()
        print(f"\n{Colors.BOLD}{Colors.BRIGHT_CYAN}")
        print("  ╔═══════════════════════════════════════════════════════════╗")
        print("  ║                                                           ║")
        print("  ║          ███████╗ ██████╗██████╗ ██╗██████╗ ████████╗    ║")
        print("  ║          ██╔════╝██╔════╝██╔══██╗██║██╔══██╗╚══██╔══╝    ║")
        print("  ║          ███████╗██║     ██████╔╝██║██████╔╝   ██║       ║")
        print("  ║          ╚════██║██║     ██╔══██╗██║██╔══██╗   ██║       ║")
        print("  ║          ███████║╚██████╗██║  ██║██║██████╔╝   ██║       ║")
        print("  ║          ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝╚═════╝    ╚═╝       ║")
        print("  ║                                                           ║")
        print("  ║     Sistema de Gerenciamento de Acervo de Livros         ║")
        print("  ║                                                           ║")
        print("  ╚═══════════════════════════════════════════════════════════╝")
        print(f"{Colors.RESET}")
        print(f"{Colors.BRIGHT_WHITE}{Colors.BOLD}  Bem-vindo ao Scriptum!{Colors.RESET}")
        print(f"{Colors.DIM}  Organize e gerencie seu acervo de forma prática e eficiente.{Colors.RESET}\n")

