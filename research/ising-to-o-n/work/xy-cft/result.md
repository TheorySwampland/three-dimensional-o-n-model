# 三维自由 XY 的结果与依赖

固定零场最近邻铁磁模型在磁化率端点 $\beta_\chi$ 的全格自由态。不识别 $\beta_\chi$ 与磁化阈值。除注明的已有定理外，以下均为研究推导，待复核。**非高斯重构子列已知。格距全列收敛、共形子列存在、从原格无条件构造应力尚未得到。**

按编号前后排列有向无环图。每行的箭头从「上游」各项指向本行，只列本表所用的主要数学输入，细部见各行链接。「外加条件」写明该行结论适用的情形，条件判据本身不证明条件成立。沿用上游的证明方法时以本行所列适用范围为准。几种证明分行列出。

* $z_x=s_x^1+\mathrm i s_x^2$，$G(x)=\langle z_x\bar z_0\rangle$，$K(x)=\langle z_x^2\bar z_0^2\rangle$。$X_R,Y_R$ 依次是两核在半径 $R$ 格盒上的和，$a_R=X_R/R^3$，$b_R=\sqrt{K(Re_1)}$，$d_R=b_R/a_R$。$p_-,p_+$ 为 $\log_R X_R$ 的下、上极限。
* **W** 表示某个确定性正标量单位下有非零全格距弱极限。**S** 表示一条非高斯伸缩协变磁场子列，无接触项，复二点为 $\lvert x\rvert^{-q}$，$q=2\Delta\in(0,3)$。**C** 在 S 上要求所有磁矩满足标量共形律。两种子列条件本身都未指定格点的整个过去。
* **H** 表示[标准柱曲率界](../os/vector/twist.md)。它独立列出，以免把有限柱、自由盒、全格及连续场的结论混用。

