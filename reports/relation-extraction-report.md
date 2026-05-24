# DFS 实体关系重新提取报告

本报告用于审查候选关系；`reviewed` 表示人工确认关系，`derived` 表示已落入 AI 候选关系文件。

## 一、实体概览

- 资产总数：230
- 业务模块：6
- 功能点：46
- 能力域：11
- 能力：161
- 建议新增角色：6

### 建议新增角色实体

| 角色 ID | 名称 | 默认关系 | 识别词 |
|---|---|---|---|
| actor-customer | 用户 | uses | 终端用户, 用户, 客户 |
| actor-customer-service | 客服 | operates | 人工客服, 客服人员, 客服侧, 座席, 热线, 客服 |
| actor-service-center-engineer | 网点工程师 | maintains | 网点工程师, 维修工程师, 服务工程师, 网点人员, 工程师, 网点 |
| actor-operations | 运营人员 | operates | 运营人员, 平台运营, 服务运营, 运营 |
| actor-admin | 管理员 | operates | 管理员, 管理人员, 审核人员, 人工审核 |
| actor-third-party | 三方服务方 | uses | 第三方, 三方, 生态伙伴, 合作伙伴 |

## 二、关系提取概览

- 候选关系总数：285
- 已在 reviewed 中存在：207
- 已在 derived 中存在：60
- 新候选：0
- 命中过 rejected：18
- 去重合并的重复候选边：0

### 按关系类型统计

| 关系类型 | 数量 |
|---|---:|
| belongs_to | 161 |
| contains | 46 |
| depends_on | 12 |
| extends | 3 |
| maintains | 4 |
| operates | 14 |
| supports | 5 |
| uses | 40 |

### 按建议 C4 文件统计

| 建议 C4 文件 | 关系数 |
|---|---:|
| likec4/actors-function-points.c4 | 51 |
| likec4/business-modules.c4 | 46 |
| likec4/capability-dependencies.c4 | 12 |
| likec4/capability-domains.c4 | 161 |
| likec4/function-points.c4 | 15 |

## 三、角色到功能点关系

关系数：51

| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |
|---|---|---|---|---:|---|---|
| derived | actor-customer（用户） | uses | fp-cloud-precision-push（云侧精准推送） | 0.90 | 云侧精准推送 云端识别风险、人群、事件后，向目标用户推送检测、修复或说明。 # 云侧精准推送 --- ## 2.1 功能定位 云侧精准推送是： ``` 基于云端风险识别、用户圈选和运营策略，主动向目标用 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-cross-device-proactive-service（跨设备主动服务） | 0.90 | 成统一服务体验 例如： ``` 手表问题 手机提醒 PC 查看状态 小艺统一承接 ``` 用户看到的是： ``` 一个统一服务体系 ``` 而不是： ``` 每个设备各自独立 ``` --- ### （2）增强多设备协同诊断能力 例如... | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-customer-service-xiaoyi（客服小艺咨询） | 0.90 |  承接服务咨询、问题理解、诊断调度、客服链路衔接。 # 客服小艺咨询 客服小艺咨询用于承接用户服务咨询和问题描述，并在需要时衔接诊断调度或人工客服链路。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-data-protection（数据保护） | 0.90 | 数据保护 维修过程中尽量保护用户数据不丢失、不泄露。 # 数据保护 数据保护用于在维修和检测过程中尽量降低用户数据丢失、泄露和误操作风险。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-detection-repair-guidance（检测与修复引导） | 0.90 | 检测与修复引导 主动推送不只是消息展示，而是直接引导用户进入检测、修复、说明页面或客服小艺。 # 检测与修复引导 --- ## 4.1 功能定位 这是主动服务中最核心的一层。 因为： ``` 主动服务如果只 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-feedback（问题与建议） | 0.90 | 问题与建议 用户提交问题、意见、日志和反馈，进入后续闭环处理。 # 问题与建议 问题与建议用于承接用户主动反馈，并将反馈内容、日志材料和后续处理状态纳入服务闭环。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-help-service（帮助与客服） | 0.90 | 助解决入口。 # 帮助与客服 帮助与客服用于提供服务说明、自助解决入口和客服触达入口，降低用户寻找服务路径的成本。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-intelligent-operations-platform（智能运营平台） | 0.90 | 智能运营平台 支撑用户圈选、云推、触达、防打扰、运营分析和闭环管理。 # 智能运营平台 智能运营平台用于基于用户分群、事件订阅、云推触达、防打扰策略和运营分析，实现主动触达 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-log-evidence-loop（日志证据闭环） | 0.90 | 日志证据闭环 用户反馈、诊断结果、日志证据、远程处理、现场维修之间形成关联。 # 日志证据闭环 日志证据闭环用于把反馈、诊断、日志、远程处理和现场维修材料关联起来，提升 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-maintenance-mode（维修模式） | 0.90 | 维修模式 用户无需暴露隐私数据，也能支持维修人员完成检测和维修。 # 维修模式 维修模式用于在保护用户隐私的前提下，为维修人员提供必要的检测和维修能力。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-offline-data-recovery（不开机数据恢复） | 0.90 | 不开机数据恢复 在设备无法开机时，尽可能恢复或保留原有用户数据。 # 不开机数据恢复 不开机数据恢复用于在设备无法进入正常系统时，尽可能恢复或保留原有用户数据，并为后续维修处理提供数据保护路径。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-parts-authenticity-query（器件真伪查询） | 0.90 | 器件真伪查询 支持查询设备器件、维修备件的真实性。 # 器件真伪查询 器件真伪查询用于帮助用户或三方确认设备器件、维修备件的真实性。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-passwordless-maintenance（无密码维修模式） | 0.90 | 无密码维修模式 在不获取用户密码的情况下，支持必要的维修检测链路。 # 无密码维修模式 无密码维修模式用于在不获取用户密码的前提下支撑维修检测，降低隐私和信任风险。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-phone-follow-up-satisfaction（电话回访与满意度闭环） | 0.90 | 形成服务质量闭环。 # 电话回访与满意度闭环 电话回访与满意度闭环用于在问题处理完成后收集用户感知和服务质量反馈。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-progress-notification（问题进展通知） | 0.90 | 问题进展通知 用户通过问题与建议反馈后，有处理进展时主动推送给用户。 # 问题进展通知 --- ## 5.1 功能定位 问题进展通知的核心是： ``` 让用户持续感知问 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-public-opinion-risk-warning（风险预警与故障告知） | 0.90 | 风险预警与故障告知 云端识别到故障可能扩散或产生舆情时，主动给用户设备推送提醒。 # 风险预警与故障告知 --- ## 3.1 功能定位 这是： ``` 针对已识别风险、已知问题或潜在故障，主动向用户进行风险说明与服 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-remote-desktop（远程桌面） | 0.90 | 远程桌面 用户共享设备屏幕，热线客服远程查看和指导操作。 # 远程桌面 远程桌面用于在用户授权后让热线客服查看用户设备屏幕，并指导用户完成操作或问题确认。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-remote-log（远程日志） | 0.90 | 远程日志 在用户授权后采集远程日志和证据，支撑问题定位、分析和服务闭环。 # 远程日志 远程日志用于为远程诊断提供可追溯的日志材料和证据链。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-repair-status-query（维修状态查询） | 0.90 | 维修状态查询 用户或三方可以查询设备维修进展。 # 维修状态查询 维修状态查询用于面向用户或授权三方开放维修进展查询能力。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-self-diagnosis（自诊断与修复） | 0.90 | 自诊断与修复 面向用户的场景化检测、故障定位、建议生成与部分自动修复功能。 # 自诊断与修复 自诊断与修复帮助用户在本地完成基础问题检测，并在可控范围内执行修复建议。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-service-center-diagnosis（网点故障诊断） | 0.90 | 网点故障诊断 网点工程师对用户设备进行检测、定位和维修前判断。 # 网点故障诊断 网点故障诊断用于帮助工程师在维修前完成设备检测、故障定位和处理路径判断。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-service-status-visible（服务状态可见） | 0.90 | 服务状态可见 用户可以查看检测结果、维修进度、服务处理状态等。 # 服务状态可见 服务状态可见用于让用户在自助、远程、现场任意阶段查看服务处理状态。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-smart-reminder（智能提醒） | 0.90 | 智能提醒 通过弹窗、通知、实况窗等方式，在问题发生前后触达用户。 # 智能提醒 ## 1.1 功能定位 智能提醒是 DFS 主动服务体系中最基础、最靠近用户的一层能力。 其核心目标是： ``` 在用户尚未主动求助 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-sms-one-click-start（短信一键启动） | 0.90 | 短信一键启动 通过短信链接或类似方式减少用户输入验证码的操作，一键启动远程连接。 # 短信一键启动 短信一键启动用于降低用户建立远程服务连接的操作成本，通过短信链接或类似机制快速拉起远程诊断、日 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-ssd-mainboard-plug-and-play（SSD/主板即插即用） | 0.90 | SSD/主板即插即用 PC 场景下，更换 SSD 或主板后仍支持用户数据保留。 # SSD/主板即插即用 SSD/主板即插即用用于 PC 维修场景下提升硬件更换后的可用性和数据保留能力。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-third-party-xiaoyi-entry（三方拉起客服小艺） | 0.90 | 客服小艺，承接服务咨询和诊断调度。 # 三方拉起客服小艺 三方拉起客服小艺用于让三方应用把用户服务诉求转入客服小艺链路。 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-user-feedback-loop（用户反馈闭环） | 0.90 | 用户反馈闭环 用户提交问题后，后续能看到进展、处理结果或被主动回访。 # 用户反馈闭环 用户反馈闭环用于让用户提交的问题进入可追踪、可处理、可回访的服务流 | likec4/actors-function-points.c4 |
| derived | actor-customer（用户） | uses | fp-xiaoyi-entry（有问题找小艺） | 0.90 | 有问题找小艺 用户通过小艺发起问题求助，小艺完成问题理解、意图识别和诊断调度。 # 有问题找小艺 “有问题找小艺”是用户问题求助入口，用于承接自然语言描述、问题理解、诊 | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-cross-device-proactive-service（跨设备主动服务） | 0.75 | 点 包括： ``` 穿戴跨设备云侧精准推送 PC 主动提醒 PC 小工具服务引导 穿戴接入客服小艺 PC 接入客服小艺 多设备协同检测提醒 跨设备状态同步 ``` | likec4/actors-function-points.c4 |
| derived | actor-customer-service（客服） | operates | fp-customer-service-xiaoyi（客服小艺咨询） | 0.90 | 。 # 客服小艺咨询 客服小艺咨询用于承接用户服务咨询和问题描述，并在需要时衔接诊断调度或人工客服链路。 | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-detection-repair-guidance（检测与修复引导） | 0.75 | ### （3）提升自助解决率 这是最核心的业务价值之一。 因为： ``` 自助解决率越高 热线压力越小 现场服务压力越小 ``` --- ## 4.3 典型功能点 包括： ``` 一键进入检测 一键进入修复 一键进入客服小艺 进入 H... | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-help-service（帮助与客服） | 0.75 | 帮助与客服 提供帮助内容、客服入口、自助解决入口。 # 帮助与客服 帮助与客服用于提供服务说明、自助解决入口和客服触达入口，降低用户寻找服务路径的成本。 | likec4/actors-function-points.c4 |
| derived | actor-customer-service（客服） | operates | fp-multi-device-remote-collaboration（多设备远程协同） | 0.75 | 入远程协同链路。 # 多设备远程协同 多设备远程协同用于支持多个终端同时进入服务链路，帮助客服跨设备理解问题和指导处理。 | likec4/actors-function-points.c4 |
| derived | actor-customer-service（客服） | operates | fp-multi-device-screen-sharing（多设备屏幕共享） | 0.75 | 多设备屏幕共享 一个验证码接入多台设备，热线客服可同时查看多个设备桌面。 # 多设备屏幕共享 多设备屏幕共享用于让热线客服在同一服务会话中查看多台设备桌面，提高跨设备问题定位效率。 | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-progress-notification（问题进展通知） | 0.75 | ``` 这本质上是： ``` 服务可信化 ``` --- ### （3）降低重复咨询 很多热线压力来自： ``` 用户重复追问进度 ``` 主动通知后： ``` 热线咨询量会下降 ``` --- ## 5.3 典型功能点 包括： ``... | likec4/actors-function-points.c4 |
| derived | actor-customer-service（客服） | operates | fp-remote-desktop（远程桌面） | 0.75 | 远程桌面 用户共享设备屏幕，热线客服远程查看和指导操作。 # 远程桌面 远程桌面用于在用户授权后让热线客服查看用户设备屏幕，并指导用户完成操作或问题确认。 | likec4/actors-function-points.c4 |
| derived | actor-customer-service（客服） | operates | fp-remote-diagnosis-repair（远程诊断与修复） | 0.75 | 远程诊断与修复 热线或远程服务人员远程触发诊断、分析问题并执行修复动作。 # 远程诊断与修复 远程诊断与修复用于帮助远程服务人员完成问题定位、诊断分析和可控修复动作。 | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-smart-reminder（智能提醒） | 0.75 | 能够提前提醒： ``` 问题可能在用户感知前被解决 ``` 从而减少： ``` 用户投诉 热线进线 设备返修 舆情风险 ``` --- ### （2）降低用户求助成本 传统模式： ``` 用户发现问题 → 用户自己分析 → 用户找入口... | likec4/actors-function-points.c4 |
| rejected | actor-customer-service（客服） | operates | fp-third-party-xiaoyi-entry（三方拉起客服小艺） | 0.75 | 三方拉起客服小艺 允许三方应用拉起客服小艺，承接服务咨询和诊断调度。 # 三方拉起客服小艺 三方拉起客服小艺用于让三方应用把用户服务诉求转入客服小艺链路。 | likec4/actors-function-points.c4 |
| derived | actor-operations（运营人员） | operates | fp-cloud-precision-push（云侧精准推送） | 0.75 | 送 --- ## 2.1 功能定位 云侧精准推送是： ``` 基于云端风险识别、用户圈选和运营策略，主动向目标用户推送服务消息。 ``` 它的核心特点： ``` 云侧识别 精准圈选 规模化触达 运营驱动 ``` 它不是简单的 PUSH... | likec4/actors-function-points.c4 |
| derived | actor-operations（运营人员） | operates | fp-intelligent-operations-platform（智能运营平台） | 0.75 | 智能运营平台 支撑用户圈选、云推、触达、防打扰、运营分析和闭环管理。 # 智能运营平台 智能运营平台用于基于用户分群、事件订阅、云推触达、防打扰策略和运营分析 | likec4/actors-function-points.c4 |
| rejected | actor-operations（运营人员） | operates | fp-smart-reminder（智能提醒） | 0.75 | ： ``` 端侧触达入口 ``` 而： ``` 云侧精准推送 ``` 更偏： ``` 云侧运营与批量触达 ``` 两者关系： ``` 智能提醒 = 本地实时主动服务 云侧精准推送 = 云端运营主动服务 ``` | likec4/actors-function-points.c4 |
| derived | actor-service-center-engineer（网点工程师） | maintains | fp-offline-boot-diagnosis（不开机诊断） | 0.90 | ，仍能进行一定程度的故障判断。 # 不开机诊断 不开机诊断用于在设备无法进入正常系统时，为网点工程师提供基础故障判断依据。 | likec4/actors-function-points.c4 |
| derived | actor-service-center-engineer（网点工程师） | maintains | fp-one-click-upgrade（一键升级） | 0.75 | 一键升级 网点或服务工具对设备进行版本升级、回退或跨版本升级。 # 一键升级 一键升级用于在网点或服务工具中降低版本升级、回退和跨版本升级的操作复杂度。 | likec4/actors-function-points.c4 |
| derived | actor-service-center-engineer（网点工程师） | maintains | fp-service-center-diagnosis（网点故障诊断） | 0.90 | 网点故障诊断 网点工程师对用户设备进行检测、定位和维修前判断。 # 网点故障诊断 网点故障诊断用于帮助工程师在维修前完成设备检测、故障定位和处理路径判断。 | likec4/actors-function-points.c4 |
| derived | actor-service-center-engineer（网点工程师） | maintains | fp-service-tool-harmonyos（网点工具鸿蒙化） | 0.75 | 网点工具鸿蒙化 将网点服务工具适配或迁移到鸿蒙体系。 # 网点工具鸿蒙化 网点工具鸿蒙化用于推动现场服务工具适配鸿蒙体系，提升工具长期演进能力。 | likec4/actors-function-points.c4 |
| derived | actor-third-party（三方服务方） | uses | fp-parts-authenticity-query（器件真伪查询） | 0.90 | 伪查询 支持查询设备器件、维修备件的真实性。 # 器件真伪查询 器件真伪查询用于帮助用户或三方确认设备器件、维修备件的真实性。 | likec4/actors-function-points.c4 |
| derived | actor-third-party（三方服务方） | uses | fp-repair-status-query（维修状态查询） | 0.90 | 维修状态查询 用户或三方可以查询设备维修进展。 # 维修状态查询 维修状态查询用于面向用户或授权三方开放维修进展查询能力。 | likec4/actors-function-points.c4 |
| derived | actor-third-party（三方服务方） | uses | fp-third-party-diagnosis-access（三方故障诊断接入） | 0.90 | 三方故障诊断接入 未来三方可进一步接入 DFS 故障诊断能力。 # 三方故障诊断接入 三方故障诊断接入用于面向生态伙伴开放受控的 DFS 故障诊断能力。 | likec4/actors-function-points.c4 |
| derived | actor-third-party（三方服务方） | uses | fp-third-party-service-info-open（三方服务信息开放） | 0.90 | 三方服务信息开放 向三方开放维修状态、器件真伪等服务信息查询。 # 三方服务信息开放 三方服务信息开放用于向授权三方开放维修状态、器件真伪等服务信息查询能 | likec4/actors-function-points.c4 |
| derived | actor-third-party（三方服务方） | uses | fp-third-party-xiaoyi-entry（三方拉起客服小艺） | 0.90 | 三方拉起客服小艺 允许三方应用拉起客服小艺，承接服务咨询和诊断调度。 # 三方拉起客服小艺 三方拉起客服小艺用于让三方应用把用户服务诉求转入客服小艺链路。 | likec4/actors-function-points.c4 |

