from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown) -> list[str]:
    blocks: list[str] = markdown.split("\n\n")
    blocks_list: list[str] = []
    for block in blocks:
        if block == "":
            continue
        blocks_list.append(block.strip())
    return blocks_list

def block_to_block_type(block) -> BlockType:
    if len(block) > 1:
        if block[0] == "#":
            for i in range(1, len(block)):
                if block[i] == "#":
                    if i >= 6:
                        return BlockType.PARAGRAPH
                    continue
                elif block[i] == " ":
                    return BlockType.HEADING
                else:
                    return BlockType.PARAGRAPH
        elif block[:2] == "``":
            lines = block.splitlines()
            if len(lines) < 2 or len(lines[0]) != 3 or len(lines[-1]) < 3:
                return BlockType.PARAGRAPH
            if lines[0] == "```" and lines[-1] == "```":
                return BlockType.CODE
        elif block[0] == ">":
            lines = block.splitlines()
            for line in lines:
                if line.startswith(">") and len(line.strip()) > 1 and line[1] != " ":
                    return BlockType.PARAGRAPH
            return BlockType.QUOTE
        elif block[:2] == "- ":
            lines = block.splitlines()
            for line in lines:
                if len(line) < 2 or line[0:2] != "- ":
                    return BlockType.PARAGRAPH
            return BlockType.UNORDERED_LIST
        elif block[1] == ".":
            lines = block.splitlines()
            for i in range(len(lines)):
                if len(lines[i]) < 3 or lines[i][:3] != f"{i + 1}. ":
                    return BlockType.PARAGRAPH
            return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

