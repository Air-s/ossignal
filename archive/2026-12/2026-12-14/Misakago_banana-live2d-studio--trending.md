# Misakago/banana-live2d-studio

来源: https://github.com/Misakago/banana-live2d-studio

---

Banana Live2D Studio · Open-source WebGL2 avatar studio with local face tracking, physics, character packs and creation tools.

## README 摘录

<div align="center">

<p>
  <strong>简体中文</strong> ·
  <a href="./README.en.md">English</a> ·
  <a href="./docs/README.ja.md">日本語</a> ·
  <a href="./docs/README.ko.md">한국어</a>
</p>

<a href="https://banana-live2d-studio.togetherconsider.workers.dev/"><img src="./public/icon-192.png" width="76" alt="Banana Live2D Studio"></a>

# Banana Live2D Studio

在浏览器里制作会动的角色。用摄像头驱动表情，调整发丝物理，导出自己的动画。

**[打开工作台](https://banana-live2d-studio.togetherconsider.workers.dev/)**　·　[快速开始](#start-here)　·　[角色胶囊](#characters)　·　[创意工坊](#showcase)

<a href="https://banana-live2d-studio.togetherconsider.workers.dev/"><img src="./docs/preview.png" width="100%" alt="Banana Live2D Studio"></a>

`WebGL2`　`Physics3`　`MediaPipe`　`ARKit 52`

</div>

## 项目赞助

<p align="center">
  <a href="https://www.routek.ai/?via=32oxn3vrzrj4gfe5"><img src="./docs/routek-banner.jpg" alt="Routek.ai · 企业级全模态 AI 供应，更稳、更便宜、更好用" width="100%" /></a>
  <a href="https://www.dreamto.ai/?utm_source=banana-live2d"><img src="./docs/dreamto-zh-1600x200.png" alt="DreamTo · AI 图像与视频生成平台，查看注册优惠" width="100%" /></a>
</p>

**[点击加入 QQ 交流群 · 1137322972](https://qm.qq.com/q/y1q9qcWsQa)**　·　**[微信 · Live2D 和闪卡有偿定制 & 商务合作](./docs/wechat-contact.jpg)**

<details>
<summary>微信联系方式与产品计划</summary>

<p align="center">
  <a href="./docs/wechat-contact.jpg"><img src="./docs/wechat-contact.jpg" alt="绿蚁的微信好友码，用于咨询 Live2D 和闪卡有偿定制或洽谈商务合作" width="25.1%" /></a>
</p>

用微信扫码添加「绿蚁」。手机可点开好友码保存原图，再从微信「扫一扫」的相册中选取。

我们计划另行推出面向专业制作的闭源商业引擎。社区版会继续独立发展，不会转为闭源收费产品。我们也会将商业引擎中适合社区使用的成熟技术逐步引入社区版，并在这里公开相应源码。

</details>

## License

[AGPL-3.0-only](./LICENSE) · [Artwork & credits](./docs/ASSETS_LICENSE.md)

<a name="characters"></a>

## 角色胶囊

点击动图，在 Studio 中试玩对应角色。 [作者署名与素材来源](./public/characters/CREDITS.md) · [CC BY-NC-ND 4.0](./docs/ASSETS_LICENSE.md)

<p align="center">
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=dafeiyu"><img src="./docs/capsules/dafeiyu.gif" alt="大肥鱼" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=idunn"><img src="./docs/capsules/idunn.gif" alt="伊登" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=xiongmaoren"><img src="./docs/capsules/xiongmaoren.gif" alt="熊猫人" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=nukoruku"><img src="./docs/capsules/nukoruku.gif" alt="ぬこるく" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=lunahsin"><img src="./docs/capsules/lunahsin.gif" alt="Luna 2 · 狐仙" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=sori"><img src="./docs/capsules/sori.gif" alt="索莉" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=lana"><img src="./docs/capsules/lana.gif" alt="LanA" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=kuroha"><img src="./docs/capsules/kuroha.gif" alt="黑羽" width="18.8%" /></a>
  <a href="https://banana-live2d-studio.togetherconsider.workers.dev/?char=yukishi"><img src="./docs/capsules/yukishi.gif" alt="雪汐" width="18.8%" /></a>
</p>

<details>
<summary>角色投稿与宣传授权</summary>

**投稿到顶栏胶囊：** 通过[角色胶囊申请表](https://github.com/Misakago/banana-live2d-studio/issues/new?template=05-capsule-slot.yml)提交完整人设、设定图和原作者授权声明，获维护者特批后再开 PR。 胶囊角色可署名用于非商业宣传。商业推广及其他商用须事先取得原作者书面授权。 [CC BY-NC-ND 4.0](./docs/ASSETS_LICENSE.md)

</details>

## AI 娘合集

点击工作台顶部头像，切换到「AI 娘合集」，即可选择 17 套角色造型。选中角色后，可以在「表情」里试试眨眼、星芒惊喜和不同口型。要直接打开某套造型，在工作台地址后加上 `?char=ai-deepseek` 等角色参数。

<p align="center">
  <img src="./public/characters/ai-claude/avatar.png" alt="Claude 娘" width="15%" />
  <img src="./public/characters/ai-deepseek/avatar.png" alt="DeepSeek 娘" width="15%" />
  <img src="./public/characters/ai-gemini/avatar.png" alt="Gemini 娘" width="15%" />
  <img src="./public/characters/ai-gpt/avatar.png" alt="GPT 娘" width="15%" />
  <img src="./public/characters/ai-mimo/avatar.png" alt="MiMo 娘" width="15%" />
  <img src="./public/characters/ai-llama-cozy/avatar.png" alt="Llama 娘 · 插兜" width="15%" />
</p>

合集使用社区作者创作的拟人立绘。各角色沿用原作者的授权，详见[署名与逐包许可](./public/characters/CREDITS.md#ai-娘合集--ai-girls-collection)。仓库包含 [17 张原图及离线还原完整图层的说明](./artwork/ai-girls/README.md)。



<a name="quick-start"></a>

<a name="start-here"></a>

## 快速开始


1. **选角色**。点左上角的角色头像切换，角色卡下方可查看原作者。手机在底栏打开表情、面捕、说话、参数、图层和物理面板，点同一项可收起。
2. **调画面**。电脑上拖动画面、滚轮缩放，手机用双指缩放和平移，切到 **手动** 后也能单指拖动。双击舞台或按 `0` 居中。按 `R` 重置参数，按 `Ctrl/⌘ + Z` 撤销。点顶部的 **命令菜单**，或按 `⌘K` / `Ctrl+K`，按分类浏览工具。在「全部」或「编辑」输入参数名或 ID，按回车直达滑杆。
3. **试面捕或说话**。首次开启相机或麦克风时按浏览器提示授权。隐私模式会遮住预览，停止采集请关闭相应设备。选用云端朗读前请核对接口地址，文本和密钥会发送给选定的服务。
4. **保存作品**。用 **快照** 保存 PNG，用 **更多 → 导出造型** 留下可再次导入的编辑数据。分享链接能还原角色、视角和内置卡片样式，本机上传的图片、音乐和配饰需另存。全息卡可以导出离线 HTML，SAR 闪卡可以[导出、发布与分享](./docs/SAR_CARD_PUBLISHING.md)。
5. **提意见或求助**。点顶部的 **框选提意见**，在模型上拖框、写下建议，复制图文或下载标注图。点旁边的 **QQ 群** 可扫码进群、打开邀请或复制群号 `1137322972`。标注由你手动分享，不会自动发到群里。

### 本地运行

```bash
npm install
npm run dev
```


