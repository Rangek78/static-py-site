def markdown_to_blocks(markdown) -> list[str]:
    blocks: list[str] = markdown.split("\n\n")
    blocks_list: list[str] = []
    for block in blocks:
        if block == "":
            continue
        blocks_list.append(block.strip())
    return blocks_list