## 四、业务模块到功能点关系

关系数：46

| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |
|---|---|---|---|---:|---|---|
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-log-evidence-loop（日志证据闭环） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-parts-authenticity-query（器件真伪查询） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-phone-follow-up-satisfaction（电话回访与满意度闭环） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-repair-status-query（维修状态查询） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-service-status-visible（服务状态可见） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-feedback-status（反馈闭环与服务状态场景） | contains | fp-user-feedback-loop（用户反馈闭环） | 1.00 | frontmatter.business_module: bm-feedback-status | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-customer-service-xiaoyi（客服小艺咨询） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-feedback（问题与建议） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-help-service（帮助与客服） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-scenario-solution（场景化解决方案） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-self-diagnosis（自诊断与修复） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-intelligent-self-service（智能自服务场景） | contains | fp-xiaoyi-entry（有问题找小艺） | 1.00 | frontmatter.business_module: bm-intelligent-self-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-data-protection（数据保护） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-maintenance-mode（维修模式） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-offline-boot-diagnosis（不开机诊断） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-offline-data-recovery（不开机数据恢复） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-one-click-upgrade（一键升级） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-passwordless-maintenance（无密码维修模式） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-pc-wearable-tap-connect（PC 与穿戴碰一碰连接） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-refurbish-code（改制改号） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-service-center-diagnosis（网点故障诊断） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-service-tool-harmonyos（网点工具鸿蒙化） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-onsite-maintenance-service（现场维修服务场景） | contains | fp-ssd-mainboard-plug-and-play（SSD/主板即插即用） | 1.00 | frontmatter.business_module: bm-onsite-maintenance-service | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-asset-as-code-governance（资产即代码治理） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-capability-asset-management（能力资产管理） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-diagnosis-template-management（诊断模板管理） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-intelligent-operations-platform（智能运营平台） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-log-task-management（日志采集任务管理） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-plus8-capability-reuse（+8 能力复用） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-third-party-diagnosis-access（三方故障诊断接入） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-third-party-service-info-open（三方服务信息开放） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-third-party-xiaoyi-entry（三方拉起客服小艺） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-platform-ecosystem（平台与生态开放场景） | contains | fp-unified-diagnosis-platform（统一诊断平台） | 1.00 | frontmatter.business_module: bm-platform-ecosystem | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-cloud-precision-push（云侧精准推送） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-cross-device-proactive-service（跨设备主动服务） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-detection-repair-guidance（检测与修复引导） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-progress-notification（问题进展通知） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-public-opinion-risk-warning（风险预警与故障告知） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-proactive-service（主动服务场景） | contains | fp-smart-reminder（智能提醒） | 1.00 | frontmatter.business_module: bm-proactive-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-multi-device-remote-collaboration（多设备远程协同） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-multi-device-screen-sharing（多设备屏幕共享） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-remote-desktop（远程桌面） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-remote-diagnosis-repair（远程诊断与修复） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-remote-log（远程日志） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-remote-service-continuity（远程服务连续链路） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |
| reviewed | bm-remote-collaboration-service（远程协同服务场景） | contains | fp-sms-one-click-start（短信一键启动） | 1.00 | frontmatter.business_module: bm-remote-collaboration-service | likec4/business-modules.c4 |

