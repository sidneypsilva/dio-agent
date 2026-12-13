import sys

CARACTERES_INVISIVEIS = {
    '\u200b': 'Zero-Width Space (U+200B)',
    '\u200c': 'Zero-Width Non-Joiner (U+200C)',
    '\u200d': 'Zero-Width Joiner (U+200D)',
    '\ufeff': 'Zero-Width No-Break Space / BOM (U+FEFF)',
    '\u200e': 'Left-to-Right Mark (U+200E)',
    '\u200f': 'Right-to-Left Mark (U+200F)',
}

HOMOGLIFOS_CIRILICOS = {
    '\u0430': 'Cyrillic Small Letter A (U+0430) - imita "a" latino',
    '\u0435': 'Cyrillic Small Letter Ie (U+0435) - imita "e" latino',
    '\u043e': 'Cyrillic Small Letter O (U+043E) - imita "o" latino',
    '\u0440': 'Cyrillic Small Letter Er (U+0440) - imita "p" latino',
    '\u0441': 'Cyrillic Small Letter Es (U+0441) - imita "c" latino',
}

def analisar_texto(caminho_arquivo):
    print(f"[*] Analisando arquivo: {caminho_arquivo}")
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8', errors='replace') as f:
            conteudo = f.read()
    except Exception as e:
        print(f"[!] Erro ao abrir arquivo: {e}")
        return

    anomalias = []
    tags_ocultas = []

    for i, char in enumerate(conteudo):
        code = ord(char)
        if char in CARACTERES_INVISIVEIS:
            anomalias.append((i, CARACTERES_INVISIVEIS[char], hex(code)))
        elif char in HOMOGLIFOS_CIRILICOS:
            anomalias.append((i, HOMOGLIFOS_CIRILICOS[char], hex(code)))
        elif 0xE0020 <= code <= 0xE007E:
            tags_ocultas.append(chr(code - 0xE0000))

    print("-" * 60)
    print(f"Total de caracteres analisados: {len(conteudo)}")
    print(f"Anomalias pontuais (Zero-Width / Homoglifos): {len(anomalias)}")
    print(f"Caracteres Unicode Tag (Prompt Injection): {len(tags_ocultas)}")
    print("-" * 60)

    if anomalias:
        print("[!] ALERTA - Caracteres suspeitos detectados:")
        for indice, nome, cod_hex in anomalias:
            print(f"  - Posicao {indice}: {nome} ({cod_hex})")

    if tags_ocultas:
        mensagem_oculta = "".join(tags_ocultas)
        print("\n[!!!] CRITICO - Canal Encoberto (Unicode Tag Block) Decodificado:")
        print(f"  -> Payload oculto: \"{mensagem_oculta}\"")

    if not anomalias and not tags_ocultas:
        print("[+] Nenhuma anomalia oculta localizada.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python verificador_oculto.py <arquivo.txt>")
    else:
        analisar_texto(sys.argv[1])