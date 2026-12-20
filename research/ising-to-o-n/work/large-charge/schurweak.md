# 任意秩弱割的正源删点比较

**研究稿，待复核。** 在[两次配对](feedback.md)的第一次配对中单独保留同址抵消的一项。所得充分条件允许源全部支于割边以外，且对两侧内部耦合与图大小一致。条件限制割的总强度，不能直接用于三维大盒。

## 结论

有限自由零场铁磁 XY 图，$z_i=e^{\mathrm i\theta_i}$，乘积 Haar 概率先验，边权 $\exp(J_{ij}\operatorname{Re}z_i\bar z_j)$，$0\le J_{ij}<\infty$。分成保留侧 $D$ 和删除侧 $S$，记 $G$ 为全图点积二点，$B,A$ 分别为两自由诱导子图的二点，$T_{ia}=J_{ia}/2$，$i\in D,a\in S$。对 $w\ge0$ 置
$$
 W=\sum_{i\in D}w_i z_i,\quad X=B w,\quad v=T^{\mathsf T}X,\quad
 d_i=\sum_{a\in S}T_{ia}z_a,\quad \tau=\sum_{i,a}T_{ia}.
$$
令 $Z$ 是全图配分函数除以两自由子图配分函数的乘积，定义
$$
 L=\sum_{i\in D} X_i^2\,\mathbb E_S|d_i|^2,\qquad
 V=\min_{h\in\mathbb R^S}\mathbb E|W-h^{\mathsf T}z_S|^2 .
$$
下式右边只涉及两张自由图及割矩阵，
$$
 \boxed{\quad
 Z(V-w^{\mathsf T}B w)\le
 [I_0(2\tau)-1]\|v\|_1^2-L,\qquad
 I_0(2t)=\sum_{n\ge0}\frac{t^{2n}}{(n!)^2}.\quad}                     \tag{1}
$$
若跨割正边有 $m$ 条，则 $L\ge\sum_{i,a}(T_{ia}X_i)^2\ge\|v\|_1^2/m$（$m>0$）。所以
$$
             m[I_0(2\tau)-1]\le1
 \quad\Longrightarrow\quad
 V\le w^{\mathsf T}B w.                                                \tag{2}
$$
$m=0$ 时直接独立。式 (1) 允许以实际 $L$ 代替边数条件。非负源不须在割边端点取正值。

## 证明

写 $G_{DS}=C$，$G_{SS}=H$，$G_{DD}=F$，$c=C^{\mathsf T} w$。把跨割权展开为
$$
 \exp\bigl(\textstyle\sum_i z_i\bar d_i+\sum_j\bar z_j d_j\bigr)
  \ \longmapsto\
 \sum_{n\ge0}\frac{(\sum_i z_i\bar d_i)^n(\sum_j\bar z_jd_j)^n}{(n!)^2}
$$
用于 $D$ 侧无净荷的插入。逐项可积，未配平项由总旋转消失。所有字在两侧的积分均非负。

