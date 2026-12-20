# 从同窗四阶亏损到零场二点估计

这是[大电荷研究稿](proof.md)中非高斯问题的另一条路线。三维零场最近邻铁磁 XY 取 $\beta_\chi$，固定尺度后先取自由边界的热力学极限。下文给出一条**只含同一模型零场二点数据的四阶下界**。下界可能趋零，尚未证出非高斯子列，亦未证明固定端扭转刚度一致有界。

## 结果速览

用 $z_x=e^{i\theta_x}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，记
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad g(r)=G(re_1),\quad
 X_R=\sum_{x\in Q_R}G(x),\quad a_R=X_R/R^3,\quad D_R=R^3a_R^2,
$$
$$
 S_R=\sum_{u,v\in Q_R}G(u-v),\quad
 M_R=S_R^{-1/2}\sum_{u\in Q_R}z_u,\quad d_R=1-\tfrac12\langle |M_R|^4\rangle .
$$
因此 $-\kappa_4(\Re M_R)=3d_R/4$。令 $A_R=\max_{1\le j\le R}\sqrt{D_j}$，$s=3-\limsup_R\log X_R/\log R$，已知 $1\le s\le3/2$。由[全尺度证明](allscale.md)和[平均停止证明](slowdeficit.md)，在所有 $R\ge2$ 有
$$
 d_R\ge c \max\left\{ A_R^{-11}\exp[-C\sqrt{\log(2R)\log\log(8R)}],
              A_R^{-32}\exp[-C\sqrt{\log(2R)}]\right\}.
$$
若 $s=3/2$，得 $\log d_R/\log R\to0$，包括任意固定非负非零光滑紧支撑窗。若 $1<s<3/2$，有
$$
 \liminf_R\frac{-\log d_R}{\log R}\le \frac{2(3-2s)}{2-s},\qquad
 \limsup_R\frac{-\log d_R}{\log R}\le 3-\frac{2s}{(5-2s)(2-s)} .
$$
这些是研究稿中的格点推导，不预设幂律。这里指数仅用来概括结果。

## 一条可按二点数据优化的有限尺度不等式

对 $32\le r\le R$、$0\le l\le r/32$ 的整数，置
$$
 e_R(r)=S_R^{-1}\sum_{\substack{u,v\in Q_R\\|u-v|_\infty\ge2r}}G(u-v),
 \quad Y(l)=\sum_{j=0}^{l-1}(j+1)g(2j),\quad
 W_r(l)=\sum_{j=l}^{r}g(2j).
$$
空和为零。选足够大的固定常数 $C_1$，置
$$
 \Theta_R=\max_{r,l}
 \frac{r}{X_R W_r(l)}
 \left(e_R(r)-C_1 r g(\lfloor r/32\rfloor)Y(l)\right)_+ .
$$
取 $R_0$ 为不小于 $R$ 的最小二次幂。对任意严格递减的二进半径链 $R_0=r_0>r_1>\dots>r_m=1$ 记
$$
 \mathcal C(r_\bullet)=C_2^m+\sum_{j=0}^{m-1} C_2^j
 \left(r_j^3\sum_{t=r_{j+1},2r_{j+1},\dots,r_j}
                         D_t^2/t^3\right)^{1/2}.
$$
$C_2\ge2$ 为足够大的固定常数。对 $R\ge32$，有
$$
 \boxed{\qquad
 d_R\ \ge\ c\,\frac{D_R}{\min_{r_\bullet}\mathcal C(r_\bullet)}
                     \,\Theta_R^4 .
 \qquad}                                                           \tag{1}
$$
常数不依赖半径、链长或自由盒。标记上界和停止下界可以独立选择参数。

### 第一步，普通单流的访问数从下控制

取 $f=S_R^{-1/2}1_{Q_R}$，写 $H_{uv}(y)=\langle z_u z_v\bar z_y^2\rangle$，$H_f(y)=\langle M_R^2\bar z_y^2\rangle$，$Z_f=\sum_{Q_{2R}}H_f$。在每个有序端点对 $u,v$ 的普通有向单流中，开迹访问 $y$ 的未归一质量是 $H_{uv}(y)$。开迹质量为 $G(u-v)$，按 $f_u f_v$ 混合后的总质量为一。故 $Z_f$ 是一条这种开迹在放大盒中所访不同格点数的期望。只需固定盒内指示量的一阶矩极限。

限制到 $|u-v|_\infty\ge2r$。在 $u$ 周围取半径均匀分布在 $[r/4,r/2]$ 的整数盒，运行每面两份参数的[首次反射停止](foldcharge.md)。对每个停止面，离面深度 $j<l$ 时使用浅层入步的差分上界。每个候选点 $y$ 的代价至多
$$
 C \frac{j+1}r g(\lfloor r/32\rfloor)g(2j)G(v-y).
