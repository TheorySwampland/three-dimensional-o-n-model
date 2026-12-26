# 真实后验中的标记路与活动方向

三维最近邻零场自由 XY 取 $\beta_\chi$，不识别磁化阈值。目标为非零全格距磁场极限 W 下的屏蔽，再沿 [Ising II 的单带放大](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandAmplify.lean) 推共形。以下为研究推导，待复核。

| 编号 | 结论 | 依赖和范围 |
|---|---|---|
| M1 | [逐路降到有场铁磁符号](line.md)保持一项任意条件均值，并为全部指定路保留投影强度和有向变边的二次费用 | [实场 Wick](../../continuity/real-wick.md)、[固定变轴](../../non-gaussianity/plateau/moving.md)、[铁磁直线](../../non-gaussianity/arrival/saturate.md)的两点报告。有限图，任意向量场 |
| M2 | [多带转向](turn.md)。在指定格步上反复转向给指数折扣，大段端点转向付倒长度。允许真实噪声输入、报告后选定的两端方向及多条标记路 | M1、[真实消元](../../continuity/noisy-path.md)。有限图，非零边强有下界，每点边强和有上界 |

[单片两向弱报告](../tilt/shell.md)已有一次严格折扣。尚缺均匀传给多片的证明，特别是方向平缓的带场符号部分。

* M3 [任意两枚端位的同图铁磁表示](terminal.md)依赖 M1、M2 和[同律配对](../../ising-ii/couple.md)。内部标记路支配仍成立。对一份终图同时执行任意多带的交比乘积，允许端位只由私有随机数和各自整块产生。
* M4 [贴面反例中的几乎无误传递](relay.md)。若 (P) 失败，对相对壳宽 $h$，正概率有一对终图端号误差仅 $O(h)$，任意多带的逆交比平方根之和至多 $Ch$。同一分歧簇在 $m$ 道格步割上合计要求正磁化差至少 $c m\log(m/h)$。依赖 M3 及 [W 下的真实预测](../tilt/step.md)。
* M5 [全图记录下的分歧簇体积](volume.md)。真实高斯任意精度下，正体积平方和有零场磁尺度的指数矩，有向和另有逆精度界。依赖 M1、M2 和[有限实场平移](../separated/finite.md)。用 M4 的上游真预测还得全图分歧簇贯穿。此处未压缩两端，记录与 M4 不同。
* M6 [零场的递增共同奇读数](free.md)。M5 两样本的分歧点给出一张零场 Ising 图，以正概率在任意多带同时实现 (1)–(5) 的低误差信号，仍有 M5 的矩上界。依赖 M3 的交比乘积、M4 的贴面预测及 M5。
* M7 [两组任意实背景的逐路磁化差](pair.md)。无需空轴，几何平均放在同一条标记路两个余图的配分比上。共同白噪声下保留削弱后两报告律的亲和度。有限图，任意分量。直接依赖[相反实场的等范数构造](../separated/finite.md)、[逐槽交换](../../dimer-hit/color-wick.md)及[实矩阵 Wick](../../continuity/real-wick.md)。标量铁磁边情形也可微分[异组开迹](../screen/mixed.md)。
* M8 [原号型的两样本交换](swap.md)。整块总变差按全部标记路回避两端、同图合计时间计费。依赖 M7 的共同半径、[异组开迹](../screen/mixed.md)和[真实消元](../../continuity/noisy-path.md)。XY 时再用[根闭迹衰减](../../non-gaussianity/traceaxis/active.md)给一次项乘删去两端后的自由图指数代价。
* M9 [两份同形测试的反对称张量](wedge.md)。H 和空带下，给两侧各自的私有报告，镜像测试的平均条件协方差绝对值 $\delta$ 上控一端给定本侧报告后再给整张真面的预测增量 $C\delta^{1/6}$。观测版本对另一侧整个真半空间给总变差 $C\delta_*^{1/8}$。依赖[整面分隔](../../ising-ii/plane.md)和[分离核的迹范数](../../ising-ii/compact.md)。
* M10 [真角盒屏蔽磁窗与整份真端](wall.md)。M9、[固定极值窗](../pin/window.md)及[逐带回避估计](../fractal/series.md)将同一份普通桥的回避比例直接用于一端任意秩含噪磁表与另一端完整真角。W、H 以及 (5) 的局部时间费用。已消去原格全端点对计数，尚需控制 (5) 才能先送原格半径再送片数。
* M11 [正宽开板的反射等距 (3)](slab.md)。W、H 再加[固定剂量正场检验](../winding/replace.md)下，任意正宽开板给出整张真面的反射预测范数。依赖 M10 的双磁窗一步、[逐带回避](../fractal/series.md)、[整壁稀释](../fractal/block.md)与[无系数上界的越界估计](../fractal/buffer.md)。将镜面移入开板，横向截断不付随截断面积增大的预测常数。
* M12 [由一张镜面传到整盒外部](box.md)。H 下 M9 两侧的私有历史可以任意大，近侧的预测或整张观测对一张镜面的检验给出对任意固定比例空带后全部原角的条件变差消失。依赖 M9、[六条短方臂](../screen/crossbox.md)及[有限划分](../../ising-ii/compact.md)。M10 可直接采用，未保持定量幂次。
* M13 [单份普通桥插入一组同向磁腿](packet.md)。W、H 下，以各盒一项磁矩响应代替盒外的指数势。保护未动小盒的费用只取相邻阶响应比，所有低响应合计由当前图的一访支付。依赖[全表亏损](../row/loss.md)、[一盒触及](../report/route.md)及[双窗的反向](../wire/loss.md)。
* M14 [一枚完整远窗和任意弱端](shift.md)。W、H 下选择有限阶数和稍大一档的窗，M13 中保留响应的时间量取得相对 $K^{-p}$，可取 $p>2-D_2$。用[高阶接线](../smoothing/ladder.md)、[差向开迹](../../large-charge/dipole.md)及[未动管](../arm/onepanel.md)。需有一枚远窗落在依 $K$ 放大的完整邻域，只完成一次，不可直接对任意余图迭代。
* M15 [一个弱端到全正场的严格次一次](aperture.md)。$Q_{4s}$ 完整时以 $\Lambda_{\le\theta s}^\rho$ 控制一荷硬端对普通磁窗的倍率，任意 $(2-2\Delta)/(2\gamma)<\rho<1$，$2\gamma>1$。依赖 M13、M14 的选阶方法、[真实场路](../wire/field.md)、[一荷换端](../wire/hard.md)、[共同自由点](../pressure/ghost.md)及[接线指数](../smoothing/ladder.md)。令附加磁腿接同一真实场，按弱端响应给小盒加权。仅需 W、H。
* M16 [分层选择小盒](layers.md)。M15 中任意 $\rho>1/2$ 均可取。每条真路选出每层至多一枚的所触小盒，用[多次访问](../report/route.md)对一条附加路取足够高的矩，故允许附加路碰到少量目标。仍只需 W、H。
