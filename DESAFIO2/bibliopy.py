"""BiblioPy — gerenciamento de biblioteca em memória (Python 3.10+)."""


def ler_texto(campo):
    while True:
        valor = input(f"{campo}: ").strip()
        if valor:
            return valor
        print("Preencha este campo.")


def ler_positivo(campo):
    while True:
        try:
            valor = int(input(f"{campo}: "))
            if valor > 0:
                return valor
        except ValueError:
            pass
        print("Informe um número inteiro maior que zero.")


def buscar(registros, codigo):
    for registro in registros:
        if registro["codigo"] == codigo:
            return registro
    return None


def cadastrar_livro(livros):
    codigo = ler_texto("Código do livro")
    if buscar(livros, codigo):
        print("Já existe um livro com esse código.")
        return
    titulo = ler_texto("Título")
    autor = ler_texto("Autor")
    categoria = ler_texto("Categoria")
    total = ler_positivo("Quantidade de exemplares")
    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "total": total,
        "disponiveis": total,
    }
    livros.append(livro)
    print("Livro cadastrado.")


def cadastrar_usuario(usuarios):
    codigo = ler_texto("Código do usuário")
    if buscar(usuarios, codigo):
        print("Já existe um usuário com esse código.")
        return
    nome = ler_texto("Nome completo")
    while True:
        tipo = ler_texto("Tipo (estudante, professor ou funcionário)").lower()
        if tipo in ("estudante", "professor", "funcionário", "funcionario"):
            break
        print("Tipo inválido.")
    if tipo == "funcionario":
        tipo = "funcionário"
    setor = ler_texto("Curso ou setor")
    usuario = {"codigo": codigo, "nome": nome, "tipo": tipo, "setor": setor}
    usuarios.append(usuario)
    print("Usuário cadastrado.")


def exibir_livro(livro):
    print(f"[{livro['codigo']}] {livro['titulo']} | Autor: {livro['autor']} | "
          f"Categoria: {livro['categoria']} | Total: {livro['total']} | "
          f"Disponíveis: {livro['disponiveis']}")


def listar_livros(livros):
    if not livros:
        print("Nenhum livro cadastrado.")
    for livro in livros:
        exibir_livro(livro)


def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    for usuario in usuarios:
        print(f"[{usuario['codigo']}] {usuario['nome']} | Tipo: {usuario['tipo']} | "
              f"Curso ou setor: {usuario['setor']}")


def realizar_emprestimo(livros, usuarios, emprestimos):
    codigo_usuario = ler_texto("Código do usuário")
    usuario = buscar(usuarios, codigo_usuario)
    if usuario is None:
        print("Usuário não encontrado.")
        return
    codigo_livro = ler_texto("Código do livro")
    livro = buscar(livros, codigo_livro)
    if livro is None:
        print("Livro não encontrado.")
        return
    if livro["disponiveis"] == 0:
        print("Nenhum exemplar disponível.")
        return
    dias = ler_positivo("Dias de empréstimo")
    emprestimo = {
        "usuario": codigo_usuario,
        "livro": codigo_livro,
        "dias": dias,
        "ativo": True,
    }
    emprestimos.append(emprestimo)
    livro["disponiveis"] -= 1
    print("Empréstimo registrado.")


def realizar_devolucao(livros, emprestimos):
    codigo_usuario = ler_texto("Código do usuário")
    codigo_livro = ler_texto("Código do livro")
    for emprestimo in emprestimos:
        if (
            emprestimo["ativo"]
            and emprestimo["usuario"] == codigo_usuario
            and emprestimo["livro"] == codigo_livro
        ):
            emprestimo["ativo"] = False
            livro = buscar(livros, codigo_livro)
            livro["disponiveis"] += 1
            print("Devolução registrada.")
            return
    print("Nenhum empréstimo ativo para esse usuário e livro.")


def consultar_livro(livros):
    livro = buscar(livros, ler_texto("Código do livro"))
    if livro is None:
        print("Livro não encontrado.")
    else:
        exibir_livro(livro)
        print("Exemplares emprestados:", livro["total"] - livro["disponiveis"])


def resumo_biblioteca(livros, usuarios, emprestimos):
    ativos = 0
    for emprestimo in emprestimos:
        if emprestimo["ativo"]:
            ativos += 1

    disponiveis = 0
    emprestados = 0
    for livro in livros:
        disponiveis += livro["disponiveis"]
        emprestados += livro["total"] - livro["disponiveis"]

    print("Livros cadastrados:", len(livros))
    print("Usuários cadastrados:", len(usuarios))
    print("Empréstimos ativos:", ativos)
    print("Exemplares disponíveis:", disponiveis)
    print("Exemplares emprestados:", emprestados)


def exibir_menu():
    print("""
BIBLIOPY | MENU PRINCIPAL
1 - Cadastrar livro
2 - Cadastrar usuário
3 - Listar livros
4 - Listar usuários
5 - Realizar empréstimo
6 - Realizar devolução
7 - Consultar situação de um livro
8 - Consultar resumo da biblioteca
0 - Encerrar aplicação""")


def main():
    livros = []
    usuarios = []
    emprestimos = []
    while True:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()
        match opcao:
            case "1":
                cadastrar_livro(livros)
            case "2":
                cadastrar_usuario(usuarios)
            case "3":
                listar_livros(livros)
            case "4":
                listar_usuarios(usuarios)
            case "5":
                realizar_emprestimo(livros, usuarios, emprestimos)
            case "6":
                realizar_devolucao(livros, emprestimos)
            case "7":
                consultar_livro(livros)
            case "8":
                resumo_biblioteca(livros, usuarios, emprestimos)
            case "0":
                print("BiblioPy encerrado.")
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
