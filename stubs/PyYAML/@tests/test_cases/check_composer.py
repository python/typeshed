from typing_extensions import assert_type

from yaml.composer import Composer
from yaml.nodes import MappingNode, Node, ScalarNode, SequenceNode


def compose(composer: Composer, mapping: MappingNode, key: ScalarNode, sequence: SequenceNode) -> None:
    assert_type(composer.compose_node(None, None), Node)
    assert_type(composer.compose_node(sequence, 0), Node)
    assert_type(composer.compose_node(mapping, None), Node)
    assert_type(composer.compose_node(mapping, key), Node)
