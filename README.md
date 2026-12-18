# omikuji-deck

「每晚一签」小组件的角色名单。

- `deck.json`：每个角色一项。`name` 角色名（最多 5 个字），`photo` 照片路径（如 `photos/1.jpg`，没有就留空），`photos` 更多照片的列表（可选，如 `["photos/1b.jpg", "photos/1c.jpg"]`，抽到后轮流显示，每位最多 6 张），`lines` 角色说的话（可留空）。
- `photos/`：照片放这里，建议竖图或方图，单张 500 KB 以内。

改完后小组件会在下次刷新时读到，通常要等一阵。
