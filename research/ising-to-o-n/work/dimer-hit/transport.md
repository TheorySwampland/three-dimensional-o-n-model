# 次临界铁磁扰动下的四阶累积量与谱权

本页研究一个假设的高斯子列。对单层模型加入一组可能稠密的铁磁耦合，同时按高斯公式调整线性探针。在一定的次临界范围内，归一化前的四阶累积量以相对误差趋零的精度保持，放大外场上的全部非高斯余项也保持。证明走实正场的微分方程，不用磁化的中心极限定理。

## 归一化

在有限零场自由 Ising 或 XY 模型上取有限观测窗，可用无限体积自由态上的同类窗口。记 $N=1,2$。见[双层极点比较](edge.md)的单位，$Y_i$ 是各点自旋乘一个正系数，单分量协方差 $K$ 满足 $Kv=v$，$v>0$，$\|v\|_2=1$，$\|K\|_{\rm op}=1$。取 $f$ 满足 $a v\le f\le b v$，其中 $a,b$ 为固定正数。写
$$
X_f=\sum_i f_i Y_i^1,\qquad d=-\kappa_4(X_f)/3>0 .
$$
不除以 $\operatorname{Var}(X_f)^2$。沿一列这样的窗口假设 $d\to0$。由逐项的四阶符号，换为 $v$ 后的亏损与 $d$ 可比。

取**逐项非负的对称矩阵** $H$，不要求半正定。置 $z=K f$，要求存在与窗口无关的 $c<1$ 满足
$$
Hz\le c f .
\tag{1}
$$
于是谱半径 $\rho(HK)\le c$，且 $a v\le z\le b v$。令
$$
Q(H)=\sum_{i,j} H_{ij}Y_i\cdot Y_j,\qquad
P_t=\mathbb E e^{tQ(H)/2},\qquad
\mathbb E_t F=P_t^{-1}\mathbb E[F e^{tQ(H)/2}],\qquad
g_t=f-tHz,\qquad 0\le t\le1 .
$$
对角项只给常数。记 $V_t=\operatorname{Var}_t X_{g_t}$，$d_t=-\kappa_{4,t}(X_{g_t})/3$。假设以下任一条件成立。

