"""
Scriptum - Sistema de Gerenciamento de Acervo de Livros
Projeto desenvolvido para auxiliar funcionários de livrarias a organizar e gerenciar
seu inventário de forma prática e eficiente.
"""

from database import Database
from ui import UI, Colors


class Scriptum:
    """Classe principal do sistema Scriptum."""
    
    def __init__(self):
        """Inicializa o sistema e o banco de dados."""
        self.db = Database()
    
    def cadastrar_livro(self):
        """Função 1: Solicita dados do livro e grava no repositório."""
        UI.clear_screen()
        UI.print_header(" 📚 CADASTRAR NOVO LIVRO", Colors.PRIMARY)
        
        titulo = UI.input_colored(" 📖 Título do livro: ", Colors.BRIGHT_CYAN).strip()
        if not titulo:
            UI.print_error("O título é obrigatório!")
            return
        
        autor = UI.input_colored("✍️  Autor do livro: ", Colors.BRIGHT_CYAN).strip()
        if not autor:
            UI.print_error("O autor é obrigatório!")
            return
        
        genero = UI.input_colored("📑 Gênero do livro: ", Colors.BRIGHT_CYAN).strip()
        if not genero:
            UI.print_error("O gênero é obrigatório!")
            return
        
        print(f"\n{Colors.BOLD}{Colors.WHITE}Status do livro:{Colors.RESET}")
        UI.print_menu_item("1", "Disponível", "✅", Colors.SUCCESS)
        UI.print_menu_item("2", "Emprestado", "📤", Colors.WARNING)
        
        status_opcao = UI.input_colored("\nEscolha uma opção (1 ou 2): ", Colors.BRIGHT_CYAN).strip()
        
        if status_opcao == "1":
            status = "Disponível"
        elif status_opcao == "2":
            status = "Emprestado"
        else:
            UI.print_warning("Opção inválida! O livro será cadastrado como 'Disponível'.")
            status = "Disponível"
        
        print()
        if self.db.insert_book(titulo, autor, genero, status):
            UI.print_success(f"Livro '{titulo}' cadastrado com sucesso!")
        else:
            UI.print_error("Erro ao cadastrar o livro. Tente novamente.")
    
    def consultar_livros(self):
        """Função 2: Exibe todos os livros cadastrados, permitindo filtros."""
        UI.clear_screen()
        UI.print_header("🔍 CONSULTAR LIVROS", Colors.SECONDARY)
        
        print(f"{Colors.BOLD}{Colors.WHITE}Opções de consulta:{Colors.RESET}\n")
        UI.print_menu_item("1", "Todos os livros", "📚", Colors.PRIMARY)
        UI.print_menu_item("2", "Filtrar por autor", "✍️", Colors.INFO)
        UI.print_menu_item("3", "Filtrar por gênero", "📑", Colors.INFO)
        UI.print_menu_item("4", "Filtrar por status", "📊", Colors.INFO)
        
        opcao = UI.input_colored("\nEscolha uma opção: ", Colors.BRIGHT_CYAN).strip()
        
        if opcao == "1":
            livros = self.db.get_all_books()
        elif opcao == "2":
            autor = UI.input_colored("Digite o nome do autor: ", Colors.BRIGHT_CYAN).strip()
            livros = self.db.get_books_by_filter("autor", autor)
        elif opcao == "3":
            genero = UI.input_colored("Digite o gênero: ", Colors.BRIGHT_CYAN).strip()
            livros = self.db.get_books_by_filter("genero", genero)
        elif opcao == "4":
            print(f"\n{Colors.BOLD}{Colors.WHITE}Status:{Colors.RESET}")
            UI.print_menu_item("1", "Disponível", "✅", Colors.SUCCESS)
            UI.print_menu_item("2", "Emprestado", "📤", Colors.WARNING)
            status_opcao = UI.input_colored("Escolha uma opção (1 ou 2): ", Colors.BRIGHT_CYAN).strip()
            status = "Disponível" if status_opcao == "1" else "Emprestado"
            livros = self.db.get_books_by_filter("status", status)
        else:
            UI.print_warning("Opção inválida! Exibindo todos os livros.")
            livros = self.db.get_all_books()
        
        print()
        if livros:
            headers = ["ID", "Título", "Autor", "Gênero", "Status"]
            widths = [5, 30, 25, 20, 15]
            
            UI.print_table_header(headers, widths)
            
            for livro in livros:
                status_color = Colors.SUCCESS if livro['status'] == 'Disponível' else Colors.WARNING
                status_text = f"{status_color}{livro['status']}{Colors.RESET}"
                
                data = [
                    str(livro['id']),
                    livro['titulo'][:29] if len(livro['titulo']) > 29 else livro['titulo'],
                    livro['autor'][:24] if len(livro['autor']) > 24 else livro['autor'],
                    livro['genero'][:19] if len(livro['genero']) > 19 else livro['genero'],
                    status_text
                ]
                UI.print_table_row(data, widths)
            
            UI.print_table_footer()
            print(f"\n{Colors.BOLD}{Colors.SUCCESS}Total de livros encontrados: {Colors.BRIGHT_WHITE}{len(livros)}{Colors.RESET}")
        else:
            UI.print_warning("Nenhum livro encontrado.")
    
    def atualizar_livro(self):
        """Função 3: Permite alterar informações de um livro específico."""
        UI.clear_screen()
        UI.print_header("✏️   ATUALIZAR DADOS DO LIVRO", Colors.WARNING)
        
        try:
            book_id = int(UI.input_colored("Digite o ID do livro que deseja atualizar: ", Colors.BRIGHT_CYAN).strip())
        except ValueError:
            UI.print_error("ID inválido!")
            return
        
        livro = self.db.get_book_by_id(book_id)
        if not livro:
            UI.print_error(f"Livro com ID {book_id} não encontrado!")
            return
        
        UI.print_book_info(livro)
        
        print(f"{Colors.BOLD}{Colors.WHITE}Digite os novos dados (pressione Enter para manter o valor atual):{Colors.RESET}\n")
        
        novo_titulo = UI.input_colored(f"Novo título [{livro['titulo']}]: ", Colors.BRIGHT_CYAN).strip()
        novo_autor = UI.input_colored(f"Novo autor [{livro['autor']}]: ", Colors.BRIGHT_CYAN).strip()
        novo_genero = UI.input_colored(f"Novo gênero [{livro['genero']}]: ", Colors.BRIGHT_CYAN).strip()
        
        print(f"\n{Colors.BOLD}{Colors.WHITE}Novo status:{Colors.RESET}")
        UI.print_menu_item("1", "Disponível", "✅", Colors.SUCCESS)
        UI.print_menu_item("2", "Emprestado", "📤", Colors.WARNING)
        print(f"{Colors.DIM}Atual: {livro['status']}{Colors.RESET}")
        novo_status_opcao = UI.input_colored("Escolha uma opção (1 ou 2, ou Enter para manter): ", Colors.BRIGHT_CYAN).strip()
        
        novo_status = None
        if novo_status_opcao == "1":
            novo_status = "Disponível"
        elif novo_status_opcao == "2":
            novo_status = "Emprestado"
        
        # Prepara os valores para atualização
        titulo_update = novo_titulo if novo_titulo else None
        autor_update = novo_autor if novo_autor else None
        genero_update = novo_genero if novo_genero else None
        
        print()
        if self.db.update_book(book_id, titulo_update, autor_update, genero_update, novo_status):
            UI.print_success("Livro atualizado com sucesso!")
        else:
            UI.print_error("Erro ao atualizar o livro. Tente novamente.")
    
    def excluir_livro(self):
        """Função 4: Remove um livro do acervo do sistema."""
        UI.clear_screen()
        UI.print_header("🗑️  EXCLUIR LIVRO", Colors.ERROR)
        
        try:
            book_id = int(UI.input_colored("Digite o ID do livro que deseja excluir: ", Colors.BRIGHT_CYAN).strip())
        except ValueError:
            UI.print_error("ID inválido!")
            return
        
        livro = self.db.get_book_by_id(book_id)
        if not livro:
            UI.print_error(f"Livro com ID {book_id} não encontrado!")
            return
        
        UI.print_book_info(livro)
        
        confirmacao = UI.input_colored(f"{Colors.WARNING}{Colors.BOLD}Tem certeza que deseja excluir este livro? (s/n): {Colors.RESET}", Colors.ERROR).strip().lower()
        
        if confirmacao == "s":
            print()
            if self.db.delete_book(book_id):
                UI.print_success(f"Livro '{livro['titulo']}' excluído com sucesso!")
            else:
                UI.print_error("Erro ao excluir o livro. Tente novamente.")
        else:
            UI.print_info("Operação cancelada.")
    
    def gerar_relatorios(self):
        """Função 5: Exibe estatísticas do acervo."""
        UI.clear_screen()
        UI.print_header("📊 GERAR RELATÓRIOS", Colors.INFO)
        
        stats = self.db.get_statistics()
        if stats is None:
            UI.print_error("Erro ao gerar relatórios. Tente novamente.")
            return
        
        print(f"\n{Colors.BOLD}{Colors.BRIGHT_WHITE}ESTATÍSTICAS DO ACERVO{Colors.RESET}\n")
        
        # Cartões de estatísticas
        UI.print_stat_card("Total de livros cadastrados", f"{stats['total']}", "📚", Colors.PRIMARY)
        print()
        UI.print_stat_card("Livros disponíveis", f"{stats['disponiveis']}", "✅", Colors.SUCCESS)
        print()
        UI.print_stat_card("Livros emprestados", f"{stats['emprestados']}", "📤", Colors.WARNING)
        
        print(f"\n{Colors.BOLD}{Colors.BRIGHT_WHITE}LIVROS POR GÊNERO{Colors.RESET}\n")
        
        if stats['por_genero']:
            headers = ["Gênero", "Quantidade"]
            widths = [50, 15]
            
            UI.print_table_header(headers, widths)
            
            for item in stats['por_genero']:
                data = [item['genero'], str(item['quantidade'])]
                UI.print_table_row(data, widths)
            
            UI.print_table_footer()
        else:
            UI.print_warning("Nenhum livro cadastrado por gênero.")
        
        print()
    
    def exibir_menu(self):
        """Exibe o menu principal do sistema."""
        UI.clear_screen()
        UI.print_header("SCRIPTUM - Sistema de Gerenciamento de Acervo", Colors.PRIMARY)
        
        print(f"{Colors.BOLD}{Colors.WHITE}Menu Principal:{Colors.RESET}\n")
        UI.print_menu_item("1", "Cadastrar livro", "📚", Colors.PRIMARY)
        UI.print_menu_item("2", "Consultar livros", "🔍", Colors.SECONDARY)
        UI.print_menu_item("3", "Atualizar dados do livro", "✏️", Colors.WARNING)
        UI.print_menu_item("4", "Excluir livro", "🗑️", Colors.ERROR)
        UI.print_menu_item("5", "Gerar relatórios", "📊", Colors.INFO)
        UI.print_menu_item("0", "Sair", "👋", Colors.BRIGHT_BLACK)
        
        print()
        UI.print_separator("═", Colors.BRIGHT_BLACK)
    
    def executar(self):
        """Loop principal do sistema."""
        UI.print_welcome()
        
        while True:
            self.exibir_menu()
            opcao = UI.input_colored("Escolha uma opção: ", Colors.BRIGHT_CYAN).strip()
            
            if opcao == "1":
                self.cadastrar_livro()
            elif opcao == "2":
                self.consultar_livros()
            elif opcao == "3":
                self.atualizar_livro()
            elif opcao == "4":
                self.excluir_livro()
            elif opcao == "5":
                self.gerar_relatorios()
            elif opcao == "0":
                UI.clear_screen()
                print(f"\n{Colors.BOLD}{Colors.PRIMARY}")
                print("  ╔═══════════════════════════════════════════════════════════╗")
                print("  ║                                                           ║")
                print("  ║              Obrigado por usar o Scriptum!                ║")
                print("  ║                      Até logo! 👋                         ║")
                print("  ║                                                           ║")
                print("  ╚═══════════════════════════════════════════════════════════╝")
                print(f"{Colors.RESET}\n")
                break
            else:
                UI.print_error("Opção inválida! Tente novamente.")
            
            input(f"\n{Colors.DIM}Pressione Enter para continuar...{Colors.RESET}")


if __name__ == "__main__":
    sistema = Scriptum()
    sistema.executar()



