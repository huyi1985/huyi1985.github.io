# 站点待办 & 盈利路线（更新 2026-12-23）

> 详细策略见 `claudedocs/monetization-roadmap.md`。
> 顺序不变：**域名 → 索引 → 流量 → 变现**（跳步 = 空转）。

## 现状快照（2026-12-23）

- **内容**：204 篇已发布文章（中英双语 204/204）+ 17 篇漫画（中英 17/17）+ 35 篇草稿；另有 7 篇下线归档。
- **SEO**：
  - sitemap 全套：`/sitemap.xml`（zh/en 子 sitemap index）、`/zh/sitemap.xml`、`/en/sitemap.xml`、`/sitemap.txt`（zh）、`/en/sitemap.txt`（en）、HTML `/sitemap/`，漫画 URL 已全部纳入。
  - `robots.txt` 声明 5 个 sitemap（根 xml、zh/en xml、sitemap.txt、en/sitemap.txt）。
  - 结构化数据：文章 BlogPosting、首页 WebSite、漫画 ComicStory（`layouts/partials/schema.html`）。
  - 双语：hreflang 互链 + 语言自动跳转（带爬虫豁免，别删）+ 手动切换按钮。
  - Google：GSC 已验证，9/11 起有 impressions；sitemap 偶尔报 "Couldn't fetch"，需复查。
  - Bing：WMT 已验证 + 提交 sitemap；IndexNow 已上线（12-23 成功提交 736 条，脚本现同时拉 zh/en sitemap.txt）。
- **统计**：GoatCounter 已开；文章页、漫画详情/列表/首页漫画卡片都显示浏览量（`data-gc-path`）。
- **漫画频道**：`/comic/`、`/en/comic/` 已上线；3:4 统一画框（一屏一格）；相关文章关联；JSON-LD；浏览数；sitemap 收录。
- **其他**：页脚已挂微信公众号二维码「计算机奇闻逸事」；`ad-slot.html` 广告位占位已留（`enabled=false`）。
- **缺口**：独立域名（仍 huyi1985.github.io）、OG/Twitter Card meta、About/联系/隐私政策页、打赏入口、AdSense、Cloudflare、备案。

## P0 现在（地基 / 门槛）

- [ ] **买独立域名** → CNAME 指向 GitHub Pages → Enforce HTTPS → 改 `config.toml` baseURL → 放 `static/CNAME` → 重提 sitemap（github.io 子域 AdSense 不过审）
- [ ] 域名就绪后：Cloudflare NS 托管 → 开代理 → 缓存/压缩规则（国内访问兜底）；旧 github.io 地址 301 到新域
- [ ] GSC 复查 sitemap 抓取状态（"Couldn't fetch" 是否仍存在）；Bing WMT 对关键页发 URL 检查/索引请求
- [x] GoatCounter 后台已开 "Allow adding visitor counts"（端点已返回 count，浏览量正常显示）
- [x] Bing Webmaster Tools 验证 + 提交 sitemap
- [x] IndexNow 上线（key 文件 + `scripts/indexnow.py`，12-23 提交 736 条成功）
- [x] 漫画频道纳入 sitemap / robots / 浏览数 / IndexNow

## P1 流量与传播前置

- [ ] `baseof.html` 加 Open Graph + Twitter Card meta（当前没有；分享到微信/X/微博无预览卡）
- [ ] 补 About / 联系 / 隐私政策 页（AdSense 与联盟申请常要）
- [ ] 打赏入口挂 footer 或文末（见下方「中国大陆可行变现途径」）
- [ ] 公众号 ↔ 站点互导：页脚二维码已有；考虑文末加关注引导、公众号文章「阅读原文」放站内链接
- [ ] 外链分发：V2EX / 掘金 / 少数派 / 知乎 / HN / Reddit，帮 Bing/Google 发现新页

## P2 变现接入（流量起来后）

- [ ] AdSense 申请（独立域名 + 合规页就绪后）→ 过审填 `ad-slot` partial
- [ ] 带货选品：京东联盟 / 当当 / 极客时间分销 / Amazon Associates → 商品卡 partial → 相关文章挂链
- [ ] 付费专栏 / 电子书（小报童、面包多、爱发电付费内容）
- [ ] 内容从计算机历史向宽科技/编程扩展（保持「历史 + 实用」双锚，防发散）

## P3 进阶

- [x] Article / ComicStory schema.org JSON-LD（已上线）
- [ ] 国内备案（等 GoatCounter 地域数据证明国内占比高再投；备案后国内 CDN + 百度联盟等）
- [ ] 微信读书 / 豆瓣阅读 / 出版社电子书或约稿合作

---

## 中国大陆可行的变现途径（2026-12 调研）

> 结论：**Buy Me a Coffee 本身大陆个人用不了**（只走 Stripe 结算，中国大陆不在 Stripe 支持地区，不支持内地银行卡/PayPal）。对应替代是国内的 **爱发电**、**微信赞赏码**、**公众号赞赏/流量主**，付费内容走 **小报童 / 面包多 / 知识星球**。海外广告只有 **Google AdSense** 对大陆个人可收款（需独立域名 + 银行电汇）。

### 途径对比

