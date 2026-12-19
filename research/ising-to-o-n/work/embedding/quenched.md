# 三分量模型中稀疏随机改动的正场延拓

本页取 $N=3$、固定 $\beta>0$。记 $p_0$ 为原模型的零场压强，$m_*$ 为零场平移不变 Gibbs 态的最大磁化长度，$\eta$ 为沿选定单位向量 $e$ 实现该向量的[唯一态](../continuity/face.md)。写 $X=e\cdot s$。给定[有限铁磁改动](defect.md)的权比 $W$，积分掉辅助点时用概率先验。设
$$
 c=\eta(W)>0.
$$

取整数 $L$ 充分大，在 $0<x_1<x_2<x_3<L$ 的一个开腔内放置 $W$，使其全部相关点严格位于腔内。借助坐标置换、符号翻转和 $2L$ 周期平移，将它复制到各个腔中。记所得权为 $W_a$，一个周期共有 $48$ 个，密度 $\rho=48/(2L)^3$。各权涉及的格点互不相交。$\eta(W_a)=c$，因为变换后仍实现相同最大磁化向量。论证同样适用于其它固定周期、不交且具有这一共同期望的阵列。

## 两种压强

取 $s>0$，每个腔独立地以概率
$$
 q_s=\frac{s c}{1+s c}
$$
施加相应改动，以其余概率不施加。这个随机选择称为 $\omega$。先固定它，在所有原格点加齐次场 $s\lambda X$，辅助点不加场，记配分函数为 $Z_{\omega}(s\lambda)$。按原格点数 $V$ 归一，定义淬火压强和退火压强
$$
 \begin{aligned}
 P_s(\lambda)&=\lim_{V\to\infty}V^{-1}\mathbb E_\omega\log Z_{\omega}(s\lambda),\\
 A_s(\lambda)&=\lim_{V\to\infty}V^{-1}\log Z_{\rm ann}(s,\lambda),\\
 Z_{\rm ann}(s,\lambda)&=\int e^{\beta\sum C_{ij}+s\lambda\sum X_i}
   \prod_a(1+sW_a)\prod_i d\omega_0(s_i),
 \end{aligned}                                                     \tag{1}
$$
其中 $\omega_0$ 是原单点先验。先对实 $\lambda>0$ 取边长为周期倍数的大立方体。两式的极限都由平铺得到，因为跨切面的边数和受影响的腔数至多是表面积阶，单个对数改变量有一致界。第一次极限用改动环境对整胞平移的平稳性，第二次直接用周期性。自由与周期边界的选择不影响极限。

**延拓判据。** 若在正轴上存在一个开区间，使每个固定 $\lambda$ 在其中均满足
$$
 \limsup_{s\downarrow0}\frac{A_s(\lambda)-p_0}{s}
 \le\lambda m_*+\rho c ,                                          \tag{2}
$$
则对所有实 $\lambda>0$，
$$
 \boxed{\qquad
 \lim_{s\downarrow0}\frac{P_s(\lambda)-p_0}{s}
 =\lambda m_*+\rho c\log c .
 \qquad}                                                         \tag{3}
$$
特别地，对任一零场平移不变纯 Gibbs 态 $\nu$，
$$
 \nu(W)\le c .                                                    \tag{4}
