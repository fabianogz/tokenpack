import os
import json
import re

EXTENSOES_VALIDAS = [
    ".py", ".js", ".ts", ".jsx", ".tsx",
    ".html", ".css", ".json",
    ".md", ".txt"
]

IGNORAR_PASTAS = ["node_modules", ".git", "dist", "build", "__pycache__", "venv", ".wwebjs_auth"]

TAMANHO_MAX_ARQUIVO = 200_000
TAMANHO_MAX_OUTPUT = 2_000_000


def mostrar_banner():
    print(r"""
 #######  #####            #####    #######  ##   ##   #####
  ##   # ##   ##            ## ##    ##   #  ##   ##  ##   ##
  ##     ##                 ##  ##   ##      ##   ##  ##
  ####   ## ####            ##  ##   ####     ## ##    #####
  ##     ##   ##            ##  ##   ##       ## ##        ##
  ##     ##   ##            ## ##    ##   #    ###    ##   ##
 ####     #####            #####    #######    ###     #####

https://github.com/fabianogz
""")


def remover_comentarios(conteudo, ext):
    try:
        if ext == ".py":
            conteudo = re.sub(r"#.*", "", conteudo)

        elif ext in [".js", ".ts", ".jsx", ".tsx", ".css"]:
            conteudo = re.sub(r"//.*", "", conteudo)
            conteudo = re.sub(r"/\*[\s\S]*?\*/", "", conteudo)

        elif ext == ".html":
            conteudo = re.sub(r"<!--[\s\S]*?-->", "", conteudo)

        elif ext == ".json":
            conteudo = re.sub(r"//.*", "", conteudo)

        elif ext in [".md", ".txt"]:
            conteudo = re.sub(r"<!--[\s\S]*?-->", "", conteudo)

        return conteudo
    except:
        return conteudo


def limpar_espacos(conteudo):
    linhas = [linha.rstrip() for linha in conteudo.splitlines()]
    linhas = [l for l in linhas if l.strip() != ""]
    return "\n".join(linhas)


def arquivo_valido(caminho):
    if not any(caminho.endswith(ext) for ext in EXTENSOES_VALIDAS):
        return False

    if os.path.getsize(caminho) > TAMANHO_MAX_ARQUIVO:
        return False

    return True


def detectar_linguagem(nome):
    ext = os.path.splitext(nome)[1].replace(".", "")
    return ext if ext else ""

def processar_arquivos(pasta_origem):
    arquivos_md = []
    arquivos_json = []

    conteudo_md = ""
    tamanho_atual = 0
    contador = 1

    for raiz, dirs, arquivos in os.walk(pasta_origem):
        dirs[:] = [d for d in dirs if d not in IGNORAR_PASTAS]

        for nome in arquivos:
            caminho = os.path.join(raiz, nome)

            if not arquivo_valido(caminho):
                continue

            try:
                with open(caminho, "r", encoding="utf-8") as f:
                    conteudo = f.read()

                ext = os.path.splitext(nome)[1]

                conteudo = remover_comentarios(conteudo, ext)
                conteudo = limpar_espacos(conteudo)

                if not conteudo.strip():
                    continue

                linguagem = detectar_linguagem(nome)

                bloco_md = "\n\n---\n"
                bloco_md += f"# 📄 {caminho}\n\n"
                bloco_md += f"```{linguagem}\n{conteudo}\n```\n"

                arquivos_json.append({
                    "arquivo": caminho,
                    "linguagem": linguagem,
                    "conteudo": conteudo
                })

                if tamanho_atual + len(bloco_md) > TAMANHO_MAX_OUTPUT:
                    nome_saida = f"contexto_{contador}.md"
                    with open(nome_saida, "w", encoding="utf-8") as out:
                        out.write(conteudo_md)

                    arquivos_md.append(nome_saida)
                    contador += 1
                    conteudo_md = ""
                    tamanho_atual = 0

                conteudo_md += bloco_md
                tamanho_atual += len(bloco_md)

            except Exception as e:
                print(f"Erro ao ler {caminho}: {e}")

    if conteudo_md:
        nome_saida = f"contexto_{contador}.md"
        with open(nome_saida, "w", encoding="utf-8") as out:
            out.write(conteudo_md)

        arquivos_md.append(nome_saida)

    with open("contexto.json", "w", encoding="utf-8") as j:
        json.dump(arquivos_json, j, ensure_ascii=False, indent=2)

    return arquivos_md, "contexto.json"

def main():
    mostrar_banner()

    print("1 - Usar pasta atual")
    print("2 - Escolher outra pasta\n")

    escolha = input("Escolha: ").strip()

    if escolha == "1":
        pasta = os.getcwd()
    elif escolha == "2":
        pasta = input("Digite o caminho: ").strip()
        if not os.path.isdir(pasta):
            print("❌ Pasta inválida")
            return
    else:
        print("❌ Opção inválida")
        return

    print(f"\n📂 Processando: {pasta}\n")

    md_files, json_file = processar_arquivos(pasta)

    print("\n✅ Markdown gerado:")
    for f in md_files:
        print("-", f)

    print(f"\n✅ JSON gerado:\n- {json_file}")
    print("\n🚀 Finalizado")


if __name__ == "__main__":
    main()