| 途径 | 大陆个人可行性 | 费率 / 门槛 | 适配度 | 说明 |
|---|---|---|---|---|
| **爱发电** | ✅ 可直接用 | 约 5% 服务费 + 1% 支付通道（到手 ~94%）；次月 1 日结算，满 50 元可提现，需实名 | ⭐⭐⭐⭐⭐ | 最接近 Buy me coffee；支持一次性赞助 + 月度订阅 + 付费内容；微信/支付宝付款；页脚/文末放按钮或链接即可 |
| **微信赞赏码** | ✅ 可直接用 | 无平台费、实时到账；单笔上限约 200 元 | ⭐⭐⭐⭐ | 个人小额打赏；页脚放二维码；注意同人重复/大额/高频会触发风控，只适合个人小额 |
| **支付宝个人收款码** | ⚠️ 可用但有风险 | 无平台费；个人码经营收款有限额/风控，可能被要求升级商户 | ⭐⭐ | 没有「赞赏码」概念；不建议作为主要打赏方式 |
| **微信公众号赞赏** | ✅ 已有公众号 | 需先开通「原创」功能（发 3 篇以上原创可获赞赏账户邀请）；赞赏款走微信赞赏账户 | ⭐⭐⭐⭐ | 只能在公众号文章内用；已有「计算机奇闻逸事」公众号，可同步发文章 |
| **微信公众号流量主** | ✅ 已有公众号 | 官方文档 100 关注可申请（部分广告位口径 500 粉丝）；原创文章分成 70%；月/半月结算 | ⭐⭐⭐⭐ | 只能公众号内；靠粉丝和阅读量，适合中后期 |
| **小报童（付费专栏）** | ✅ 可申请 | 低抽成/工具型；需申请（全网粉丝 3000+ 可直开，否则审核） | ⭐⭐⭐⭐ | 适合把「计算机历史」做成成体系的付费专栏；非打赏，偏付费内容 |
| **面包多** | ✅ 门槛低 | 付费文章 / 数字商品；费率以平台为准 | ⭐⭐⭐ | 适合单篇付费、资料包、电子书；和站点静态内容结合 |
| **知识星球** | ✅ 可开 | 个人手续费约 20%（企业约 5%+1%） | ⭐⭐ | 适合做社群/订阅，不适合纯打赏 |
| **Buy Me a Coffee / Ko-fi / Patreon / GitHub Sponsors** | ❌ 大陆个人不可直接收款 | 依赖 Stripe/PayPal；Stripe 不支持大陆主体 | — | 需海外主体/香港或海外银行卡；不建议折腾 |
| **Google AdSense** | ✅ 大陆个人可收款 | 需独立域名 + 合规页；满 100 美元、每月 21 号左右电汇到国内银行卡（自行结汇）；西联已停 | ⭐⭐⭐⭐ | 域名就绪后申请；中文站 CPM 偏低，但省心 |
| **百度联盟 / 360 等国内联盟** | ❌ 暂不可 | 需要 ICP 备案 + 国内主机/接入 | — | 备案后再考虑 |
| **带货（京东联盟 / 当当 / 淘宝客 / 极客时间分销）** | ✅/⚠️ 看平台规则 | 多数可个人注册，部分要求网站审核 | ⭐⭐⭐⭐ | 计算机历史读者与书/课人群重合；文章内嵌书单/课程链接 |
| **电子书 / 约稿** | ✅ 长线 | 微信读书、豆瓣阅读、出版社、少数派/InfoQ 稿费 | ⭐⭐ | 需要内容积累和主动投稿 |

### 建议落地顺序

1. **马上能做（零门槛）**：
   - 页脚 / 文末加 **爱发电** 按钮（中英双语文案），作为主力打赏入口。
   - 同时放 **微信赞赏码** 作为小额备用（注意单笔 ≤200、别高频）。
   - 已有公众号做互导：网站页脚二维码保留，公众号文章「阅读原文」放站内链接。
2. **域名 + 合规页就绪后**：
   - 申请 Google AdSense（走 `ad-slot` 占位）；加 OG/Twitter Card。
3. **流量起来后**：
   - 小报童付费专栏 / 面包多电子书 / 资料包；京东联盟等书佣。
4. **国内占比高再投**：
   - 备案 → 国内 CDN → 百度联盟等国内广告。

### 实现侧备忘（代码）

- 打赏入口做 footer partial（爱发电链接 + 赞赏码图片折叠/弹层），避免每页手改。
- 爱发电/付费链接可带 UTM 参数（如 `?utm_source=site&utm_medium=footer`），GoatCounter 可看点击来源。
- 微信内打开站外链接有限制：公众号导流优先用「阅读原文」或二维码。
- 所有打赏/广告入口不要挡正文与漫画阅读。

---

历史：
- ✅ 统计：GoatCounter（免费层、商用许可）已接，文章/漫画阅读量已显示
- ✅ SEO：sitemap.xml（zh/en）、sitemap.txt（zh/en）、HTML sitemap、robots 声明、canonical、keywords、tag 聚合页、JSON-LD、hreflang
- ✅ 双语：文章 204/204、漫画 17/17 中英齐全
- ✅ 漫画频道：`/comic/`、`/en/comic/`，统一 3:4 画框，相关文章，浏览数
- ✅ 广告位 partial `ad-slot.html` 已留位（`enabled=false`）
- ✅ IndexNow 已上线（12-23 提交 736 条成功）
- ✅ 页脚公众号二维码「计算机奇闻逸事」
