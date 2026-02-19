import os

# Diretório onde o script será executado
cwd = os.getcwd()

# Nome do arquivo marcador criado pelo script "in"
MARKER = ".organized_by_in.py"

for folder in os.listdir(cwd):
    folder_path = os.path.join(cwd, folder)  # caminho completo da pasta

    # Considera apenas diretórios
    if not os.path.isdir(folder_path):
        continue

    # Só processa pastas que foram criadas pelo organizador (possuem o marker)
    marker_path = os.path.join(folder_path, MARKER)
    if not os.path.isfile(marker_path):
        continue

    # Move os arquivos da pasta de volta para o diretório principal
    for name in os.listdir(folder_path):

        # Ignora o p marcador
        if name == MARKER:
            continue

        from_path = os.path.join(folder_path, name)

        # Ignora subpastas (script trabalha apenas com arquivos)
        if not os.path.isfile(from_path):
            continue

        to_path = os.path.join(cwd, name)

        # Evita sobrescrever arquivos já existentes no diretório principal
        if os.path.exists(to_path):
            continue

        # Move o arquivo de volta para cwd
        os.replace(from_path, to_path)

    # Remove o marcador e depois a pasta (agora vazia)
    os.remove(marker_path)
    os.rmdir(folder_path)