## 非高斯与尺度

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| G1 | [紧性与接触分解](../os/field.md)、[四阶判别](../os/gaussian.md)、[聚类](../os/cluster.md)、[时间延拓](../os/time.md)和[分离点解析核](../ward/flux/chart.md) | 格点反射、磁矩界 | 无 |
| G2 | [已有定理](../non-gaussianity/README.md#当前结论)给同一子列上的非零非高斯场、Wightman 重构及严格四窗亏损 | [证明入口](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/research/xy-non-gaussian/work/ROUTE.md) | 无 |
| G3 | [反射](../os/reflection.md)与[严格上幂](../large-charge/magneticpower.md)给 $4/3\le p_-\le p_+<2$、$p_+\ge 3/2$ | [红外比较](../infrared/scale.md)、格点开迹 | 无 |
| G4 | [非高斯正频率](../non-gaussianity/selection/density.md)、[严格复返指数](../non-gaussianity/recurrence/strict.md)及[全部前缀](../non-gaussianity/recurrence/window.md)。可选同一双向复返场，两端盒指数在 $(1,2)$ | G1、G3、[首越估计](../non-gaussianity/growth/README.md) | 无 |
| G5 | [正归一化的分类](normalization.md)。任一非零弱子列极限是某个方差单位聚点的正倍数。所有这些极限仅差正常数等价于 W | G1、G2 | 无 |
| G6 | [伸缩与单层磁迹](normalization.md)。探针单位全矩收敛、非高斯重构、S、$p_-=p_+=3-2\Delta$ 和 $1/2<\Delta\le3/4$ | G3、G5 | W |
| G7 | [磁化率计环](stress/mass.md)给[奇磁词的远腿投影](stress/fusion.md)，在 C 下最低奇层恰一份内部向量 | G1、[奇词](stress/odd.md) | G4 的复返场或无接触幂核。径向结论需 C |

## 同号点裂与幂次

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| F1 | [两荷源](source.md)、[双腿点裂](endpoint/square.md)与[所有同号点裂](drift/collision.md)。未另乘放大因子的碰撞常数共用一份 Lee–Yang 乘积 | G1 | 点裂取 S |
| F2 | [交换远腿](endpoint/leg.md)使[最高荷有限](endpoint/degree.md)，得到[最高次整除](kelvin/top.md)和[强降阶](kelvin/descent.md) | G7、F1 | S |
| F3 | [互补正端](endpoint/transfer.md)、[每组抽一环](endpoint/sample.md)、[小块剂量](kelvin/dose.md)与[开迹尾](endpoint/perturb.md)推出[只留一次](kelvin/one.md)。所有 $k\ge2$ 同号碰撞态为零 | F2 | S。无需原列历史幂界 |
| F4 | [复返远腿](drift/recurrence.md)、[两列返回半径](drift/high.md)和[复返转移](endpoint/recurrent.md)将 F3 推广至[任意倍率二不变概率](kelvin/orbit.md)几乎处处的非高斯样本 | G1、G7、F1 至 F3 的点裂及转移论证 | 无需样本伸缩协变 |
| F5 | [端点磁腿](endpoint/fusion.md)与 F3 冲突，故[严格磁维数](endpoint/strict.md) $1/2<\Delta<3/4$，分片二点局部强 $L^2$ 收敛 | G6、F3 | W |
| P1 | [两个历史最大值](drift/ratio.md)和[远标后的近标](drift/visits.md)把真二荷缺少幂降化为复返场中非零双腿碰撞，故[$d_R\lesssim R^{-\delta}$](drift/power.md)，$p_+>3/2$ | G3、G4、F4 的有限历史情形、[折叠](../large-charge/foldcharge.md) | 无 |
| P2 | [全方向三点](drift/cone.md)满足 $\langle z_x^2\bar z_u\bar z_v\rangle\lesssim (1+\min(\lvert x-u\rvert,\lvert x-v\rvert))^{-\epsilon}G(x-u)G(x-v)$ | P1 | 无 |
| P3 | [每段前缀的纪录](drift/record.md)给 $\max_{r\le R}X_r/r^{3/2}\gtrsim R^\epsilon$ 及平方泡图正幂下界。[浅层权](drift/shallow.md)另给 $G(x)\gtrsim(1+\lvert x\rvert)^{-2+\kappa}$、$p_-\ge 2p_+/(2p_+-1-\kappa)$ | G3、P1、P2 | 无 |
| P4 | [全阶 Wick 误差](kelvin/tree.md)为 $O_k(R^{-2\sigma}X_R^2/R^3)$，允许分离点和重叠体窗。每条非高斯实现列上 $X_R\gtrsim R^{3/2+\sigma}$ | G1、P2 | 无 |
| P5 | [单面](drift/image.md)及[矩形镜像](drift/box.md)计算留域普通桥和自由矩形二点的共同极限。另有[变动区域夹逼](drift/domain.md) | G1、P2 | 某固定 $\sigma>0$ 下 $R^{-\sigma}X_R^2/R^3\to0$，取分离核收敛子列 |
| P6 | [三半以上的频率](slope.md)给每一前缀极限 $E(\lambda-3/2)_+\ge e>0$，原格历史指数超过三半的纪录有正下密度。$\lambda$ 为二进盒增量的不变条件均值 | G4、P3 | 无 |
| P7 | [普通与二荷纪录互传](winding/record.md)。若 $\limsup\log_R Y_R>0$，有非高斯且二点局部强 $L^2$ 的同一实现列。另一[同列判据](slope.md)使用 $\lambda$ 的离散程度 | G1、P1 的历史比较、P6、[二荷判据](../large-charge/chargecriterion.md) | 两个充分条件任选一个，均未证 |
| P8 | 由 $p_+>3/2$ 直接得 F5 的严格上界，再用正规变化及 F3 得其余结论 | G6、F3、P1 | W |

P4 约束一枚根上的盒和，P6 控制一批根的整个历史。两个正密度集合未必相交，不能据此删掉 P7 的条件。

## 真二荷与二团融合

称半径 $R$ 为二荷近纪录，若某个固定 $3/2<\rho<3$ 有 $\max_{j\le R}(j/R)^\rho b_j\lesssim b_R$。$Z(f)$ 表示概率窗下的复磁场。

| 编号 | 结论与推导 | 上游 | 外加条件 |
| --- | --- | --- | --- |
| D1 | [原格裂腿](pole/split.md)与[历史比较](pole/history.md)使每个半径成为近纪录，$c r/R\le d_R/d_r\le C$。所有磁场聚点非高斯等价于比值有一致正幂上界 | G1、P7 的纪录传递、F4 | $X_r/X_R\lesssim(r/R)^{1+\eta}$ 对所有 $r\le R$，$\eta>0$ |
| D2 | [一端真二荷](pole/exponent.md)和[独立宽度的两团](exact.md)。两正腿、两负腿分别在间距 $R$、宽 $r,s$ 的正窗时，原格四点窗平均 $\asymp b_R^2/(d_r d_s)$ | [两尺度反换](endpoint/fusion.md)、[多标矩](endpoint/moment.md)、D1 的裂腿估计 | $r,s,R$ 三个二进近纪录，窗有正内盒，$64\max(r,s)\le R$ |
| D3 | [二荷指数](pole/exponent.md)存在，$K(x)=\lvert x\rvert^{-2D_2+o(1)}$，$2\Delta<D_2=2\Delta+\alpha\le3/2$。长区间上 $d_R/d_r=(r/R)^{\alpha+o(1)}$ | G6、D1、D2、[一访平方和](../embedding/association/arm-square.md) | W |
| D4 | [连续场双端](exact.md)在固定正距处，宽度 $u,v$ 独立，四点正窗平均 $\asymp(uv)^\alpha$。上界允许每腿定点 | D2、D3 | W |

D3 尚允许次幂漂移与 $D_2=3/2$。D4 的双边常数本身不给唯一的融合系数。
