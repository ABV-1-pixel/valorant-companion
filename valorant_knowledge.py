# -*- coding: utf-8 -*-
"""无畏契约静态知识库（v1）。

内容基于当前版本整理，英雄/地图/枪械的中文译名与数值请以游戏内最新版本为准。
后续每个赛季手动更新本文件即可，无需改动主程序。
"""

KNOWLEDGE_SECTIONS = {
    "英雄与定位": """无畏契约英雄按职责分四类：
- 决斗者（Duelist）：负责进点、对枪、拿首杀。代表：Jett 捷风、Reyna 蕾娜、Raze 雷兹、Phoenix 菲尼克斯、Neon 霓虹、Yoru 夜露、Iso 一决。
- 先锋（Initiator）：负责拿信息、帮队友开路。代表：Sova 猎枭、Skye 斯凯、KAY/O 凯欧、Fade 菲德、Gekko 盖可、Breach 铁臂。
- 控场（Controller）：负责封烟分割战场、切断枪线。代表：Brimstone 布林斯通、Viper 蝰蛇、Omen 欧门、Astra 阿斯特拉、Harbor 港湾、Clove 克洛芙。
- 哨兵（Sentinel）：负责守点、架枪、布置防守道具。代表：Sage 贤者、Cypher 奇乐、Killjoy 凯乔、Chamber 尚勃勒、Deadlock 绮罗。
常用英雄要点：Jett 机动性强适合打先手；Reyna 吃枪法，击杀后可回血/隐身；Sage 能回血、复活队友；Cypher 用摄像头和绊线控图拿信息；Sova 用侦察箭和无人机探点。""",

    "地图": """主流地图：Ascent 亚海悬城、Bind 隐世修所、Haven、Split 裂隙、Icebox、Breeze 微风岛屿、Fracture 裂变峡谷、Pearl 深海明珠、Lotus 莲花古城、Sunset 日落之城、Abyss 深渊。
每张图基本都有 A/B 两个下包点（Haven 有三个点）。新学一张图时，先记点位叫法、常规进攻路线和防守站位。""",

    "枪械与经济": """枪械大致分：手枪、冲锋枪、步枪、狙击、霰弹枪。
- 步枪：Phantom 幻影（带消音、弹道稳）、Vandal（伤害高，适合远距离一枪爆头）。
- 狙击：Operator（大狙，打身体基本一枪）、Marshal（轻狙）。
- 冲锋枪：Spectre、Stinger，近战和 eco 局常用。
- 手枪：Classic、Ghost、Sheriff，eco 局保经济用。
- 霰弹枪：Judge，贴脸近战强。
经济机制：赢回合钱多，输回合钱少但有连败补偿。eco 局 = 省钱只买基础装备；半起 = 花部分钱赌一把；满起 = 买齐步枪/狙、重甲和技能。护甲分轻甲(25)和重甲(50)，满起局一般都买重甲。""",

    "常用术语": """eco：经济局，省钱。干拉：不做道具直接对枪。补枪：队友阵亡后马上跟上击杀。爆头线：预瞄头部高度的准星位置。脚步/静步：跑动有声音，静步不发声。timing：抓敌人换弹/收道具/转头的时机。peek：探头看信息或对枪。one tap：一枪爆头。clutch 残局：只剩自己打多人的局面。rotate 转点：进攻方或防守方换点。double swing 双拉：两人同时出点打交叉火力。plant 下包 / defuse 拆包（拆包要读条）。""",

    "基础战术": """进攻：先控图拿信息，用烟雾封关键枪线，先锋道具清点，决斗者先手进点，下包后守包。
防守：分点站位，听脚步和道具判断进攻方向，该回防就快速转点，经济劣势时别乱前压。
沟通：报点要简短清晰（位置+敌人+大概血量），阵亡后先报信息和敌人动向。
心态：残局别慌，经济劣势可以抱团打交叉，连胜后别浪。""",
}


def build_knowledge_context():
    parts = []
    for title, body in KNOWLEDGE_SECTIONS.items():
        parts.append(f"【{title}】\n{body.strip()}")
    return "\n\n".join(parts)
