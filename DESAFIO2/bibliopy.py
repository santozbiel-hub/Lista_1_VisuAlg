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


def cadastrar_livro(livros, excluidos=()):
    codigo = ler_texto("Código do livro")
    if buscar(livros, codigo) or buscar(excluidos, codigo):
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


def cadastrar_usuario(usuarios, excluidos=()):
    codigo = ler_texto("Código do usuário")
    if buscar(usuarios, codigo) or buscar(excluidos, codigo):
        print("Já existe um usuário com esse código.")
        return
    nome = ler_texto("Nome completo")
    tipo = ler_tipo()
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


def consultar_livro(livros, busca=buscar):
    livro = busca(livros, ler_texto("Código do livro"))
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


def ler_tipo():
    """Lê e normaliza o tipo usado tanto no cadastro quanto na alteração."""
    while True:
        tipo = ler_texto("Tipo (estudante, professor ou funcionário)").lower()
        if tipo == "funcionario":
            tipo = "funcionário"
        if tipo in ("estudante", "professor", "funcionário"):
            return tipo
        print("Tipo inválido.")


def alterar_livro(livros):
    livro = buscar(livros, ler_texto("Código do livro"))
    if livro is None:
        print("Livro não encontrado.")
        return
    campo = ler_texto("Alterar título, autor, categoria ou total").lower()
    if campo in ("titulo", "título", "autor", "categoria"):
        livro[campo.replace("í", "i")] = ler_texto("Novo valor")
    elif campo == "total":
        emprestados = livro["total"] - livro["disponiveis"]
        total = ler_positivo("Novo total")
        if total < emprestados:
            print("O total não pode ser menor que os exemplares emprestados.")
            return
        livro["total"] = total
        livro["disponiveis"] = total - emprestados
    else:
        print("Campo inválido.")
        return
    print("Livro atualizado.")


def alterar_usuario(usuarios):
    usuario = buscar(usuarios, ler_texto("Código do usuário"))
    if usuario is None:
        print("Usuário não encontrado.")
        return
    campo = ler_texto("Alterar nome, tipo ou setor").lower()
    if campo == "tipo":
        usuario[campo] = ler_tipo()
    elif campo in ("nome", "setor"):
        usuario[campo] = ler_texto("Novo valor")
    else:
        print("Campo inválido.")
        return
    print("Usuário atualizado.")


def excluir(registros, historico, emprestimos, chave):
    """Retira o cadastro. Preserva sua identificação se houve movimentação."""
    codigo = ler_texto("Código para exclusão")
    registro = buscar(registros, codigo)
    if registro is None:
        print("Cadastro não encontrado.")
        return
    movimentos = [e for e in emprestimos if e[chave] == codigo]
    if any(e["ativo"] for e in movimentos):
        print("Exclusão bloqueada: existe empréstimo ativo.")
        return
    if input("Confirmar exclusão (s/n)? ").strip().lower() != "s":
        print("Exclusão cancelada.")
        return
    registros.remove(registro)
    if movimentos:
        historico.append(registro)
    print("Cadastro excluído.")


def buscar_livro_recursivo(livros, codigo, indice=0):
    """Procura a partir de indice. Ao esgotar a lista, retorna None."""
    if indice >= len(livros):
        return None
    if livros[indice]["codigo"] == codigo:
        return livros[indice]
    return buscar_livro_recursivo(livros, codigo, indice + 1)


def somar_emprestimos_recursivo(quantidades):
    """Divide a lista ao meio e soma os subtotais até restar um valor."""
    if not quantidades:
        return 0
    if len(quantidades) == 1:
        return quantidades[0]
    meio = len(quantidades) // 2
    return (somar_emprestimos_recursivo(quantidades[:meio])
            + somar_emprestimos_recursivo(quantidades[meio:]))


def matriz_movimentacao(usuarios, livros, emprestimos):
    """Devolve linhas por usuário e colunas por livro, na ordem das listas."""
    linhas = {u["codigo"]: i for i, u in enumerate(usuarios)}
    colunas = {l["codigo"]: i for i, l in enumerate(livros)}
    matriz = [[0 for livro in livros] for usuario in usuarios]
    for e in emprestimos:
        matriz[linhas[e["usuario"]]][colunas[e["livro"]]] += 1
    return matriz


def exibir_matriz(usuarios, livros, matriz):
    tabela = [["Usuário / Livro", *[l["codigo"] for l in livros], "Total"]]
    totais = [0] * len(livros)
    for usuario, linha in zip(usuarios, matriz):
        tabela.append([usuario["codigo"], *linha, sum(linha)])
        for i, quantidade in enumerate(linha):
            totais[i] += quantidade
    tabela.append(["Total", *totais, sum(totais)])
    larguras = [max(len(str(x)) for x in coluna) for coluna in zip(*tabela)]
    for linha in tabela:
        print(" | ".join(str(x).rjust(w) for x, w in zip(linha, larguras)))


