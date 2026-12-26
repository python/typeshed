import enum
from _typeshed import Incomplete
from typing import Any

from numpy.typing import NDArray

from ...functions import _ColorArg
from ..GLGraphicsItem import GLGraphicsItem
from ..shaders import ShaderProgram

__all__ = ["GLMeshItem"]

class DirtyFlag(enum.Flag):
    POSITION = 1
    NORMAL = 2
    COLOR = 4
    FACES = 8
    EDGE_VERTS = 16
    EDGES = 32

class GLMeshItem(GLGraphicsItem):
    # Keys: 'meshdata', 'color', 'drawEdges', 'drawFaces', 'edgeColor', 'shader',
    # 'smooth', 'computeNormals'.
    opts: dict[str, Incomplete]
    vertexes: NDArray[Any] | None
    normals: NDArray[Any] | None
    colors: NDArray[Any] | None
    faces: NDArray[Any] | None
    m_vbo_position: Incomplete
    m_vbo_normal: Incomplete
    m_vbo_color: Incomplete
    m_ibo_faces: Incomplete
    m_vbo_edgeVerts: Incomplete
    m_ibo_edges: Incomplete
    # Takes the `setMeshData()` keys plus 'shader' and 'glOptions'.
    def __init__(self, parentItem: GLGraphicsItem | None = None, **kwds) -> None: ...
    def setShader(self, shader: str | ShaderProgram | None) -> None: ...
    def shader(self) -> ShaderProgram: ...
    def setColor(self, c: _ColorArg) -> None: ...
    # Either a `meshdata` MeshData instance, or keyword arguments for `MeshData()`
    # ('vertexes', 'faces', 'edges', 'vertexColors', 'faceColors'), plus any of the
    # `opts` keys.
    def setMeshData(self, **kwds) -> None: ...
    edges: NDArray[Any] | None
    edgeColors: NDArray[Any] | None
    def meshDataChanged(self) -> None: ...
    edgeVerts: NDArray[Any] | None
    def upload_vertex_buffers(self, dirty_bits: DirtyFlag) -> None: ...
    def parseMeshData(self) -> DirtyFlag: ...
    def paint(self) -> None: ...