对 $|W|^2$ 插入，按[指定端头配对](feedback.md#一个指定端头的配对)将 $W$ 的正标签配给 $\bar W$ 或某个 $\bar z_j$。前者给 $w^{\mathsf T}Bw$ 乘未插入的字期望，后者给 $X_j$ 乘去掉 $\bar z_j$ 后带 $\bar W$ 的字期望。后者选取重数消去一侧阶乘中的 $n$，取出因子 $\sum_j X_j d_j=v^{\mathsf T}z_S$，求和得到 $Z v^{\mathsf T}c$。

在 $n=1$ 且 $i=j$ 时可精确计算配对上界的超额。因为 $z_i\bar z_i=1$，第一项已经等于实际插入，第二项多出 $X_i^2$。乘外侧的 $|d_i|^2$ 并积分，正好多出 $L$。其余所有字的配对超额均非负，故
$$
 Z\,w^{\mathsf T}(F-B)w\le Z v^{\mathsf T}c-L .
$$
选择预测 $h=v$ 后即得
$$
 Z(V-w^{\mathsf T}Bw)\le v^{\mathsf T}(ZH v-Zc)-L .                  \tag{3}
$$
$Zc$ 的最低次项是 $Av$，其余非负。$ZH$ 的常数项是 $A$，其余每个矩阵元按两侧自旋模长一估计，$n$ 次项至多 $\tau^{2n}/(n!)^2$。代入 (3) 即得 (1)。

## 保留全部同边抵消，去掉配分比

令 $R_D=B+BT C^{\mathsf T}-F$，$Y=Fw$，并对每条正割边 $e=ia$ 记 $t_e=T_{ia}$，$g_e=G_{ia}$。则任意有限图上有
$$
 \boxed{\qquad
 w^{\mathsf T}R_D w\ \ge\
 \sum_{e=ia}\frac{t_e^2 X_iY_i}{1+2t_e g_e+t_e c_a/Y_i} .
 \qquad}                                                             \tag{4}
$$
$Y_i=0$ 的项直接取零。由于 $Y_i\ge g_e c_a$，分母可放大成 $1+2t_e g_e+t_e/g_e$。这里三角乘积界的证明是条件于 $z_a=1$，其余点处于非负平行场，实部协方差、虚部乘积期望均非负，见[正场下的两分量比较](../lee/response.md#正场与分离源)。又有 $g_e\ge I_1(2t_e)/I_0(2t_e)>0$，由 Ginibre 单调性只保留该边即可，$I_1(s)=I_0'(s)$。所以固定统一耦合时，(4) 给出与图大小及割边数无关的常数
$$
             w^{\mathsf T}R_D w\ge c(J)\sum_{e=ia}X_i Y_i .             \tag{5}
$$

证明 (4) 时保留每一条割边的两种箭头。对一个配平的跨割字，记 $e$ 上因子 $z_i\bar z_a$ 与 $\bar z_i z_a$ 的重数为 $p_e,q_e$。可以先将同边的反向对消去，再对 $W$ 作指定端头配对。消去一对时，配给 $\bar W$ 或配给其他保留标签的项完全不变。配给被消去的 $\bar z_i$ 的项则全部省掉，价值为 $X_i$ 乘上删去这对后改插 $\bar W z_i$ 的字在两侧的积分。因此可以同时省去每条边上 $\min(p_e,q_e)$ 项。所有字求和时，原配对上界与实际插入之差正是 $Z w^{\mathsf T} R_D w$。

用 $p_e q_e/\max(p_e,q_e)$ 表示所省项数，零重数时按零处理。分子消去两侧阶乘各一个因子，抽出 $t_e^2$，将两重数各减一后重新命名为 $p_e,q_e$。对 $Y_i>0$，把带 $\bar W z_i$ 插入的跨割字按其非负权归一化为概率 $\mathbb P_i$，其归一化总量为 $Z Y_i$。于是
$$
 w^{\mathsf T}R_D w
 \ge \sum_{e=ia} t_e^2 X_iY_i\,
       \mathbb E_i\frac{1}{1+\max(p_e,q_e)} .                          \tag{6}
$$
再分别选取一个箭头，阶乘消去一次，得到
$$
 \mathbb E_i(p_e+q_e)
 =\frac{t_e}{Y_i}\left(
    \mathbb E[\bar W z_i^2\bar z_a]+\mathbb E[\bar W z_a]\right)
 \le 2t_e g_e+t_e c_a/Y_i .
$$
第一项在全图上指定 $\bar W$ 配给两个 $z_i$ 之一即得上界。最后用 $\max(p_e,q_e)\le p_e+q_e$ 和 Jensen 不等式得到 (4)。

式 (4) 不需要小割条件，可直接代入[正源预测式 (4)](feedback.md#正源预测与超额项)抵扣另一侧的反馈。尚未证明它足够抵消 $w^{\mathsf T}R_S h$。这些有限图结论均未用临界性。
