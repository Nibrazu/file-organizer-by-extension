import os

# Diretório onde o script será executado
cwd = os.getcwd()

for name in os.listdir(cwd):
    src = os.path.join(cwd, name)  # caminho completo do item

    # Processa apenas arquivos (ignora pastas)
    if not os.path.isfile(src):
        continue

    # Ignora arquivos do próprio projeto
    if name.endswith('.py') or name in ('README.md', '.gitignore'):
        continue

    # Separa nome e extensão de forma segura (funciona com múltiplos '.')
    base, ext = os.path.splitext(name)

    # Ignora arquivos sem extensão
    if not ext:
        continue

    # Normaliza extensão (remove '.' e força minúsculo)
    ext = ext[1:].lower()
    dst_dir = os.path.join(cwd, ext)

    # Garante que a pasta da extensão exista
    os.makedirs(dst_dir, exist_ok=True)

    # Cria um marcador para permitir desfazer depois
    marker = os.path.join(dst_dir, ".organized_by_in.py")
    open(marker, "a").close()

    # Move o arquivo para a pasta correspondente
    dst = os.path.join(dst_dir, name)
    os.replace(src, dst)
