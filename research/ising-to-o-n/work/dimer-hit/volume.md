# 不假设平方泡图的双层压力界

用[双层极点比较](edge.md)的单位，令 $K$ 为加权单分量协方差除以其最大特征值，$\|K\|_{\rm op}=1$，$r=\operatorname{tr} K^2$。定义
$$
W_i=Y_i\cdot Y_i',\quad W=\sum_i W_i,\qquad
F(q)=\log\mathbb E e^{qW},\qquad q\ge0 .
$$
模型可为零场铁磁自由 Ising 或 XY，分量数 $N=1,2$。下式对任意非负有限窗成立，不需要最高特征值单重，也不用二点函数尺度正则性。

## 一个闭合的微分不等式

**定理。** 对所有 $q\ge0$，
$$
\boxed{F''(q)+\sqrt N F'(q)\ge N r,\qquad
F(q)\ge r\big(\sqrt N q-1+e^{-\sqrt N q}\big).}                       \tag{1}
$$
当 $0\le q<1$ 时，还有[高斯上界](../loop/overlap.md)
$$
 F(q)\le-\frac N2\log\det(I-q^2K^2)
 \le\frac{Nq^2 r}{2(1-q^2)}.
$$
因此任何固定 $0<q<1$ 处的压力一致有界都等价于 $r$ 一致有界。

**证明。** 记 $b_i=\mathbb E_q W_i$。竖直耦合也是铁磁边，所以 $b_i\ge0$。由 Ginibre 或 Ising 的 Griffiths 不等式，$\operatorname{Cov}_q(W_i,W_j)\ge0$。同样有 $\mathbb E_q W_i W_j\ge\mathbb E_0 W_i W_j=N K_{ij}^2$。在 XY 情形将两个角差余弦的积写成和角、差角余弦之和的一半，分别随竖直耦合单调；这一步允许 $i=j$。从而
$$
\operatorname{Cov}_q(W_i,W_j)
\ge N K_{ij}^2-\min(N K_{ij}^2,b_i b_j)
\ge N K_{ij}^2-\sqrt N K_{ij}\sqrt{b_i b_j}.
$$
求和，末项用 $\sqrt b$ 的 Rayleigh 商及 $\sum_i b_i=F'(q)$ 控制。初值 $F(0)=F'(0)=0$，用积分因子两次积分即得 (1)。

## 同时检测两种缺口

在三维临界自由 XY 立方体 $D_R$ 上取指示权。若 $G$ 是点积二点函数，$n=R^3$，则
$$
\lambda\asymp X_R,\qquad
r\asymp \frac{n}{X_R^2}\sum_{|x|_\infty\le R}G_{0x}^2 .
$$
这只需[二点尺度界](../infrared/scale.md)及盒的位移交叠。对平方和，用内半盒的交叠下界和逐坐标单调性控制外半壳即可。因此对任意一列半径，不预设平方泡图，有
$$
\boxed{
\sup_R F_R(1)<\infty
\quad\Longleftrightarrow\quad
\sup_R\frac{R^3 B_R}{X_R^2}<\infty
\quad\text{且}\quad
\inf_R \frac{-\kappa_4(\sum_{D_R}s_x^1)}
 {3\operatorname{Var}(\sum_{D_R}s_x^1)^2}>0 .}                       \tag{2}
$$
这里 $B_R=\sum_{|x|_\infty\le R}G_{0x}^2$。(1) 先从左侧给出泡图上界，之后用[定量极点比较](edge.md)两向传递。特别地，两个所需格点估计可合并为一次**精确参数**的压力检验。在较小固定参数处只能由此读出泡图。

## 平方和发散时的首项

以下仍取三维立方体指示窗，假设此列上
$$
X_s/X_R\le C(s/R)^\eta\quad(1\le s\le R),\qquad\eta>0 .
\tag{3}
$$
[纪录尺度](../infrared/scale.md#纪录尺度与反射块)可以取 $\eta=1$。若 $r=r_R\to\infty$，则有
$$
\begin{aligned}
 F_R(q)&=\tfrac N2 q^2 r+o(r) &&(0\le q<1\text{ 固定}),\\
 F_R(1)&=\tfrac N2 r+o(r) &&(r/\log R\to\infty).
\end{aligned}                                                        \tag{4}
$$
第一式的收敛在任意 $[0,q_0]$、$q_0<1$ 上一致。这里的误差是相对于发散的体积项而言。

**近远分割。** 固定 $0<\delta<1$，写 $K=L+H$，$L$ 只保留距离 $\le\delta R$ 的矩阵元。两块均逐项非负。由 (3) 的行和与远点轴向界，
$$
\|L\|_{\rm op}\lesssim\delta^\eta,\qquad
\max_{ij}H_{ij}\le C_\delta/n,\qquad \|H\|_{\mathrm F}\le C_\delta .
$$
于是
$$
(\operatorname{tr}K^4)^{1/2}=\|K^2\|_{\mathrm F}
\le \|L\|_{\rm op}\sqrt r+\|H\|_{\mathrm F}=o(\sqrt r)
$$
按先 $R\to\infty$ 再 $\delta\downarrow0$ 解释。高斯行列式展开因此给 $F(q)\le N q^2 r/2+o(r)$。反向，(1) 证明中的最小值在近区用几何平均、远区用平方项，合得
$$
F''(q)\ge Nr-C\delta^\eta F'(q)-NC_\delta^2.
$$
凸性与稍大固定参数的高斯上界给 $\sup_{q\le q_0} F'(q)=O_{q_0}(r)$，积分遂证第一式。由单调性先取固定 $q<1$，再令 $q\uparrow1$，得 $\liminf F_R(1)/r\ge N/2$。

**极点上界。** 根据 (3) 和轴向对数凸性，$K_{ij}\ge c/n$。最高单位特征向量 $v$ 满足
$$
\|v\|_\infty\le C\delta^\eta\|v\|_\infty+C_\delta/\sqrt n.
$$
取固定小 $\delta$ 得 $v_i\le C'/\sqrt n$。故存在固定 $\alpha>0$，$B=K-\alpha vv^{\mathsf T}$ 逐项非负，且 $\|B\|_{\rm op}\le1-\alpha$。如[极点比较的证明](edge.md#先加有界的余项)先加入 $B$。这一步的压力增量
$$
\log P_B\le-\tfrac N2\log\det(I-BK)
\le\tfrac N2 r+O_{\alpha,N}(1+\operatorname{tr}K^4)=\tfrac N2 r+o(r).
$$

最后的秩一积分不宜以 $P_B^{-2}$ 估计 $d_B$，以免把首项重复一次。改用 $|M^1|\le H_*=\sqrt{n/\lambda}$。调整后 $V_B\ge1$ 由铁磁单调性，$V_B\le1/\alpha$ 如前。对其 Lee–Yang 乘积求导，并用 Jensen 不等式，
$$
H_*\ge \frac{tV_B}{1+t^2 d_B/(2V_B)}\qquad(t>0).
$$
取 $t=2H_*/V_B$，得 $d_B\ge V_B^3/(2 H_*^2)\ge\lambda/(2n)$，故最后一个秩一场只须另付 $O_{N,\alpha}(1+\log(n/\lambda))$ 的对数代价。于是当 $r/\log R\to\infty$，极点上界也给 $N r/2+o(r)$。这完成 (4)。

## 适用边界

(1) 不处理跨越高斯极点的压力上界；(4) 处理的是 $r$ 无界时的首项。用 (2) 证明三维 XY 主目标仍需独立给出极点压力一致有界，不能用其较小参数的高斯上界替代。