$$
这是将[平均停止证明](slowdeficit.md#对停止面的半径作平均)式 (4) 的余段二点保留到端点求和。对每个 $y\in Q_{2R}$ 都有 $\sum_{v\in Q_R}G(v-y)\le X_{3R}\lesssim X_R$。每层至多 $C r^2$ 个点，再对 $u$ 求和、除以 $S_R\asymp R^3 X_R$，得到至多 $C_1 r g(\lfloor r/32\rfloor)Y(l)$。

在 $j\ge l$ 时，每个候选点的代价至多 $4 g(2j) H_{uv}(y)$。这对 $l=j=0$ 仍成立。固定 $u,y$ 和有向面，每个深度只有一个半径可以实现。半径平均后，去掉远端点限制并对 $u,v$ 求和，得到至多 $C W_r(l) Z_f/r$。以上两项覆盖所有停止，故
$$
 Z_f\ge c X_R \Theta_R,\qquad
 \sum_{Q_{2R}}H_f^2\ge c D_R\Theta_R^2.                            \tag{2}
$$
这里先固定 $r,l,R$，再分别穷竭普通开迹盒与独立反射盒。非负性和逐边单调性只用于固定自旋矩，未假定开迹本身随边权单调。

### 第二步，双副本的共同访问从上控制

把两份物理流的箭头作和与差，在差方向均匀配对。四端分别按 $f$ 加权时，同号端点配对事件的概率为 $d_R$。它和两条开迹共访 $y$ 的交事件的概率恰为 $H_f(y)^2/2$，见[共同访问 (3)](jointgate.md)。从每点的局部配对均匀抽两对，计入它们分属两条开迹的情形，并要求同号配对事件成立，所得计数 $N$ 满足
$$
 \mathbb E N\ge \tfrac1{12}\sum_{Q_{2R}}H_f^2,\quad
 (\mathbb E N)^2\le d_R\,\mathbb E N^2,\quad
 \mathbb E N^2\le C D_R\mathcal C(r_\bullet).
$$
末式用[任意尺度链 (7)–(8)](midgate.md#不要求门间长度的任意尺度链)。该证明对标记区只需 $(Gf)_y\lesssim\sqrt{a_R}$ 及有界个边长 $R_0$ 的覆盖盒，两者在 $Q_{2R}$ 依旧成立。将各覆盖盒计数的和平方以上界常数倍的平方和控制即可。有限自由盒取足够大后用其自身方差定标，仍有相同上界，最后取热力学极限。结合 (2) 得 (1)。

### 比较与限制

[Ising I 的证明](../ising-i/transfer.md)用切换和三个端点搭档，把一次命中与四条二点腿的乘积接上。这里通过两种不同开迹得到同一荷二读数，再用奇数个共同访问点同时换向。前者避开了双副本路径之间的独立性要求，后者保留了四条外腿的尺度。代价体现在 $\Theta_R$ 和 $\mathcal C$。

例如 $X_r\asymp r^{3/2}$ 在全部尺度成立时，$g(r)\asymp r^{-3/2}$ 由临界反射下界得到。取 $r$ 为 $R$ 的足够小固定比例，则 $e_R(r)\ge 1/2$，因为被去掉的质量至多 $C X_{2r}/X_R$。再取 $l$ 为 $r$ 的足够小固定比例，得到 $\Theta_R\gtrsim1$。这时 $D_t\asymp1$，但 $\mathcal C$ 的代价仍会增长。反过来，在有严格幂次增益的纪录上，$D_R/\min\mathcal C\gtrsim1$ 可由固定大比例分格得到。此时尚未给出 $Z_f\gtrsim X_R$。用 $Z_f/X_R$ 替换 (1) 中的 $\Theta_R$ 仍有同一个下界，这直接来自第二步和 Cauchy–Schwarz。

## 严格增长纪录上，哪一个二点条件等价于访问数足够大

设沿一列 $X_j/X_R\le C_0(j/R)^{3-p}$ 对 $1\le j\le R$ 成立，$1<p<3/2$ 固定。写 $K(x)=\langle z_0^2\bar z_x^2\rangle$，$k(r)=K(re_1)$。沿原列下列三个正下界互相等价，各自的常数可以不同。

1. $Z_f\ge c X_R$。
2. $\sum_{y\in Q_R} K(y)\ge c D_R$。
3. 存在固定 $0<\delta<1/4$ 使 $k(\lfloor\delta R\rfloor)\ge c a_R^2$。

**由第一条到第三条。** 在 $Z_f$ 中去掉 $|u-y|_\infty$ 或 $|v-y|_\infty$ 小于 $\epsilon R$ 的项。用 $H_{uv}(y)\le G(u-y)G(v-y)$，去掉的总量至多 $C X_{\lceil\epsilon R\rceil}\lesssim\epsilon^{3-p}X_R$，这里先固定 $\epsilon$ 再取大 $R$。其余各项由[径向反射界 (2)](radialcharge.md)至多为 $C_\epsilon a_R\sqrt{k(\lfloor\epsilon R/4\rfloor)}$，故总量至多 $C_\epsilon R^3\sqrt{k(\lfloor\epsilon R/4\rfloor)}$。选充分小的固定 $\epsilon$ 即得第三条。

**由第三条到第二条。** $K(y)\ge k(|y|_1)$，见[混合反射比较](../switch/visit/macro.md#同侧比较)的同侧推移证明。具体地，该证明中令权窗只含反射面上的一点即可使模平方等于一。也可在推导同侧比较时直接去掉磁化因子。沿坐标轴移近不减，沿对角面反射将两个非负坐标 $a,b$ 由 $(a+b,0)$ 移成 $(a,b)$，在同一侧取原点与 $(a,b)$，所用反射面是第一坐标减第二坐标等于 $a$，其反射像为 $(a+b,0)$。逐次使用并利用坐标对称即得所需下界。对 $|y|_1\le\lfloor\delta R\rfloor$ 求和即可。

**由第二条到第一条。** 把 $y$ 限制在 $Q_R$，也把 $u$ 取在 $Q_R$，则
$\sum_{y,u\in Q_R}K(y-u)\gtrsim R^3\sum_{v\in Q_R}K(v)$，因为每个位移至少出现 $R^3$ 次。由 $K\le G^2$ 和分壳，去掉 $|u-y|_\infty<\epsilon R$ 的损失至多 $C\epsilon^{3-2p}R^3D_R$。选定充分小的 $\epsilon$ 后，在余项中 $G(u-y)\le C_\epsilon a_R$。由[荷二投影下界 (2)](../switch/junction.md)及 $(Gf)_y\gtrsim\sqrt{a_R}$ 有
$$
 Z_f\ge \sum_{y\in Q_R}(Gf)_y \sum_{u\in Q_R} f_u\frac{K(u-y)}{G(u-y)}
 \gtrsim_\epsilon D_R/a_R=X_R .
$$
$(Gf)_y$ 的下界由粗倍增及 $Q_R-y$ 含一个半径 $R$ 的完整八分体得到。证毕。

因此在严格增长纪录上，若 $d_R\to0$，则**每个固定的正比例距离**上都有 $k(\lfloor\delta R\rfloor)/g(\lfloor\delta R\rfloor)^2\to0$。确实，出现不趋零的子列就能在该子列的更小固定比例上用第三条，因 $g(\lfloor\delta R\rfloor)\asymp_\delta a_R$，见[纪录尺度的轴向下界](slowdeficit.md#严格增长的纪录)。再用 (2) 的 Cauchy–Schwarz 步和[共同访问定理 (2)](jointgate.md)即矛盾。相同的方差比较与[逐项非负性](../switch/identity.md)允许把一个正亏损方窗嵌在非负光滑窗中，由[四点刚性](../dimer-hit/rigidity.md)传到非退化子列。

这个等价只针对经由 $Z_f$ 的充分条件。若荷二相对衰减确实发生，仍可能有非高斯极限。此时单纯增强普通开迹的单访下界至 $Z_f\gtrsim X_R$ 已无空间，需同时降低共同访问二矩的代价，或改用分离两点的标记。[荷一与荷二的混合上界](chargestar.md)已把一份普通二点替换为荷二二点的平方根，还剩另一份。

## 相关推导

* [多重内壳](thickshell.md)控制单流在多尺度同时访问过少的概率。[不交交替路](exchangeable.md)证明匹配表示中的双标逼近独立读数。[后验二点](postbubble.md)给出有荷二投影时的观测判据。
* [有限分量的单泡界](blockbubble.md)适用于单点拼接且各块有一致范数控制的图。[XY 拼接定理](bloclift.md)只要求各块有统一单泡常数和接点传递上界。[根号对数估计](ratiochain.md)控制两个不同二点势的乘积及双层扰动。
* 三维立方格仍是一个大的双连通块。这里的拼接没有给出任意 $N$ 的三维临界单泡界。有限尺度式 (1) 用到 XY 双定向代数，临界性则用于 $X_R,g(r)$ 的尺度下界和非退化子列的选择。不能把这里的临界幂次结论移植到有序相。
