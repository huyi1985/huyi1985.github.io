# 《计算机历史·奇闻与资料库》站点

中文计算机历史知识站 MVP：把 `/Users/huyi/Projects/unix-history-docs` 等源目录里的文章，经**流水线**整理后用 Hugo 构建静态站，按时间展示、按标签筛选，广告位模板预留。

## 流水线架构（3 阶段，全部已实现）

```
源目录（~140 篇中文文章，各含 md+图片，md 内图片用图床地址）
   │
   │ ①  collect_posts.py
   ▼
raw_md.d/   ← 纯 md 提取物（扁平，一篇文章一个 md；图片不在此阶段处理）
   │
   │ ②  download_images.py
   │     解析 md 里 ![..](https://图床/..)：图床图下载 → raw_md.d/assets/，
   │     转 WebP（cwebp/sips/Pillow），改写 md 引用为绝对路径 /assets/xxx.webp
   ▼
（图床图已本地化的一组 md + assets/）
   │
   │ ③  build_md_d.py
   │     raw_md.d → md.d/（frontmatter 规整：去 source，留 title/date/tags；
   │     assets 拷贝到 md.d/assets/，Hugo 静态挂载 /assets/）
   ▼
md.d/  →  Hugo 构建（contentDir=md.d）→ public/ → Cloudflare Pages
```

> `raw_md.d/` 是**中间产物**（阶段①②可重跑）；`md.d/` 是 Hugo 直接消费的内容目录（阶段③产物）。
> 旧结构 `md.d/` 已备份为 `md.d.legacy-20260831/`（7 篇文章 + coffee_stain.png，不再被 Hugo 读取）。

## 结构

```
_niuniu_yiyi/
├── config.toml          # Hugo 配置：contentDir=md.d，/assets/ 静态挂载，广告位开关，baseURL=https://qiwen.dev/
├── raw_md.d/            # 阶段①②产物：纯 md 提取物 + assets/（图床图已本地化）
├── md.d/                # 阶段③产物：Hugo 内容目录（140 篇 md + assets/）
├── md.d.legacy-20260831/  # 旧结构的整目录备份
├── layouts/             # 极简主题（首页/列表/单篇/标签/广告位）
├── public/              # Hugo 构建产物（本地预览/部署用）
└── scripts/
    ├── collect_posts.py   # 阶段①：提取文章 md → raw_md.d/（幂等 + --force；写入前跑 space.py）
    ├── download_images.py # 阶段②：图床图本地化 + WebP 压缩 + 改写引用
    └── build_md_d.py      # 阶段③：raw_md.d → md.d（frontmatter 规整 + assets 拷贝）
```

## 用法

```bash
# 阶段①：提取源目录 md 到 raw_md.d/（只读源目录，不写回；写入前先执行 space.py 规范化空格）
python3.11 scripts/collect_posts.py --dry-run   # 预览
python3.11 scripts/collect_posts.py             # 执行（目标已存在则跳过）
python3.11 scripts/collect_posts.py --force     # 强制覆盖已存在的目标
python3.11 scripts/collect_posts.py --force --only "20240725 Linux"  # 只更新源路径匹配的单篇

# 阶段②：图床图片本地化（幂等；--force 重下已存在的图）
python3.11 scripts/download_images.py --dry-run # 预览
python3.11 scripts/download_images.py           # 下载 + 转 WebP + 改写 md 引用

# 阶段③：重建 md.d/（frontmatter 规整 + 拷贝 assets）
python3.11 scripts/build_md_d.py --dry-run      # 预览
python3.11 scripts/build_md_d.py                # 重建

# 单篇更新并发布（tmp 下目录名/相对路径/glob；只重建这一篇 → 更新 DB → strip → commit → push）
python3.11 scripts/update_one.py "20240725 Linux 中还有哆啦A梦中出现过的蒸汽机车"
python3.11 scripts/update_one.py "2024/20240725*" --dry-run
# 可选：--md NAME 指定主 md；--no-commit 不提交；--no-push 只提交不推送

# 构建 & 本地预览
hugo serve -D        # 本地预览（http://localhost:1313）
hugo                 # 构建到 public/
```

## 漫画频道（/zh/comic/、/en/comic/、/ja/comic/）

数据源：`_comic.d/output/_done/`（默认探测 `~/Projects/_comic.d` 或本站同级目录 `_comic.d`，只读；CI 不访问，站点所需图片与页面全部由同步脚本生成进本站仓库）。

```bash
python3.11 scripts/sync_comics.py --dry-run   # 预览变更（不写文件）
python3.11 scripts/sync_comics.py             # 同步（幂等，重复运行无差异）
```