## 五、功能点相关关系

关系数：15

| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |
|---|---|---|---|---:|---|---|
| rejected | fp-cross-device-proactive-service（跨设备主动服务） | depends_on | cap-diagnosis-multi-device-joint-diagnosis（多设备联合诊断能力） | 0.90 | 理 ``` --- ### （3）体现 DFS 平台化能力 这一能力会大量依赖： ``` 多设备联合诊断能力 分布式通信货架 统一账号体系 跨设备消息路由 ``` 是 DFS 平台化的重要体现。 --- ## 6.3 典型功能点 包括... | likec4/function-points.c4 |
| derived | fp-cross-device-proactive-service（跨设备主动服务） | depends_on | cap-plus8-multi-device-joint-diagnosis（多设备联合诊断能力） | 0.90 | 理 ``` --- ### （3）体现 DFS 平台化能力 这一能力会大量依赖： ``` 多设备联合诊断能力 分布式通信货架 统一账号体系 跨设备消息路由 ``` 是 DFS 平台化的重要体现。 --- ## 6.3 典型功能点 包括... | likec4/function-points.c4 |
| rejected | fp-cross-device-proactive-service（跨设备主动服务） | uses | fp-cloud-precision-push（云侧精准推送） | 0.75 |  DFS 平台化的重要体现。 --- ## 6.3 典型功能点 包括： ``` 穿戴跨设备云侧精准推送 PC 主动提醒 PC 小工具服务引导 穿戴接入客服小艺 PC 接入客服小艺 多设备协同检测提醒 跨设备状态同步 ``` | likec4/function-points.c4 |
| derived | fp-detection-repair-guidance（检测与修复引导） | depends_on | cap-diagnosis-edge-cloud-joint-diagnosis（端云联合诊断能力） | 0.90 |  这一功能点会大量依赖： ``` 诊断编排与执行能力 故障树引擎能力 场景化解决方案能力 端云联合诊断能力 ``` 它是： ``` 主动服务与DFS 诊断平台 ``` 之间的重要连接点。 | likec4/function-points.c4 |
| rejected | fp-detection-repair-guidance（检测与修复引导） | depends_on | cap-diagnosis-orchestration（诊断编排与执行能力） | 0.90 |  ``` --- ## 4.4 与 DFS 诊断平台关系 这一功能点会大量依赖： ``` 诊断编排与执行能力 故障树引擎能力 场景化解决方案能力 端云联合诊断能力 ``` 它是： ``` 主动服务与DFS 诊断平台 ``` 之间的重要... | likec4/function-points.c4 |
| derived | fp-detection-repair-guidance（检测与修复引导） | depends_on | cap-diagnosis-scenario-solution（场景化解决方案能力） | 0.90 | DFS 诊断平台关系 这一功能点会大量依赖： ``` 诊断编排与执行能力 故障树引擎能力 场景化解决方案能力 端云联合诊断能力 ``` 它是： ``` 主动服务与DFS 诊断平台 ``` 之间的重要连接点。 | likec4/function-points.c4 |
| derived | fp-detection-repair-guidance（检测与修复引导） | depends_on | cap-fault-tree-engine（故障树引擎能力） | 0.90 | # 4.4 与 DFS 诊断平台关系 这一功能点会大量依赖： ``` 诊断编排与执行能力 故障树引擎能力 场景化解决方案能力 端云联合诊断能力 ``` 它是： ``` 主动服务与DFS 诊断平台 ``` 之间的重要连接点。 | likec4/function-points.c4 |
| rejected | fp-detection-repair-guidance（检测与修复引导） | depends_on | fp-scenario-solution（场景化解决方案） | 0.75 | DFS 诊断平台关系 这一功能点会大量依赖： ``` 诊断编排与执行能力 故障树引擎能力 场景化解决方案能力 端云联合诊断能力 ``` 它是： ``` 主动服务与DFS 诊断平台 ``` 之间的重要连接点。 | likec4/function-points.c4 |
| derived | fp-offline-data-recovery（不开机数据恢复） | extends | fp-data-protection（数据保护） | 0.75 | 机数据恢复用于在设备无法进入正常系统时，尽可能恢复或保留原有用户数据，并为后续维修处理提供数据保护路径。 | likec4/function-points.c4 |
| derived | fp-passwordless-maintenance（无密码维修模式） | supports | fp-maintenance-mode（维修模式） | 0.75 | 无密码维修模式 在不获取用户密码的情况下，支持必要的维修检测链路。 # 无密码维修模式 无密码维修模式用于在不获取用户密码的前提下支撑维修检测，降低隐私和信任风险。 | likec4/function-points.c4 |
| derived | fp-progress-notification（问题进展通知） | uses | fp-feedback（问题与建议） | 0.75 | 问题进展通知 用户通过问题与建议反馈后，有处理进展时主动推送给用户。 # 问题进展通知 --- ## 5.1 功能定位 问题进展通知的核心是： ``` 让用户持续感知问题正在被处理。 | likec4/function-points.c4 |
| derived | fp-remote-service-continuity（远程服务连续链路） | uses | fp-remote-desktop（远程桌面） | 0.75 | 远程服务连续链路 将远程诊断、远程日志、远程桌面、修复动作串成一条完整服务链路。 # 远程服务连续链路 远程服务连续链路用于把远程诊断、日志采集、桌面协同和修复动作串联起来，减少服务过程断点。 | likec4/function-points.c4 |
| derived | fp-remote-service-continuity（远程服务连续链路） | uses | fp-remote-log（远程日志） | 0.75 | 远程服务连续链路 将远程诊断、远程日志、远程桌面、修复动作串成一条完整服务链路。 # 远程服务连续链路 远程服务连续链路用于把远程诊断、日志采集、桌面协同和修复动作串联起来，减少服务过程断 | likec4/function-points.c4 |
| rejected | fp-smart-reminder（智能提醒） | uses | fp-cloud-precision-push（云侧精准推送） | 0.75 |  1.4 与其他功能点关系 智能提醒更多是： ``` 端侧触达入口 ``` 而： ``` 云侧精准推送 ``` 更偏： ``` 云侧运营与批量触达 ``` 两者关系： ``` 智能提醒 = 本地实时主动服务 云侧精准推送 = 云端运营... | likec4/function-points.c4 |
| derived | fp-smart-reminder（智能提醒） | uses | fp-help-service（帮助与客服） | 0.75 | 进入哪里 ``` 包括： ``` 进入智能检测 进入修复流程 进入客服小艺（待实现） 进入帮助与客服（待实现） ``` --- ## 1.4 与其他功能点关系 智能提醒更多是： ``` 端侧触达入口 ``` 而： ``` 云侧精准推送... | likec4/function-points.c4 |

