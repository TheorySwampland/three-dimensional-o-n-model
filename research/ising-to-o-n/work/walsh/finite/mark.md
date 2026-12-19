# 任意正场中的第三标签和两条标记开路

设有限铁磁 XY 模型的 $h,w\ge0$，记
$$
 K=K_{h+w},\qquad S=w^{\mathsf T}K h,\qquad
 p_*=\frac{Z_h\prod_x I_0(w_x)}{Z_{h+w}} .
$$
这里 $Z_h$ 是纵场配分函数，$I_0(a)$ 是 $e^{a\cos\theta}$ 的圆周平均。与[三标签整数估计](release.md)不同，本页允许两条查询不构成全部背景。

**有限图结论。** 对任意 $i,j$，包括同一个顶点，以及每个 $t>1$，
$$
 \boxed{\quad p_* K_h(i,j)
 \le K(i,j)+\frac{e^{(t-1)S}}2
 \left[(K w)_i(Kw)_j+\frac{K(i,j)}{t^2-1}\right].\quad}            \tag{1}
$$
取 $t=1+1/S$ 得
$$
 p_* K_h(i,j)
 \le\left(1+\frac{e S^2}{2(1+2S)}\right)K(i,j)
      +\frac e2(Kw)_i(Kw)_j.                                      \tag{2}
$$
$S=0$ 时在 (1) 取 $t\to\infty$，还可将 (2) 的 $e/2$ 换成 $1/2$。这是逐元界，允许两条非负涂抹，未主张矩阵序。若 $w$ 支撑于一点，则 $p_*\ge1-S$ 且 $p_*$ 至少为 $e^{-S\theta^2/2}$ 在 $[-\pi,\pi]$ 的均值，见[对向扭转界](opposite.md)。对一般 $w$，
$$
 p_*\ge \exp\!\left[-w^{\mathsf T}m(h)-\tfrac12 w^{\mathsf T}K_0w\right].
$$
这是在 $\log Z_{h+w}-\log Z_h$ 中沿场积分，并用 $m(h+\lambda w)\le m(h)+\lambda K_0w$。

## 对齐开路与双标记

先拆 $h=u+v+r$ 成三组非负标签，$w$ 是第四标签。每边将指数按幂展开，副本加标号。每个普通点若有 $2k$ 个半边，圆周积分给出所有无向配对之和，每一配对的 Kronecker 张量系数为 $1/(2^k k!)$。标签处不配对。每条闭路乘以二，开放路径乘以两端标签的点积；两头落在同一标签的开放路径仍保留。取全部标签对齐时的正权概率。公式也可由[相对角分解](../../lee/phase/angle.md)中的路径解释得到。

令 $N$ 为从 $w$ 通向其它三组标签的开放路径数，$N_u,N_v$ 分别为其中终点在 $u,v$ 的数目。另记 $N_{uv}$ 为直接连接 $u,v$ 的开放路径数。写
$$
 F(t)=\mathbb E t^N,\qquad
 A(t)=\mathbb E[N_uN_v t^{N-2}],\qquad
 B(t)=\mathbb E[N_{uv}t^N].
$$
在 $N<2$ 时 $A$ 中的项定义为零。三者为非负系数整函数，有限图上可用边数指数矩支配任意紧集和固定阶导数。对齐处各标签间混合角导数给
$$
 F'(1)=S,\quad
 \alpha=\mathbb E N_u=u^{\mathsf T}Kw,\quad
 \beta=\mathbb E N_v=v^{\mathsf T}Kw,\quad
 B(1)=\gamma=u^{\mathsf T}Kv .
$$
若 $w$ 角为 $\theta$，其余三角度为零，则对 $u,v$ 两角的混合导数除以原对齐配分函数等于
$$
 B(\cos\theta)+\sin^2\theta\, A(\cos\theta).                      \tag{3}
$$
确实，两次微分同一条路时只可能直接连接 $u,v$。不同路径非零的项须分别从 $u,v$ 通向 $w$。

## 逐个放开叶标签

为得到原图上的逐元结论，将每个非零 $w_x$ 接到独立的叶标签 $C_x$。各叶角独立积分时每一叶只给常数 $I_0(w_x)$，余下恰是原图加场 $h$。因此归一化的 $u,v$ 两角混合导数平均等于
$p_* u^{\mathsf T}K_hv$。此处对齐处的一阶导数在叶积分后由反射对称为零。

