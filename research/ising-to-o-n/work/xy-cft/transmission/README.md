# 整盒向磁窗的信息比较

三维最近邻零场自由 XY 取 $\beta_\chi$，不识别有序阈值。以下为研究推导，待复核。W 是[非零全格距磁极限](../normalization.md)，H 是[标准柱曲率界](../../os/vector/twist.md)。

| 编号 | 结论 | 依赖和范围 |
|---|---|---|
| T1 | [两通道的平方响应](compare.md)由条件密度到仿射项的 Hellinger 距离控制。可在任意输入下积分，双向保留主系数 | [混合输入](../replica/entropy.md#在所有好输入上同时比较相对熵)，一般概率核 |
| T2 | [真盒的磁窗替换](magnetic.md)仅用一枚两色磁窗的四种输出，另按小概率读外壁。主项的信息比可从两次单边接线取得，余项幂可任意接近 $2(D_2-\Delta)$ | T1、[首荷主积](../report/wire.md)、[正常磁窗](../replica/block.md)、[整盒误差](../replica/entropy.md)。W、H，半径比至少为原格半径的固定正幂 |
| T3 | [单盒恢复与两道硬端](radius.md)给 $\lambda_2=D_2$。仅 $\lambda_2>2\Delta$ 即有全部倍率 $W_1(s,R)\asymp a_R/a_s$ | W、H，[分离密度强收敛](../pressure/kernel.md)、[偶部算子界](../witten/even.md)、[两枚普通腿](../smoothing/ladder.md)。第一步用 (P)，末步不需要 |
| T4 | [条件信息的代价](cost.md)允许已有白表同时接触两端真角，信息密度正部有高于一次的矩，只付精度和间隙倒数的固定幂 | W、H，[空盒的预测](../tilt/gaussian.md)、[删边支配](../../ising-ii/annulus/twist.md) |
| T5 | [穿带的真钉扎](plate.md)使新增真盒可以全部留在旧真角以外，普通桥避开两类真角的相对质量小于任意负幂 | W、H，[自由薄片](../separated/plate.md)、[逐带撤剂量](../fractal/series.md)，用该文的长度比条件或固定剂量的正场检验 |
| T6 | [固定精度分隔](notch.md)允许已知真角穿过两端和较弱白表贯穿全域。任意强度白表下的真端信息至多为强度和间距倒数的固定幂 | W、[固定剂量的正场检验](../winding/replace.md)、T4–5、[相对信息稀释](../fractal/gain.md)、[贴边估计](../separated/raw-touch.md)、[两端回推](../tilt/iterate.md) |
| T7 | [连续多段分隔](ramp.md)允许底表和新表同阶，已知真角及白表均可贯穿全域。各段独立微调精度后，两端全真角的条件互信息小于任意预定负幂 | T6、[多段收缩](../fractal/cascade.md)和 T6 的假设。段数依赖所求幂 |
| T8 | [有限自由图与多盒误差](finite.md)在每个固定倍数完整邻域内给 T7，再对同一份真角的互离局部核误差取乘积。各盒半径可以不同 | T7、[局部稀释](../fractal/local.md)、[分支删边](../../ising-ii/annulus/twist.md)。W、U。噪声及局部精度参数互相独立 |

在 W、H 下，[缓冲内保留弱磁窗](../fractal/block.md)及[逐带稀释](../fractal/series.md)已给对数幂精度的屏蔽。在 W 下另有[自由环的正场压强检验](../winding/replace.md)时，[柱曲率推论](../surface/warm.md)和[两端逐层回推](../tilt/iterate.md)给固定精度逼近及 (P)。正场检验仍待证明。