def contagens(registros, emprestimos, chave):
    resultado = {registro["codigo"]: 0 for registro in registros}
    for e in emprestimos:
        resultado[e[chave]] += 1
    return resultado


def ordenar_por_uso(registros, quantidades, campo):
    """Cria uma lista ordenada sem alterar a ordem de cadastro."""
    return sorted(registros, key=lambda r: (-quantidades[r["codigo"]], r[campo].casefold()))


def percentual(parte, total):
    return 100 * parte / total if total else 0


def relatorio(opcao, livros, usuarios, emprestimos, livros_excluidos, usuarios_excluidos):
    """Histórico inclui devoluções e cadastros excluídos. Estoque usa o acervo atual."""
    obras = livros + livros_excluidos
    pessoas = usuarios + usuarios_excluidos
    por_livro = contagens(obras, emprestimos, "livro")
    por_usuario = contagens(pessoas, emprestimos, "usuario")
    total = somar_emprestimos_recursivo(list(por_livro.values()))
    ranking = ordenar_por_uso(obras, por_livro, "titulo")
    leitores = ordenar_por_uso(pessoas, por_usuario, "nome")
    exemplares = sum(l["total"] for l in livros)
    livres = sum(l["disponiveis"] for l in livros)
    ativos = sum(1 for e in emprestimos if e["ativo"])
    usados = [l for l in ranking if por_livro[l["codigo"]] > 0]
    if livros_excluidos or usuarios_excluidos:
        print("O histórico inclui cadastros excluídos com movimentação.")
    match opcao:
        case "13":
            exibir_matriz(pessoas, obras, matriz_movimentacao(pessoas, obras, emprestimos))
        case "14":
            print("Empréstimos realizados:", total)
            print(f"Média por usuário (histórico): {total / len(pessoas) if pessoas else 0:.2f}")
            print(f"Média por livro (histórico): {total / len(obras) if obras else 0:.2f}")
            if usados:
                menor = min(usados, key=lambda l: (por_livro[l["codigo"]], l["titulo"].casefold()))
                print("Menos emprestado entre os utilizados:", menor["titulo"])
            print(f"Exemplares disponíveis: {percentual(livres, exemplares):.1f}%")
            print(f"Exemplares emprestados: {percentual(ativos, exemplares):.1f}%")
        case "15":
            print("Posição | Código | Título | Autor | Empréstimos")
            if not ranking:
                print("Nenhum livro cadastrado.")
            for posicao, livro in enumerate(ranking, start=1):
                print(posicao, livro["codigo"], livro["titulo"], livro["autor"],
                      por_livro[livro["codigo"]], sep=" | ")
        case "17":
            print("Total pela soma recursiva:", total)
        case "18":
            print("Livros cadastrados:", len(livros))
            print("Usuários cadastrados:", len(usuarios))
            print("Empréstimos realizados:", total)
            print("Empréstimos ativos:", ativos)
            print("Devoluções realizadas:", total - ativos)
            categorias = {}
            for livro in livros:
                categoria = livro["categoria"]
                categorias[categoria] = categorias.get(categoria, 0) + 1
            for categoria in sorted(categorias, key=str.casefold):
                print(f"{categoria}: {categorias[categoria]} título(s)")
            maior = min(categorias, key=lambda c: (-categorias[c], c.casefold()), default="Sem dados")
            print("Categoria com mais títulos:", maior)
            print(f"Utilização do acervo (exemplares em empréstimo): {percentual(ativos, exemplares):.1f}%")
    if opcao in ("14", "18"):
        if usados:
            print("Livro mais emprestado:", usados[0]["titulo"])
            print("Usuário que mais realizou empréstimos:", leitores[0]["nome"])
        else:
            print("Nenhum empréstimo registrado.")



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
9 - Alterar livro
10 - Alterar usuário
11 - Excluir livro
12 - Excluir usuário
13 - Visualizar matriz de movimentação
14 - Consultar análise estatística
15 - Consultar ranking de livros
16 - Realizar busca recursiva
17 - Consultar soma recursiva de empréstimos
18 - Gerar relatório consolidado
0 - Encerrar aplicação""")


def main():
    livros = []
    usuarios = []
    emprestimos = []
    livros_excluidos = []
    usuarios_excluidos = []
    while True:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()
        match opcao:
            case "1":
                cadastrar_livro(livros, livros_excluidos)
            case "2":
                cadastrar_usuario(usuarios, usuarios_excluidos)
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
            case "9":
                alterar_livro(livros)
            case "10":
                alterar_usuario(usuarios)
            case "11":
                excluir(livros, livros_excluidos, emprestimos, "livro")
            case "12":
                excluir(usuarios, usuarios_excluidos, emprestimos, "usuario")
            case "16":
                consultar_livro(livros, buscar_livro_recursivo)
            case "13" | "14" | "15" | "17" | "18":
                relatorio(opcao, livros, usuarios, emprestimos, livros_excluidos, usuarios_excluidos)
            case "0":
                print("BiblioPy encerrado.")
                break
            case _:
                print("Opção inválida.")


if __name__ == "__main__":
    main()