在配对展开内作此平均。两次微分同一路时，绝对值至多一，总贡献不超过 $B(1)$。不同路径时只可能分别连到某两片叶 $C_x,C_y$，余因子皆是绝对值不超过一的余弦。由 Cauchy–Schwarz，$|\sin\theta_x\sin\theta_y|$ 的平均至多 $1/2$，包括 $x=y$。全部叶角为零时配对的对齐权与合并成一个标签完全相同。故
$$
 p_* u^{\mathsf T}K_hv\le B(1)+A(1)/2 .
$$
若反而将所有 $w$ 边接到同一自由标签，(3) 的平均仍给出同一右端，但左端变成含有该自由顶点的图上的查询，乘以 $p_0=\int F(\cos\theta)\,d\theta/(2\pi)$。额外正场 $r$ 存在时，Rayleigh 的全切割比较一般不足以把这两个查询逐元比较。

## 双标记的上界

对所有 $t\ge1$ 有
$$
 A(1)\le A(t),\quad
 F(t)\le e^{S(t-1)},\quad
 B(t)\le\gamma e^{S(t-1)},\quad
 (t^2-1)A(t)-B(t)\le (t^2-1)\alpha\beta F(t).                    \tag{4}
$$
第一式显然，第二式由[相对角实零点](../../lee/phase/angle.md)的因子 $1+s(t-1)$ 直接得到。

**披露 $u,v$ 间的路。** 在 $B$ 的计数中标记一条直接开路，从 $u$ 端起记录有序的边类型和各次经过的配对。设在普通点 $x$ 已用 $d_x$ 个配对，剩余配对数为 $k_x$。选取每类边的不同副本所得下降阶乘恰消去已用副本的边权阶乘，剩余为通常的边权。该点的角积分系数与余图系数之比为
$$
 2^{-d_x}\frac{k_x!}{(k_x+d_x)!}
 =2^{-d_x}\int_0^1 s^{k_x}\,d\lambda_{d_x}(s),\quad
 d\lambda_d(s)=\frac{(1-s)^{d-1}}{(d-1)!}ds\quad(d\ge1),
$$
$d=0$ 时取 $\delta_1$。于是余图每个普通半边得到乘子 $\sqrt{s_x}\le1$，标签半边乘子为一。标记开路的点积等于一，它不接触 $w$ 标签。余图仍是铁磁 XY 模型，所有内部耦合和标签耦合都只减不增。每个这样的余图在夹角参数 $t$ 处相对于其对齐配分函数的比，至多为 $\exp((t-1) S')$。由两组标签 $w$ 与 $u+v+r$ 的 [Rayleigh 比较](../../lee/phase/rayleigh.md)，$S'\le S$。对所有已披露路径与削弱量作正权求和，得到第三式。披露整条带两端的路是这一步可用无额外电荷余图的原因。

**实稳定性。** 令 $z_a=e^{\mathrm i\phi_a}$ 为各标签变量，$\mathcal Z$ 表示按对齐值归一的配分函数。用[单点标签导数](site.md#单点条件角的正分式)中的逐边逼近，在清去单项式分母后，标签多项式为非负系数的实稳定多项式。故在各 $z_a>0$ 时，$D_a=z_a\partial_{z_a}$ 满足
$$
 D_uD_v\log\mathcal Z\le0.
$$
确实，固定除 $z_v$ 外的正变量，$D_u\log\mathcal Z$ 作为 $z_v$ 的函数在上半平面虚部非正，其在正轴的实导数不正。单项式只给常数项。有限逼近及导数在不含零的复紧环带上一致收敛，故此式传至原模型。

取 $z_w=e^s$，其余为一，$t=\cosh s$。此时 $\mathcal Z=F(t)$，由 (3) 的解析延拓，
$$
 D_uD_v\mathcal Z=(t^2-1)A(t)-B(t).
$$
又 $D_u\log\mathcal Z=-\sinh s\,g_u(t)$，其中 $0\le g_u(t)\le g_u(1)=\alpha$。这是因为每个逼近的 $g_u$ 为极点小于 $-1$ 的正留数分式之和，公式与[整数修正](release.md)的 (4) 相同。$v$ 同理。对数混合导数的不等式即给出 (4) 最后一式。

综合得
$$
 A(1)\le e^{(t-1)S}\left(\alpha\beta+\frac{\gamma}{t^2-1}\right),\qquad t>1.       \tag{5}
$$
代入逐叶平均的上界即可。若需逐点，先在任意背景上额外加 $\epsilon e_i,\epsilon e_j$ 作为 $u,v$，除以 $\epsilon^2$ 再令 $\epsilon\downarrow0$。这就证明了 (1)、(2)。
