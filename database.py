"""
Módulo de gerenciamento do banco de dados SQLite para o Scriptum.
Responsável pela criação do banco de dados e operações CRUD.
"""

import sqlite3
import os


class Database:
    """Classe para gerenciar conexões e operações no banco de dados SQLite."""
    
    def __init__(self, db_name="scriptum.db"):
        """Inicializa a conexão com o banco de dados."""
        self.db_name = db_name
        self.conn = None
        self.create_database()
    
    def connect(self):
        """Estabelece conexão com o banco de dados."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.conn.row_factory = sqlite3.Row  # Permite acesso por nome de coluna
            return self.conn
        except sqlite3.Error as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None
    
    def create_database(self):
        """Cria a tabela de livros se ela não existir."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS livros (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        titulo TEXT NOT NULL,
                        autor TEXT NOT NULL,
                        genero TEXT NOT NULL,
                        status TEXT NOT NULL CHECK(status IN ('Disponível', 'Emprestado'))
                    )
                """)
                conn.commit()
            except sqlite3.Error as e:
                print(f"Erro ao criar tabela: {e}")
            finally:
                conn.close()
    
    def insert_book(self, titulo, autor, genero, status):
        """Insere um novo livro no banco de dados."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO livros (titulo, autor, genero, status)
                    VALUES (?, ?, ?, ?)
                """, (titulo, autor, genero, status))
                conn.commit()
                return True
            except sqlite3.Error as e:
                print(f"Erro ao inserir livro: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def get_all_books(self):
        """Retorna todos os livros cadastrados."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM livros ORDER BY titulo")
                return cursor.fetchall()
            except sqlite3.Error as e:
                print(f"Erro ao consultar livros: {e}")
                return []
            finally:
                conn.close()
        return []
    
    def get_books_by_filter(self, filter_type, filter_value):
        """Retorna livros filtrados por autor, gênero ou status."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                if filter_type == "autor":
                    cursor.execute("SELECT * FROM livros WHERE autor LIKE ? ORDER BY titulo", 
                                 (f"%{filter_value}%",))
                elif filter_type == "genero":
                    cursor.execute("SELECT * FROM livros WHERE genero LIKE ? ORDER BY titulo", 
                                 (f"%{filter_value}%",))
                elif filter_type == "status":
                    cursor.execute("SELECT * FROM livros WHERE status = ? ORDER BY titulo", 
                                 (filter_value,))
                return cursor.fetchall()
            except sqlite3.Error as e:
                print(f"Erro ao filtrar livros: {e}")
                return []
            finally:
                conn.close()
        return []
    
    def get_book_by_id(self, book_id):
        """Retorna um livro específico pelo ID."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM livros WHERE id = ?", (book_id,))
                return cursor.fetchone()
            except sqlite3.Error as e:
                print(f"Erro ao consultar livro: {e}")
                return None
            finally:
                conn.close()
        return None
    
    def update_book(self, book_id, titulo=None, autor=None, genero=None, status=None):
        """Atualiza os dados de um livro."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                updates = []
                values = []
                
                if titulo is not None:
                    updates.append("titulo = ?")
                    values.append(titulo)
                if autor is not None:
                    updates.append("autor = ?")
                    values.append(autor)
                if genero is not None:
                    updates.append("genero = ?")
                    values.append(genero)
                if status is not None:
                    updates.append("status = ?")
                    values.append(status)
                
                if updates:
                    values.append(book_id)
                    query = f"UPDATE livros SET {', '.join(updates)} WHERE id = ?"
                    cursor.execute(query, values)
                    conn.commit()
                    return True
            except sqlite3.Error as e:
                print(f"Erro ao atualizar livro: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def delete_book(self, book_id):
        """Remove um livro do banco de dados."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM livros WHERE id = ?", (book_id,))
                conn.commit()
                return cursor.rowcount > 0
            except sqlite3.Error as e:
                print(f"Erro ao excluir livro: {e}")
                return False
            finally:
                conn.close()
        return False
    
    def get_statistics(self):
        """Retorna estatísticas do acervo."""
        conn = self.connect()
        if conn:
            try:
                cursor = conn.cursor()
                
                # Total de livros
                cursor.execute("SELECT COUNT(*) as total FROM livros")
                total = cursor.fetchone()['total']
                
                # Livros disponíveis
                cursor.execute("SELECT COUNT(*) as disponiveis FROM livros WHERE status = 'Disponível'")
                disponiveis = cursor.fetchone()['disponiveis']
                
                # Livros emprestados
                cursor.execute("SELECT COUNT(*) as emprestados FROM livros WHERE status = 'Emprestado'")
                emprestados = cursor.fetchone()['emprestados']
                
                # Livros por gênero
                cursor.execute("""
                    SELECT genero, COUNT(*) as quantidade 
                    FROM livros 
                    GROUP BY genero 
                    ORDER BY quantidade DESC
                """)
                por_genero = cursor.fetchall()
                
                return {
                    'total': total,
                    'disponiveis': disponiveis,
                    'emprestados': emprestados,
                    'por_genero': por_genero
                }
            except sqlite3.Error as e:
                print(f"Erro ao gerar estatísticas: {e}")
                return None
            finally:
                conn.close()
        return None

