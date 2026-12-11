# 视频模型证据与参数

核对日期：**2026-12-05，Asia/Shanghai**。供 xcflow-shot-design 与 xcflow-video-prompt v1.6.0 共用。这里是有日期和入口范围的证据记录，不是永久参数表。实际使用时按当前任务需要刷新官方依据；不凭新版本发布自动更换用户所选模型。

## 1. 证据如何使用

区分四种信息：官方论文披露的结构；官方产品／API 支持的控制；第三方亲自测试的观察；本系统据此形成的装配建议。产品“支持”不等于逐次必然完成，演示也不等于通用成功率。第三方集成的参数不自动代表原厂全部模式。

本轮已读取下列网页、官方搜索索引正文或 PDF。部分 BytePlus／Kling 文档直接打开只返回 JavaScript 页面壳，其内容通过官方站点的搜索索引取得；实际提交 API 前应再次核对对应文档或实际界面。第三方视频测试仅审阅其公开方法、文字结果及所附材料说明，未在本机重新运行或逐片验看。

## 2. 当前可确认的产品能力

| 版本与入口 | 本次核实的相关事实 | 装配含义与范围 |
|---|---|---|
| Seedance 2.5 标准版／Flash 与相关入口 | 当前参数、任务类型、时间表达及官方出处集中维护于[Seedance 2.5 基础规则](../../xcflow-shot-control/references/seedance-2.5.md)。 | 选用该模型时读取该记录，不在本表另存一套参数；公开机制与证据限制仍见下文。 |
| Kling Video 3.0 Omni | 官方 2026-02-05 发布资料说明最长 15 秒，并提供逐镜时长、景别、角度、内容和运动的故事板控制。[K1] | 不能把此版本上限套到 4.0；也不能把 Omni 能力泛化给所有旧版 |
| Kling 4.0 正式版 | 官方 API 更新记录：2026-10-28 开放 API，11-19 新增 4K／HDR 选项。[K2] | 早期“即将推出／Flash 限量”的宣传页不代表当前全部状态 |
| Kling 4.0 当前用户入口 | 生成 **3—30 秒，1 秒步长**；最多 10 个关键帧；Omni 最多 15 份混合参考，其中图最多 10、视频最多 5，视频合计不超过 30 秒。[K3] | 只有当前入口实际提供的能力才用于请求；不同参考限额不能独立相加 |
| Kling 4.0 Flash | 最长 20 秒、720p；官方列明不支持正式版的首尾帧／多关键帧能力。[K3] | 不因同属 4.0 就复制正式版控制项 |

这里不重新核实 MiniMax H3，不扩大其既有能力结论；实际选用时按它的当前入口补查。Seedance 2.5 与 Kling 2.5 Turbo 是不同厂商不同产品，不能按数字相同迁移参数。

Seedance 的输入角色、首尾帧、普通参考、编辑和时间控制见上述专项记录。以下仅保留其他模型的入口差异，避免同一参数重复维护。

### 直接影响控制的入口差异

- **Kling 4.0**：Omni 会依据意图分流；API 中 `feature_video` 用于参考，`base_video` 用于修改原视频。参数 `settings.duration` 优先于正文时长。参考图片的身份用途与首／尾／中间帧输入类型分别配置，不靠改写资产名字代替。[K4]
- **Kling 4.0 自动分镜**：官方指南说明默认启用智能分镜；连续单镜必须在内容中明确，其实现仍需验看。文档中延长到两分钟仍列为 Coming Soon，不作为本轮已可用能力。[K3]

画幅、分辨率、参考数量、时长和 API 可用性以所选入口为准。本系统仍按项目约定将画幅／分辨率放在代码块外；本记录没有声称用户账户已开通或任何资产已上传。

## 3. 底层机制：公开到了哪一步

**已公开的技术背景。** Seedance 1.5 Pro 论文披露双分支 Diffusion Transformer、跨模态联合模块、SFT／RLHF 与蒸馏加速。这解释了该版本以学习到的视听分布生成内容，而非逐条运行摄影机脚本的技术背景。[T1] 这是 **1.5 Pro** 的证据，不冒称 2.5 的完整网络结构。

**较新版本的披露边界。** Seedance 2.0 报告说明统一多模态视听联合生成，支持文本、图、音、视频条件及多镜头叙事；2.5 发布说明称沿用这一架构方向并增强控制。[T2][S1] 本轮未取得足以确认 2.5 网络层数、注意力实现、噪声调度、参数量或内部采样顺序的公开技术材料。

