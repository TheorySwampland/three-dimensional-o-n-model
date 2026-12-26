# 薄壳分隔与第一轮得分

以下为三维自由 XY 在 $\beta_\chi$ 的条件推导，待复核。统一假设[非零全格距极限 W](../normalization.md)和[有限自由环的固定剂量检验 U](../winding/replace.md)。这两项尚未无条件取得。记 $q=2\Delta\in(1,3/2)$。

| 编号 | 结果 | 上游与适用范围 |
|---|---|---|
| M1 | [任意长宽比的真角分隔](shell.md#中面逐片揭露)在厚 $r$、内半径 $L$ 的立方壳给 $I\le C_k(1+L/r)^2r^{-k}$ | X100、X121。中间真面按字典序分片，前缀只占固定个轴向长方体。计划平均，先送格距 |
| M2 | [整块删读的四项差](shell.md#只用实际报告的四项差)在同一份连续报告上任意快降，允许壳内已有空洞 | M1、[实际密度实轴微分](../gradient/cross.md)、[任意测量子表](../paths/motion.md)。两端直径至多为厚度的固定幂 |
| M3 | [薄壁 Fisher 信息](area.md)在 $m$ 张平面的 $w$ 邻域至多 $C_\epsilon m L^2(w+L^{2\epsilon})$，另有通用邻域体积界 | X122 的逐次更换标尺。允许有界算子压缩及独立加噪 |
| M4 | [第一轮的逐级粗化](grid.md)把 $N$ 阶 Ward 配对移到体积分数 $O(N^{-1+\epsilon})$ 的格网，误差为 $o(N)$ | M2、M3、[镜奇界](../separated/spectrum.md)。所有固定光滑磁窗词。剩余有号配对未消去 |
| M5 | [盒维小于二的无噪磁迹](trace.md)有 $L^p$ 有界得分，适用于全部支在该集的有限二点范数分布 | M3、[二点闭包](../locality/smooth.md)、[最小维数测试](../locality/dust.md)。未达[上盒维数二的单点芽](../locality/tip.md) |
| M6 | [单位体积的 Fisher 极限](density.md)把共形降到一枚半空间增读磁根的实际同步导数消失 | M2–4、[真实创新](../gradient/innovation.md)、[固定小盒检测](../packing.md)。未证该导数消失 |
| M7 | [上下两张已读板](slab.md)给夹层内增读的切向裁剪，四个侧面可都不读 | M1–2、[薄层串联](../separated/plate.md)、[硬角旁白表](../separated/raw-touch.md)。切向余量至少为间距乘对数平方 |
| M8 | [只留一族平行板](plane.md)，外框可在整组时删去，保留外框可拆成只含一两张内板的得分 | M3、M7、[接触腿](../mask/contact.md)。尚缺[相邻对的有号和](../mask/current.md#尚缺的有号和) |
| M9 | [每格一枚互离小窗](point.md)即使半径除以间距按负幂趋零，也能保留第一轮真磁词的 Ward 配对 | M3、[镜奇块打包](../packing.md)。窗宽 $m^{-\beta}$、间距 $1/m$，配对要求 $1<\beta<2/q$，非共形的 Fisher 下界允许 $\beta<3/q$ |
| M10 | [每格一位](bit.md)的非共形 Fisher 指数为 $(3-\beta q)/(3-q)$。任意 $1<\beta<3/q$ 仍保留真磁词配对 | M9、X122、[单根全阶位置差](../gradient/regular.md)。每格独立公开选色，先在条件均值中去截断再高阶匹配。尚未得到严格小于该指数的上界 |
| M11 | [稀疏一位与完整白表](walsh.md)在精度 $\lambda\le\log m$ 时 Fisher 之差至多 $m^{-c}\exp(C(1+\lambda)^C)$。精度按足够小的对数幂增加时可取到 M6 的同一常数 | M10、[磁张量阶乘](../arm/moment.md)、[同步复邻域](../../ward/motion.md)。[原格真号](../paths/root.md)另有同常数的次序极限，未得格距速率 |