$$
(2) 是对退火压强的输入，证明见[整胞反射与退火压强](../continuity/anneal.md#一阶退火压强)。下面只对按环境固定的图应用复场无零点定理。

## 孤立改动的下界

对任一零场平移不变纯 Gibbs 态 $\nu$ 及任一实 $\lambda>0$，
$$
 \liminf_{s\downarrow0}\frac{P_s(\lambda)-p_0}{s}
 \ge\lambda\nu(X_0)+\rho c\log\nu(W).                              \tag{5}
$$
这里用到[空间反射对称性](../continuity/glue.md)，所以全部腔中的 $\nu(W_a)$ 相同。若不要求此对称性，右边最后的对数改为周期中 $48$ 项对数的平均即可。

证明时先固定整数 $R$ 大于每一个改动窗的直径。在大盒中选各个腔的一个标记格点，按空间反射复制保持相对位置。保留离外边界超过 $2R+2$ 且在最大范数距离 $4R+4$ 内没有其它已激活标记点的激活腔。记此集合为 $I$。删去其它改动，每个删除的对数代价有常数上界。取环境平均后，按体积计其总误差至多 $C q_s^2 R^3$ 加一个在固定 $R,s$ 时消失的表面积项，因为每个标记点附近至多有 $C R^3$ 个其它候选点，二者同时激活的概率为 $q_s^2$。同理
$$
 0\le\rho q_s-\lim_{V\to\infty}V^{-1}\mathbb E|I|
 \le C q_s^2 R^3.
$$
删去各保留点半径 $R$ 盒内的场，再付至多 $C\lambda s q_s R^3$ 的每体积平均误差。

以未改动的零场模型作参考。有限盒参考律与 $\nu$ 的相应边缘之间的对数密度比至多是表面积阶，故可改用 $\nu$。各个保留盒 $B_a$ 互不相邻。给定它们以外的自旋，各盒条件独立，所以余下的对数配分之差，略去这一表面积误差，是
$$
 \log\nu\left[
 e^{s\lambda\sum_{i\notin\cup_{a\in I}B_a}X_i}
 \prod_{a\in I}\nu(W_a\mid\mathcal F_{B_a^c})\right] ,
$$
场的和只在大盒内取。Jensen 给场的一次项和
$\sum_{a\in I}\nu\log\nu(W_a\mid\mathcal F_{B_a^c})$。场的一次项补回已删点也只需上述同阶误差。所有对数有一致上下界。于是取环境平均和体积极限后
$$
 P_s(\lambda)-p_0\ge
 s\lambda\nu(X_0)+\rho q_s\,\nu\log\nu(W\mid\mathcal F_{B_R^c})
 - C(q_s^2+\lambda s q_s) R^3.
$$
先除以 $s$ 送 $s\downarrow0$，再令 $R\to\infty$。由于纯态尾平凡，反向鞅定理和有界收敛给 (5)。若直接逐改动用 Jensen，只会得到 $\nu(\log W)$，并不足以得到这里的严格分离。

## 退火上界

在周期盒令 $M=\rho V$ 为腔数，$N_\omega$ 为激活数。对固定环境的配分函数乘 $c^{-N_\omega}$，独立平均后恰为
$$
 \mathbb E_\omega[c^{-N_\omega} Z_\omega(s\lambda)]
 =(1+s c)^{-M} Z_{\rm ann}(s,\lambda).
$$
故由 Jensen
$$
 P_s(\lambda)\le A_s(\lambda)-\rho\log(1+s c)+\rho q_s\log c .
$$
在 (2) 中的开区间上，除去 $p_0$ 再除以 $s$，上极限至多 $\lambda m_*+\rho c\log c$。在 (5) 中取纯态 $\eta$ 即在此区间证得 (3)。

## 从一个区间延拓

对每个有限周期图和每个固定环境，所有相互作用都是三个分量等强的铁磁二体耦合。由[Fröhlich–Rodriguez 命题 6](https://arxiv.org/pdf/1205.6643#page=7)，$Z_\omega(s\lambda)$ 在 $\operatorname{Re}\lambda>0$ 没有零点。此命题允许任意有限点集上逐对指定非负等向耦合。辅助点的零场先换成严格正实数再送零，紧集上一致收敛及 Hurwitz 给出无零点，因为正实轴上的极限严格正。这里把两段路径还原成辅助自旋，不对积分后的抽象多体权应用 Lee–Yang 定理。

取在正实轴为实的解析对数。设 $Z_{\rm ref}$ 为同一周期图无改动、无场的配分函数。写
$$
 Q_{s,V}(\lambda)=\frac{\mathbb E_\omega\log Z_\omega(s\lambda)
                         -\log Z_{\rm ref}}{sV}.
$$
设 $|\log W_a|\le C$，用实场绝对值及 $\mathbb E N_\omega=\rho V q_s$ 得
$$
 \operatorname{Re}Q_{s,V}(\lambda)\le\operatorname{Re}\lambda+C\rho c,
 \qquad |Q_{s,V}(1)|\le 1+C\rho c.
$$
因此在右半平面构成正规族。具体地，对常数 $C'>1+C\rho c$，函数 $C'+\lambda-Q_{s,V}(\lambda)$ 实部严格为正且在一点处有界，半平面的 Schwarz 引理给每个紧集上的一致界。固定 $s$ 先取体积极限，实轴上的收敛和恒等定理确定唯一解析极限 $Q_s$，在实轴其值为 $(P_s-p_0)/s$。同一正规族界不依赖 $s$。令 $s\downarrow0$，任一局部一致子列极限在已知开区间上为 $\lambda m_*+\rho c\log c$。由恒等定理在整个右半平面均为此式，(3) 得证。代入 (5)，在所得不等式中送 $\lambda\downarrow0$ 得 (4)。

## 与有限改动的连接

若在同一温度对[分离定理](defect.md)的每一种 $W$ 都能验证 (2)，允许开区间和胞间距依赖 $W$，则 (4) 与该定理给出所有平移不变纯态磁化长度等于 $m_*$。特别地，在 $\beta_*$ 存在[自高温侧取得的零磁化纯态](../os/vector/fixed.md#从高温侧直接选取临界纯态)。在这项退火假设下，必有 $m_*=0$。这一步只需要在正场轴的一个非空开区间求一阶压强，不需要直接控制退火模型在很小 $\lambda$ 时的行为。
