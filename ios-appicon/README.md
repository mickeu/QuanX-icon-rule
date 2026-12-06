# iOS AppIcon 源目录

`<set>/Assets.xcassets` 是 1024 单尺寸 + dark 外观的图标集，由 `make_icon.py` 从 144px 素材生成。
`Assets.car` 需要 macOS 的 actool 编译，跑仓库的 `appicon` 工作流即可（workflow_dispatch，输入目录名）。

- any：品牌橙渐变 + 白鲨
- dark：近黑渐变 + 暖橙光晕 + 白鲨