## 六、能力到能力域关系

关系数：161

| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |
|---|---|---|---|---:|---|---|
| reviewed | cap-diagnosis-ai-log-analysis（AI 日志分析能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-atomic-capability-invocation（原子能力调用能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-dispatch（诊断调度能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-edge-cloud-joint-diagnosis（端云联合诊断能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-evidence-association（诊断证据关联能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-multi-device-joint-diagnosis（多设备联合诊断能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-orchestration（诊断编排与执行能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-recommendation-generation（诊断建议生成能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-result-generation（诊断结果生成能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-scenario-solution（场景化解决方案能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-template-gray-release（诊断模板灰度能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-template-management（诊断模板管理能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-diagnosis-template-rollback（诊断模板回滚能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-data-boundary-control（数据边界控制能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-invocation-audit（调用审计能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-open-api-auth（开放接口鉴权能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-open-capability-permission-control（开放能力权限控制能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-parts-authenticity-open（器件真伪查询开放能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-privacy-compliance-protection（隐私合规保护能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-repair-status-open（设备维修状态开放能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-third-party-diagnosis-access（三方诊断能力接入能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-third-party-service-consultation（三方服务咨询承接能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-third-party-service-info-query（三方服务信息查询能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-trusted-service-verification（服务可信校验能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-ecosystem-xiaoyi-open（客服小艺开放能力） | belongs_to | cd-ecosystem-trusted-service（生态开放与服务可信能力域） | 1.00 | frontmatter.capability_domain: cd-ecosystem-trusted-service | likec4/capability-domains.c4 |
| reviewed | cap-fault-tree-engine（故障树引擎能力） | belongs_to | cd-diagnosis（诊断编排与故障定位能力域） | 1.00 | frontmatter.capability_domain: cd-diagnosis | likec4/capability-domains.c4 |
| reviewed | cap-governance-ai-relation-derivation（AI 辅助关系推导能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-asset-modeling（能力资产建模能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-domain-management（能力域管理能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-relation-governance（能力关系治理能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-reuse-metrics（能力复用度量能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-tag-management（能力标签管理能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-capability-view-generation（能力视图生成能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-cloud-configuration（云配置能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-gray-release（灰度发布能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-human-review-publishing（人工审核与发布能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-metrics-measurement（指标度量能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-permission-audit（权限与审计能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-platform-monitoring（平台运行监控能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-plugin-on-demand-loading（插件化与按需加载能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-rollback（回滚能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-scenario-coverage-metrics（场景覆盖度度量能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-template-lifecycle-management（模板生命周期管理能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-governance-version-compatibility-management（版本兼容管理能力） | belongs_to | cd-platform-engineering-governance（平台工程与能力治理能力域） | 1.00 | frontmatter.capability_domain: cd-platform-engineering-governance | likec4/capability-domains.c4 |
| reviewed | cap-log-analysis（日志分析能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-app-log-collection（应用日志采集能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-base-collection-package（基础采集套餐能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-business-collection-package（业务采集套餐能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-collection（日志采集与证据链能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-collection-scope-management（采集范围管理能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-collection-status-tracking（日志采集状态追踪能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-compress-packaging（日志压缩与打包能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-desensitization-privacy（日志脱敏与隐私保护能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-diagnosis-evidence-association（诊断证据关联能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-evidence-chain-generation（证据链生成能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-evidence-loop（日志证据闭环能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-feedback-evidence-association（反馈证据关联能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-harmonyos-in-lake-log-collection（湖内日志采集能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-remote-log-collection（远程日志采集能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-system-log-collection（系统日志采集能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-task-management（日志采集任务管理能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-log-upload（日志上传能力） | belongs_to | cd-log-evidence（日志采集与证据链能力域） | 1.00 | frontmatter.capability_domain: cd-log-evidence | likec4/capability-domains.c4 |
| reviewed | cap-onsite-cross-package-upgrade-rollback（跨包升级与回退能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-data-protection（数据保护能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-data-recovery（数据恢复能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-maintenance-mode（维修模式能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-maintenance-permission-control（维修权限控制能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-maintenance-result-verification（维修结果验证能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-maintenance-status-reporting（维修过程状态回传能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-offline-boot-diagnosis（不开机诊断能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-one-click-upgrade（一键升级能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-passwordless-maintenance（无密码维修模式能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-read-without-decompress（不解压读取能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-refurbish-code（改制改号能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-service-center-diagnosis（网点故障诊断能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-service-tool-harmonyos（网点工具鸿蒙化能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-ssd-mainboard-data-retention（SSD / 主板更换数据保留能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-upgrade-package-management（升级包管理能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-upgrade-package-shared-storage（升级包共享存储能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-onsite-upgrade-transfer-optimization（升级包传输优化能力） | belongs_to | cd-onsite-trusted-repair（现场维修与可信维修能力域） | 1.00 | frontmatter.capability_domain: cd-onsite-trusted-repair | likec4/capability-domains.c4 |
| reviewed | cap-plus8-capability-reuse（+8 设备能力复用能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-cross-device-diagnosis-dispatch（跨设备诊断调度能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-cross-device-message-routing（跨设备消息路由能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-cross-device-service-entry（跨设备服务入口能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-device-capability-adaptation（设备能力差异适配能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-distributed-communication-shelf（分布式通信货架能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-multi-device-association（多设备关联能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-multi-device-collaborative-detection-reminder（多设备协同检测提醒能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-multi-device-identification（多设备识别能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-multi-device-joint-diagnosis（多设备联合诊断能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-multi-device-remote-collaboration（多设备远程协同能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-pc-utility（PC 小工具能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-pc-xiaoyi-access（PC 接小艺能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-wearable-cross-device-cloud-push（穿戴跨设备云侧精准推送能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-plus8-wearable-xiaoyi-access（穿戴接小艺能力） | belongs_to | cd-multi-device-plus8（多设备与 +8 能力复用能力域） | 1.00 | frontmatter.capability_domain: cd-multi-device-plus8 | likec4/capability-domains.c4 |
| reviewed | cap-proactive-anti-disturbance-control（防打扰控制能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-batch-issue-recognition（批量问题识别能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-cloud-event-recognition（云侧事件识别能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-cross-device-message-routing（跨设备消息路由能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-fault-risk-recognition（故障风险识别能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-impact-scope-assessment（影响范围评估能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-local-event-sensing（本地事件感知能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-message-delivery（消息触达能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-message-display（消息展示能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-message-orchestration（消息编排能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-operations-effect-analysis（运营效果分析能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-precision-touch-strategy（精准触达策略能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-progress-notification（问题进展通知能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-public-opinion-risk-recognition（舆情风险识别能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-user-device-targeting（用户与设备圈选能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-proactive-user-protection（用户保护能力） | belongs_to | cd-proactive-touch（主动感知与智能触达能力域） | 1.00 | frontmatter.capability_domain: cd-proactive-touch | likec4/capability-domains.c4 |
| reviewed | cap-remote-agent-collaboration-workbench（客服侧协同工作台能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-connection-auth（远程连接鉴权能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-desktop（远程桌面能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-diagnosis（远程诊断能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-log（远程日志能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-multi-device-remote-association（多设备远程关联能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-multi-device-screen-sharing（多设备屏幕共享能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-processing-record（远程处理记录能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-repair（远程修复能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-service-continuity（远程服务连续链路能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-session-management（远程会话管理能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-remote-sms-one-click-start（短信一键启动能力） | belongs_to | cd-remote-collaboration（远程协同服务能力域） | 1.00 | frontmatter.capability_domain: cd-remote-collaboration | likec4/capability-domains.c4 |
| reviewed | cap-repair-action-orchestration（修复动作编排能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-config-repair（配置修复能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-failure-to-human（修复失败转人工能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-failure-to-onsite（修复失败转现场能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-guided-repair（用户引导修复能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-loop-analysis（修复闭环分析能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-one-click-repair（一键修复能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-parameter-repair（参数修复能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-plan-matching（修复方案匹配能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-remote-assisted-repair（远程协助修复能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-result-verification（修复结果验证能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-risk-control（修复风险控制能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-repair-status-reporting（修复状态回传能力） | belongs_to | cd-repair-closure（修复执行与结果闭环能力域） | 1.00 | frontmatter.capability_domain: cd-repair-closure | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-card-display（服务卡片展示能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-cross-device-access（跨端服务入口接入能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-intent-understanding（问题意图理解能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-knowledge-qa（服务知识问答能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-multi-turn-clarification（多轮问题澄清能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-routing（服务入口路由能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-smart-dispatch（智能服务调度能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-third-party-launch（三方拉起服务入口能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-unified-entry（统一服务入口承接能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-service-entry-xiaoyi-launch（客服小艺拉起能力） | belongs_to | cd-service-entry-interaction（服务入口与智能交互能力域） | 1.00 | frontmatter.capability_domain: cd-service-entry-interaction | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-classification-dispatch（反馈分类与分发能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-diagnosis-association（反馈与诊断关联能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-intake（用户反馈受理能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-log-association（反馈与日志关联能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-repair-association（反馈与维修关联能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-feedback-status-management（反馈状态管理能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-issue-progress-tracking（问题进展跟踪能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-parts-authenticity-query（器件真伪查询能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-phone-follow-up（电话回访能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-progress-notification（问题进展通知能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-repair-status-query（维修状态查询能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-satisfaction-loop（满意度闭环能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-service-loop-analysis（服务闭环分析能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-service-status-visibility（服务状态可见能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |
| reviewed | cap-status-user-self-service-status-view（用户主动查看能力） | belongs_to | cd-status-feedback（状态可见与反馈闭环能力域） | 1.00 | frontmatter.capability_domain: cd-status-feedback | likec4/capability-domains.c4 |