* **逐点条件。** $B=\max_{ij} H_{ij}/(v_i v_j)$ 满足 $B\sqrt d\to0$。不要求 $K$ 的平方泡图界。例如 $v_i\asymp n^{-1/2}$ 时，固定常数乘由等大块组成的块平均矩阵，只要 (1) 成立且块数为 $o(d^{-1/2})$，即可使用。
* **平方条件。** $\|H_{i,:}\|_2+\|K_{i,:}\|_2\le C v_i$ 对所有 $i$ 一致成立，且 $K$ 的大项满足
  $$
  \lim_{L\to\infty}\limsup \sum_{K_{ij}>L v_i v_j} K_{ij}^2=0 .
  \tag{2}
  $$
  例如三维临界自由立方体的[平方尾部条件](highpass.md#临界自由态上的充分输入)可推出这些关于 $K$ 的条件，且允许 $H=K-\alpha vv^{\mathsf T}$、$f=v$，$\alpha>0$ 为[极点比较](edge.md)中一致的逐项下界。

**定理。** 上述两种情形均有
$$
\boxed{
0\le g_t^{\mathsf T}z-V_t=o(\sqrt d),\qquad
d_t=(1+o(1))d .
}
\tag{3}
$$
误差对 $0\le t\le1$ 一致。令 $h=u d^{-1/4}$，则对任意固定有界区间上的 $u$ 一致有
$$
\log\mathbb E_t e^{h X_{g_t}}-\tfrac12 h^2g_t^{\mathsf T} z
=\log\mathbb E e^{h X_f}-\tfrac12 h^2 f^{\mathsf T}z+o(1).
\tag{4}
$$
在逐点条件下 (4) 的误差为 $O_u(B\sqrt d)$。令 $p_{j,t}$ 为 $X_{g_t}$ 在扰动模型的 Lee–Yang 谱权，按降序并补零。则每个固定 $j$ 满足
$$
\sup_{0\le t\le1}|p_{j,t}-p_{j,0}|=o(\sqrt d).
\tag{5}
$$
在平方条件下还成立
$$
\log P_t=-\tfrac N2\log\det(I-tHK)+o(1).
\tag{6}
$$
例如 $H=K-\alpha vv^{\mathsf T}$，$f=v$，则 $g_1=\alpha v$，故扰动后原探针 $X_v$ 的方差为 $\alpha^{-1}+o(\sqrt d)$，四阶亏损为 $(1+o(1))\alpha^{-4}d$。这给出了[极点比较](edge.md)中余项扰动后同一探针的精确传递系数。

## 补偿线性源

定义
$$
A_t=K(I-tHK)^{-1},\qquad C_t=(\mathbb E_t Y_i^1Y_j^1)_{ij}.
$$
由[协方差比较](edge.md#先加有界的余项)的方程，$0\le C_t\le A_t$ 逐项成立，证明只用 $H$ 逐项非负以及比较解级数收敛。且 $A_t g_t=z$。再以 $h X_{g_t}$ 倾斜，$h\ge0$。记第一分量均值向量 $m$ 以及中心化纵、横向协方差 $L,T$，Ising 只用 $L$。由[正场分量比较](../lee/response.md)，Ising 用 GHS，
$$
0\le L\le T\le C_t,\qquad 0\le m\le h C_tg_t\le h z
$$
逐项成立。置 $D=hz-m$，
$$
\psi_t(h)=\log\mathbb E_t e^{hX_{g_t}}-\tfrac12 h^2 g_t^{\mathsf T} z,\qquad
E_t(h)=-\psi_t(h) .
$$
在固定 $h$ 下对 $t$ 求导，$g'_t=-Hz$ 正好配成均值偏差的平方，
$$
\partial_t \psi_t(h)=
\tfrac12 D^{\mathsf T} H D
-\tfrac12\sum_{ij} H_{ij}\left[(C_t-L)_{ij}+(N-1)(C_t-T)_{ij}\right].
\tag{7}
$$
因此 $\psi_t(h)+\log P_t$ 随 $t$ 非减。有限窗内的微分均由有界性成立。

令 $\Delta_t=g_t^{\mathsf T}z-V_t\ge0$。用[外源的 Lee–Yang 乘积](../loop/overlap.md)，
$$
E_t(h)=\tfrac12 h^2\Delta_t+
\sum_j \big(x_j-\log(1+x_j)\big),
\quad x_j=p_{j,t}h^2/2,
\quad\sum_j p_{j,t}=V_t,
\quad\sum_j p_{j,t}^2=d_t .
\tag{8}
$$
由有界自旋推得有限窗沿单源的矩母函数为指数型，因此没有额外的二次指数因子。对所有 $h>0$，
$$
0\le h g_t^{\mathsf T}D=h E'_t(h)\le 4 E_t(h),\qquad
0\le h^2g_t^{\mathsf T}(A_t-L)g_t=h^2 E''_t(h)\le 12 E_t(h).
\tag{9}
$$
这里撇号对 $h$。确实 $x-\log(1+x)\ge x^2/(2+2x)$，对该项施加 $h\partial_h$ 得 $2x^2/(1+x)$，施加 $h^2\partial_h^2$ 得 $2x^2(3+x)/(1+x)^2$。并且 $E_0(h)\le h^4d/8$。

## 逐点条件的证明

有 $g_t\ge(1-c)a v$，故 (7)、(9) 给出
$$
\begin{aligned}
\partial_t E_t(h)&\le C B E_t(h)/h^2,\\
\partial_t E_t(h)&\ge -C B E_t(h)^2/h^2 .
\end{aligned}
\tag{10}
$$
在 $h=d^{-1/4}$ 上，第一式与 $E_0(h)\le1/8$ 给出 $E_t(h)=O(1)$。由 (8)，每项 $x_j$ 一致有界，故 $\sum_j x_j^2=O(1)$。这证明
$$
\Delta_t=O(\sqrt d),\qquad d_t=O(d).
\tag{11}
$$
再由 (8)，$E_t(u d^{-1/4})\le C(u^2+u^4)$，代回 (10) 积分即得 (4)，包括含零的任意固定有界区间。

## 平方条件的证明

由 $\|H\|_{\rm F}\le C$，且
$$
A_t=K^{1/2}(I-t K^{1/2} H K^{1/2})^{-1}K^{1/2},
$$
有 $\|A_t\|_{\rm op}\le(1-c)^{-1}$。这里非零特征值的对应与 (1) 保证了绝对谱界。恒等式 $A_t=K+tK H A_t$ 给出 $\|(A_t)_{i,:}\|_2\le C'v_i$ 和
$$
0\le(A_t-K)_{ij}\le C'' v_i v_j .
\tag{12}
$$
故 $\partial_t\log P_t=N\sum H_{ij}(C_t)_{ij}/2=O(1)$。由 (7) 后的单调性 $E_t(h)\le E_0(h)+\log P_t$。在 $h=d^{-1/4}$ 上得到 (11)，理由同上。

取 $h=u d^{-1/4}$，$0< u\le U$。由 (9)、(11) 一致有
$$
\sum_i v_i D_i\le C_U u d^{1/4},\qquad
\sum_{ij}v_i v_j (A_t-L)_{ij}\le C_U \sqrt d .
$$
第一式及 $D_i\le h b v_i$ 给出 $\|D\|_2\le C_U$，故
$$
0\le D^{\mathsf T}H D
\le C\|D\|_2\sum_i v_i D_i=O_U(d^{1/4}) .
$$
第二式与 (12)、(2) 给出 $\|A_t-L\|_{\rm F}=o(1)$。具体在 $K_{ij}\le L_* v_i v_j$ 的部分平方和至多 $(L_*+C'')C_U\sqrt d$，余下部分对 $L_*\ge1$ 由常数倍的 $K_{ij}^2$ 控制。结论在 $u=0$ 由连续性延拓。于是 (7) 的第二项由 Cauchy–Schwarz 也是 $o(1)$，故得 (4)。同时 $\|A_t-C_t\|_{\rm F}=o(1)$，于是 $\partial_t\log P_t$ 与 $N\sum H_{ij}(A_t)_{ij}/2$ 相差 $o(1)$，积分给 (6)。

## 从大场残量取回系数

两种证明均得 (11)。在 $u$ 的一个固定小复圆盘内，$E_t(u d^{-1/4})$ 由 (8) 选取在零点为零的全纯支，并一致有界，因为 $\max p_{j,t}/\sqrt d\le C$ 且 $\sum_j p_{j,t}^2/d\le C$。由正规族与 (4) 在实区间的收敛，任意固定阶 Taylor 系数在 $t$ 与 $0$ 之间的差趋零，对 $t$ 一致。这给出 (3) 并对每个固定 $k\ge2$ 给出
$$
\sum_j (p_{j,t}/\sqrt d)^k-\sum_j (p_{j,0}/\sqrt d)^k=o(1).
$$
将点质量 $(p_{j,t}/\sqrt d)^2$ 放在 $p_{j,t}/\sqrt d$ 处。所得正测度支撑在统一紧区间，全部矩趋同。任意两边同时弱收敛的子列上极限相等。远离零的每个谱权重数可由该测度除以坐标平方后恢复，取连续点作截断即得 (5)。趋向零的权本身无需恢复重数。

## 局限

此处 (1) 要求探针调整后仍逐点正且与原探针可比。逐点条件允许块数趋于无穷，但不能由此直接令每个块都缩为一个格点。平方条件也只允许较弱的短程奇性。若 $H=I$，固定长度使 $Q(I)$ 为常数，形式上的高斯方差变化一般就错了。证明三维临界非高斯性仍须解释这个短距离差异如何反馈到宏观。
