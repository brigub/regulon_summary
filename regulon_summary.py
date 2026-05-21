import argparse


def parse_arguments():
    """
    Define los argumentos de línea de comandos.
    """
    parser = argparse.ArgumentParser(description="Resumen de regulones")

    parser.add_argument("input_file", help="Archivo de entrada TSV")

    parser.add_argument("output_file", help="Archivo de salida TSV")

    parser.add_argument(
        "--min_genes",
        type=int,
        default=0,
        help="Número mínimo de genes regulados por TF",
    )

    return parser.parse_args()


def read_interactions(input_file):
    """
    Lee interacciones TF-gen desde un archivo TSV.

    Args:
        input_file (str): Ruta del archivo de entrada.

    Returns:
        list: Lista de interacciones.
    """
    interactions = []

    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            tf, gene = line.split("\t")
            interactions.append((tf, gene))

    return interactions


def build_regulon(interactions):
    """
    Construye un regulón.

    Args:
        interactions (list): Lista de interacciones.

    Returns:
        dict: Diccionario con TFs y genes regulados.
    """
    regulon = {}

    for tf, gene in interactions:
        if tf not in regulon:
            regulon[tf] = []

        regulon[tf].append(gene)

    return regulon


def filter_regulon_by_min_genes(regulon, min_genes):
    """
    Filtra TFs según el número mínimo de genes regulados.

    Args:
        regulon (dict): Diccionario del regulón.
        min_genes (int): Número mínimo de genes.

    Returns:
        dict: Regulón filtrado.
    """
    regulon_filtrado = {}

    for tf, genes in regulon.items():
        if len(genes) >= min_genes:
            regulon_filtrado[tf] = genes

    return regulon_filtrado


def write_summary(output_file, regulon):
    """
    Escribe el resumen en un archivo TSV.

    Args:
        output_file (str): Archivo de salida.
        regulon (dict): Regulón filtrado.
    """
    with open(output_file, "w", encoding="utf-8") as file:
        file.write("TF\tGenes\tCantidad\n")

        for tf, genes in regulon.items():
            genes_text = ",".join(genes)
            cantidad = len(genes)

            file.write(f"{tf}\t{genes_text}\t{cantidad}\n")


def main():
    """
    Coordina el flujo principal.
    """
    args = parse_arguments()

    input_file = args.input_file
    output_file = args.output_file
    min_genes = args.min_genes

    interactions = read_interactions(input_file)

    regulon = build_regulon(interactions)

    regulon = filter_regulon_by_min_genes(regulon, min_genes)

    write_summary(output_file, regulon)


if __name__ == "__main__":
    main()