## 七、能力间依赖关系

关系数：12

| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |
|---|---|---|---|---:|---|---|
| derived | cap-diagnosis-ai-log-analysis（AI 日志分析能力） | depends_on | cap-log-analysis（日志分析能力） | 0.80 | AI 日志分析能力 对采集日志进行 AI 分析，辅助生成诊断结论。 # AI 日志分析能力 AI 日志分析能力用于对采集日志进行 AI 分析，辅助生成诊断结论，可被多个 | likec4/capability-dependencies.c4 |
| rejected | cap-diagnosis-evidence-association（诊断证据关联能力） | uses | cap-log-diagnosis-evidence-association（诊断证据关联能力） | 0.80 | 诊断证据关联能力 将检测项、日志、规则命中情况与诊断结论关联起来。 # 诊断证据关联能力 诊断证据关联能力用于将检测项、日志、规则命中情况与诊断结论关联起来，可被多个 | likec4/capability-dependencies.c4 |
| rejected | cap-diagnosis-multi-device-joint-diagnosis（多设备联合诊断能力） | supports | cap-plus8-multi-device-joint-diagnosis（多设备联合诊断能力） | 0.80 | 多设备联合诊断能力 支持多个设备之间联合检测和问题定位。 # 多设备联合诊断能力 多设备联合诊断能力用于支持多个设备之间联合检测和问题定位，可被多个 DFS 功能点复用 | likec4/capability-dependencies.c4 |
| rejected | cap-diagnosis-template-rollback（诊断模板回滚能力） | supports | cap-governance-rollback（回滚能力） | 0.80 | 诊断模板回滚能力 诊断规则异常时支持快速回滚。 # 诊断模板回滚能力 诊断模板回滚能力用于诊断规则异常时支持快速回滚，可被多个 DFS 功能点复用、治理和度量。 | likec4/capability-dependencies.c4 |
| derived | cap-log-diagnosis-evidence-association（诊断证据关联能力） | extends | cap-diagnosis-evidence-association（诊断证据关联能力） | 0.80 | 诊断证据关联能力 将日志证据与检测项、故障结论关联。 # 诊断证据关联能力 诊断证据关联能力用于将日志证据与检测项、故障结论关联，可被多个 DFS 功能点复用、治理和 | likec4/capability-dependencies.c4 |
| derived | cap-onsite-passwordless-maintenance（无密码维修模式能力） | depends_on | cap-onsite-maintenance-mode（维修模式能力） | 0.80 | 无密码维修模式能力 用户无需提供锁屏密码即可完成部分维修操作。 # 无密码维修模式能力 无密码维修模式能力用于用户无需提供锁屏密码即可完成部分维修操作，可被多个 DFS | likec4/capability-dependencies.c4 |
| derived | cap-plus8-cross-device-diagnosis-dispatch（跨设备诊断调度能力） | depends_on | cap-diagnosis-dispatch（诊断调度能力） | 0.80 | 跨设备诊断调度能力 根据问题场景调度多个设备共同参与诊断。 # 跨设备诊断调度能力 跨设备诊断调度能力用于根据问题场景调度多个设备共同参与诊断，可被多个 DFS 功能点 | likec4/capability-dependencies.c4 |
| rejected | cap-plus8-cross-device-message-routing（跨设备消息路由能力） | supports | cap-proactive-cross-device-message-routing（跨设备消息路由能力） | 0.80 | 跨设备消息路由能力 将服务消息发送到最适合承接的设备。 # 跨设备消息路由能力 跨设备消息路由能力用于将服务消息发送到最适合承接的设备，可被多个 DFS 功能点复用、治 | likec4/capability-dependencies.c4 |
| derived | cap-plus8-multi-device-joint-diagnosis（多设备联合诊断能力） | depends_on | cap-diagnosis-multi-device-joint-diagnosis（多设备联合诊断能力） | 0.80 | 多设备联合诊断能力 多个设备联合采集状态、执行检测、定位问题。 # 多设备联合诊断能力 多设备联合诊断能力用于多个设备联合采集状态、执行检测、定位问题，可被多个 DFS | likec4/capability-dependencies.c4 |
| rejected | cap-proactive-cross-device-message-routing（跨设备消息路由能力） | supports | cap-plus8-cross-device-message-routing（跨设备消息路由能力） | 0.80 | 跨设备消息路由能力 支持将服务消息从一个设备路由到另一个设备，例如穿戴问题推送到手机。 # 跨设备消息路由能力 跨设备消息路由能力用于支持将服务消息从一个设备路由到另一 | likec4/capability-dependencies.c4 |
| derived | cap-proactive-progress-notification（问题进展通知能力） | depends_on | cap-status-progress-notification（问题进展通知能力） | 0.80 | 问题进展通知能力 在问题受理、分析、修复、完成等阶段主动通知用户。 # 问题进展通知能力 问题进展通知能力用于在问题受理、分析、修复、完成等阶段主动通知用户，可被多个 | likec4/capability-dependencies.c4 |
| rejected | cap-status-progress-notification（问题进展通知能力） | extends | cap-proactive-progress-notification（问题进展通知能力） | 0.80 | 问题进展通知能力 将问题处理进展主动通知用户。 # 问题进展通知能力 问题进展通知能力用于将问题处理进展主动通知用户，可被多个 DFS 功能点复用、治理和度量。 | likec4/capability-dependencies.c4 |

## 八、其他全局关系

关系数：0

暂无。

## 九、失效 reviewed 关系

暂无。

## 十、建议落地顺序

1. 先人工审查 `status = new` 且置信度不低于 0.80 的角色-功能点、功能点-能力关系。
2. 将确认后的关系写入 `relations/derived-relations.yaml` 或迁移到 `relations/reviewed-relations.yaml`。
3. 再扩展资产类型 `actor` 与关系类型 `operates`、`maintains` 的校验规则。
4. 最后改造 `scripts/gen_likec4.py`，输出 `actors-function-points.c4` 等拆分文件。