**可灵 4.0 能确认的是原生多模态产品与任务路由。** 当前手册说明了不同输入与入口的处理方式，[K4] 并未据此公开完整推理网络。“先识别编辑／参考意图”是产品层描述，不能延伸为已知它怎样分配注意力或逐帧计算。Kling Image 4.0 是图像产品，其架构披露不能当作 Video 4.0 的证据。

**对 Prompt 的实际推论。** 更强的条件理解和生成能力让复杂指令更有机会成立；控制效果仍依赖设计的可行性、输入用途、指令一致性和实际输出。因而优先采用已经公开的接口控制、明确的参考分工与事件过程；文字时间戳和物理参数是目标描述，不能当作精确仿真或关键帧求解器的契约。这是本系统的工程判断，不是宣称掌握厂商未公开算法。

对同场多人和反打的当前用法，见[人物起幅与视角切换](../../xcflow-shot-control/references/continuity-between-generations.md)。公开接口按请求接收文字及显式提交的参考。官方写作指南建议逐镜指定参考与可见变化；同一生成单元中继承首镜布局是本项目的使用观察，不能据此推定模型保存精确三维站位或跨请求记住人物。[创建视频生成任务](https://docs.byteplus.com/en/docs/modelark/create-video-generation-task-api?redirect=1) · [Seedance 2.5 提示词指南](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide?redirect=1)

## 4. 多方实测怎样约束预期

| 公开测试 | 作者实际报告 | 证据限制与本系统采用方式 |
|---|---|---|
| Magnific，Seedance 2.5，2026-08-13 [R1] | 展示长片段叙事与参考一致性，同时报告复杂动作里的形变／物理异常 | 集成服务商自己的案例，存在推广利益；采用“检查复杂动作与末态”，不采信其“多数错误都归 Prompt”式归因，也不把一次生成等同一次长镜头 |
| Piotr Olszewski / Quantslant，Kling 4.0，2026-11-04，10 条 [R2] | 某 180° 环绕只完成约 90°，多参考带入了不需要的拳套；同时有良好语音与身份表现 | 作者明确不是每条件多次复测；作为“流畅不等于路径正确、身份正确不等于参考没有污染”的失败证据，不引用总分推导成功率 |
| Mareel，Kling 4.0，2026-10-24，2 条 [R3] | 侧移测试通过其检查；拿花入瓶测试遗漏最后松手 | 服务商两次输出，非普遍评测；用于提醒检查接触、释放和结束状态，不能推定延长视频一定能修复 |

这些测试的题目、入口和样本不同，不能据此断言 Seedance 与可灵谁全面更强。评论提供的是需要验证的具体失败模式，不是模型内部机制的证据。也不能把“每阶段只一个事件”这种某次写作策略升级为所有镜头的硬限制。

## 5. 来源

### 官方产品与接口

- **S1** [ByteDance Seed：Introducing Seedance 2.5，2026-07-31](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
- **S2** [BytePlus ModelArk：Video Generation Tutorial，duration 参数](https://docs.byteplus.com/en/docs/modelark/video-generation-tutorial)
- **S3** [BytePlus：Seedance 2.5 Prompt Guide](https://docs.byteplus.com/en/docs/modelark/seedance-2-5-prompt-guide)
- **S4** [BytePlus：Dreamina Seedance 2.5 Series Tutorial](https://docs.byteplus.com/en/docs/modelark/seedance-2-5)
- **K1** [Kuaishou：Kling AI Launches 3.0 Model，2026-02-05](https://ir.kuaishou.com/news-releases/news-release-details/kling-ai-launches-30-model-ushering-era-where-everyone-can-be/)
- **K2** [Kling API Updates，2026-10-28／11-19 条目](https://kling.ai/document-api/updates/api)
- **K3** [Kling 4.0 User Guide，2026-11-04](https://kling.ai/quickstart/kling-4-model-user-guide)
- **K4** [Kling 4.0 Video User Manual](https://kling.ai/document-api/api/usage-guide/kling-4-0)

### 官方研究披露

- **T1** [Seedance 1.5 Pro 技术论文，arXiv:2512.13507](https://arxiv.org/abs/2512.13507)
- **T2** [Seedance 2.0 技术报告，arXiv:2604.14148](https://arxiv.org/abs/2604.14148)

### 第三方原始测试文章

- **R1** [Magnific：Seedance 2.5 prompts — 6 tests](https://www.magnific.com/blog/seedance-2-5-review/)
- **R2** [Quantslant：I tested Kling 4.0 on 10 clips](https://quantslant.com/kling-4-test/)
- **R3** [Mareel：Kling 4.0 flower-handling and camera-movement tests](https://mareel.ai/blog/kling-4-0-review)

没有原始测试材料支撑的转述、没有对应视频版本的结构猜测，以及仅给形容词或排名的推广页，未写成本系统执行依据。