- 产出：
  - `static/comics/<zh|en|ja>/<slug>/cover.webp`（1024 宽）、`cover-thumb.webp`（480 宽，列表/首页用）、`cover-card.jpg`（1200x630 社交卡片）、`p<N>.webp`（正文格）
  - `md.d/comic/<slug>/index.md`、`index.en.md`、`index.ja.md`（front matter 含标题、日期、描述、封面/分格清单与尺寸、alt、关联文章）
  - 列表页与详情页模板：`layouts/comic/list.html`、`layouts/comic/single.html`；首页置顶区块在 `layouts/index.html`
- 规则：slug = 源目录名去掉 `YYYYMMDD_` 前缀（`altair_magazine` 等）；`meta.title` 空回退分镜 `title.zh`；`timestamp` 空回退目录日期；英文/日文标题取分镜 `title.en` / `title.jp`，对应语言成图不完整则不进对应语言频道；只取 `<lang>/fin_p<数字>.png`（忽略 webp/avif 等非成图文件）；源目录删除漫画本期只提示不清理。
- 关联文字文章：自动匹配（标题/标签 idf 加权，拿不准不关联）+ 手工覆盖 `data/comic_related.yaml`（`漫画slug: 文章slug|URL|null`），改完重新同步。英文/日文页仅在该文章有对应语言版本时显示链接。
- 新增/补译一种语言（如日文）漫画的流程：先确认 `_comic.d/output/_done/<篇>/.lock` 锁定全部 `p0.png`、`pN.png` 画面层 → 在 `_comic.d` 用 `comic_translate.py --story <slug> --lang jp` 补分镜 `jp` 译文（只调 OpenAI chat）→ 把 `jp` 临时加入 `config.d/comic.yaml` 的 `languages`（否则 embed 会被语言开关跳过）后只跑 `comic.py embed --story <slug> --lang jp` 本地叠字生成 `jp/fin_p*.png`（不重跑 `render`/`compose`；源 `jp/` 目录同步到本站后目录名为 `ja`）→ `python3.11 scripts/sync_comics.py` → `hugo serve` 本地预览 → 提交 `md.d/comic/`、`static/comics/` → push 自动部署。
- sitemap：每语言漫画列表开启 `comicsitemap` 输出（`/zh/comic/sitemap.xml`、`/en/comic/sitemap.xml`、`/ja/comic/sitemap.xml`），根 `/sitemap.xml`（`layouts/sitemapindex.xml`）、各语言主 `sitemap.xml`、`sitemap.txt`、HTML 地图、`robots.txt` 与 `scripts/indexnow.py` 均自动包含日文漫画页。
- 体积：中日英三语 17 篇 × 3 = 约 459 个 WebP，约 37 MB。

## 图片本地化说明（阶段②行为）

- 图床图下载到 `raw_md.d/assets/`，统一转 WebP（`cwebp -q 80`；透明 PNG 保持原格式；无 cwebp 时回退 sips/Pillow）
- md 里引用改写为绝对路径 `/assets/<文件名>.webp`
- 重复 URL 只下载一次；`--force` 强制重下
- **图床上已删除的图（返回 404）**：md 引用**保持原图床 URL 不变**（不生成假的占位文件），站点上该图自然不显示——本次约 67 张图床图已失联，无法本地化
- `config.toml` 用 `[[module.mounts]]` 把 `md.d/assets` 挂载到站点根 `/assets/`

## 发布时间与标签

- 每篇文章的 `date` 默认取源文件 mtime（可手动改 frontmatter 校准）
- `tags` 由脚本按关键词自动建议（阶段③当前未做 tags 自动建议，留待后续）
- 列表页按 `date` 倒序；`/tags/` 提供标签筛选

## 广告位（预留，未启用）

- `config.toml` → `[params.ads].enabled = false`
- 启用后：填入广告联盟代码到 `layouts/partials/ad-slot.html`
- 正文下方已有占位（`single.html`）

## TODO

- [ ] URL slug 决定：当前 Hugo 默认把中文文件名转小写 ASCII slug（`2025-02-04-20241116-一个神奇的网站...` → `2025-02-04-20241116-一个神奇的网站-0.30000000000000004.com`），需确认是否用英文 slug 更稳
- [ ] tags 自动建议（阶段③当前只保留 title/date）
- [x] 已注册域名 `qiwen.dev`，`config.toml` 的 `baseURL` 已替换，`static/CNAME` 已添加
- [ ] 接入 Cloudflare Pages + GitHub 自动部署
- [ ] 提交百度搜索资源平台 / Bing Webmaster / Google Search Console
- [ ] 校准每篇的真实发布日期
