import trimesh
import numpy as np
import os, sys

argv = sys.argv
argc = len(argv)

print('%s subtracts meshB from meshA' % argv[0])
print('[usage] python %s <meshA(.ply)> <meshB(.ply)>' % argv[0])

if argc < 3:
    quit()

# 1. PLYファイルの読み込み
mesh1 = trimesh.load(argv[1])
mesh2 = trimesh.load(argv[2])

# 2. 内外判定
is_inside = mesh2.contains(mesh1.vertices)
keep_mask = ~is_inside

# 元の頂点カラーがあるか確認して取得
has_colors = hasattr(mesh1.visual, 'vertex_colors') and len(mesh1.visual.vertex_colors) > 0
orig_colors = mesh1.visual.vertex_colors if has_colors else None

# 3. 頂点・面・色を更新して新しいメッシュを作成
# 【A】点群（頂点のみ）の場合
if len(mesh1.faces) == 0:
    new_colors = orig_colors[keep_mask] if has_colors else None
    result_mesh = trimesh.points.PointCloud(
        vertices=mesh1.vertices[keep_mask],
        colors=new_colors
    )

# 【B】ポリゴンメッシュ（面あり）の場合
else:
    valid_vertex_indices = np.where(keep_mask)[0]
    valid_faces_mask = np.all(np.isin(mesh1.faces, valid_vertex_indices), axis=1)
    new_faces = mesh1.faces[valid_faces_mask]
    
    # 一旦、元の頂点と色（全頂点分）をそのまま渡してメッシュを作成
    result_mesh = trimesh.Trimesh(
        vertices=mesh1.vertices,
        faces=new_faces,
        vertex_colors=orig_colors
    )
    # 不要な頂点を削除すると、Trimeshが自動で対応するvertex_colorsも連動して削除・整理してくれる
    result_mesh.remove_unreferenced_vertices()

# 4. 保存
base = os.path.basename(argv[1])
filename = os.path.splitext(base)[0]
dst_path = '%s_subtracted.ply' % filename

result_mesh.export(dst_path)
print('save %s' % dst_path)
