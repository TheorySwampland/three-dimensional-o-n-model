# 区域场腿的同簇次数与贯穿路的邻域

**研究推导，待复核。** 取三维最近邻铁磁 XY 图，$\beta=\beta_\chi$，普通边允许任意删弱。取非负场 $h$，$g\le h$，$f$ 为任意非负测试。记对齐时横向核为 $K_h$。[横向 FK 簇](merge.md)上分别以 $G_C,F_C$ 记 $g,f$ 的簇量。写 $\mathcal T_r$ 为[标准固定端柱](../../os/vector/twist.md#把三维环带压到一个标准柱体)的角曲率，定义
$$
      L(R)=1+\sum_{\substack{j\ge0\\ 2^j\le R}}\sqrt{1+\mathcal T_{2^j}}.
$$

## 条件于端点相连的接触量

若 $g$ 逐点有界，支撑直径至多 $R$，则
$$
 \boxed{\qquad
      \mathbb E_h\sum_C F_C G_C^2
             \le C L(R) K_h(f,g).
 \qquad}                                                           \tag{1}
$$
常数允许依赖 $g$ 的逐点上界，无需 $h$ 的同类上界。特别在任意删弱图上，按 $F_C G_C$ 取簇后，读其 $G_C$ 的条件均值至多 $C L(R)$；若标准柱曲率有界，至多是对数。没有要求端点响应本身有尺度下界或只落在某个大簇上。

展开 $G_C^2$ 的点对。距离小于 $16$ 的项，由 $g$ 一致有界，直接放大到 $C G_C$。对其余项，取二进 $r$ 使距离属于 $[16r,32r)$。将全格分成边长 $r$ 的不交格块，记 $g_B=g\mathbf1_B$。只要有符合的点对，整对格块 $B,B'$ 都被该文的内外环带分开。因而在当前普通图上有
$$
             K_{g_B+g_{B'}}(g_B,g_{B'})
                                 \le6\mathcal T_r
$$
由[两端曲率的逐边比较](../../lee/phase/rayleigh.md#标签相位与重定向)。
按[只改一组场腿 (1)](mask.md)对整个 $B,B'$ 的所有点对同时使用，取 $u=g_B,v=g_{B'}$，仍留在原场 $h$ 中，这一对格块代价至多
$$
             C\sqrt{1+\mathcal T_r}\ K_h(f,g_B+g_{B'}).
$$
每格块只与有界个格块相配，故按 $r$ 求和得到 (1)。这里若把末项换成撤场磁化，求和将失去大部分信息。

记 $\mathcal H_g$ 为所有触及 $g$ 的支撑的横向 FK 簇之并。由 $K_h(f,g)=\mathbb E_h\sum_C F_C G_C$ 及 Cauchy，
$$
   \boxed{\qquad
         \mathbb E_h\sum_{i\in\mathcal H_g} f_i |Y_i|
                    \ge c K_h(f,g)/L(R).
      \qquad}                                                       \tag{2}
$$
这只计在无横向鬼点时已经存在的连接。连接到 $g$ 后重复接触不再增加左侧。

## 给定支撑后的邻域

给定真实 $\mu_{uv,h}$ 的一条路及全部余振幅，其中 $u+v=h$ 且 $h$ 逐点有界。设图直径至多 $R$，保留的普通边强一致有正下界。记路的支撑为 $S$，$A$ 是[原横向 FK 表中含这条路的簇](../arm/attach.md#路径给定后的补开)，$r_y=|Y_y|$。写 $\Omega=V\setminus S$，$b_i=\sum_{x\in S}J_{ix}$，$\widehat K$ 为这个有孔图中纵场 $h+b$ 的横向核。则
$$
  \boxed{\quad
   \mathbb E[r_y\mathbf1_{y\in A}\mid\gamma,q]
       \gtrsim \mathbf1_{y\in S}
                 +\widehat K(y,b)/L(R).
  \quad}                                                           \tag{3}
$$
在 $S$ 内把核置零。事实上[有孔图 (1)](contact.md#有孔图上的场接触)取第一行，再在该图对 $g=b$ 用 (2) 即得。这里 $q$ 为已抽路的余振幅。

再假定[非零全格距磁场极限](../normalization.md)，写 $a_s^2=\langle z_0\bar z_{s e_1}\rangle_\infty$。固定 $y$，$1\le s\le R$，在 $y$ 的充分大固定倍 $s$ 邻域完整，$m_y(h)\le\epsilon a_s$，$\epsilon$ 充分小。记 $E_{y,s}$ 为在 $y+Q_{3s}$ 内的路径支撑 $S$ 在某坐标方向的投影覆盖连续 $s$ 层。则
$$
     \mathbb E[r_y\mathbf1_{y\in A}\mid\gamma,q]
                      \gtrsim a_s/L(R)
                           \qquad\text{在 }E_{y,s}\text{ 上}.        \tag{4}
$$
这是[线磁化和有孔图 (3)](contact.md#在弱场内部的下界单位)的逐点证明。只须在 $y$ 的旧场磁化上有小量，因指定线表的响应下界只涉及完整普通图在零场下的二点。

## 无标记路的局部命中

设 $M_{y,s}=\mu_{uv,h}(E_{y,s})$，保持 (4) 的条件。由[改色的正部估计 (8)](thin.md#逐路微分)取 $f=\delta_y,w=\mathbf1_{E_{y,s}}$，得到
$$
 \boxed{\qquad
     M_{y,s}\lesssim 1+\left[L(R)\,m_y(h)/a_s\right]^2 .
 \qquad}                                                            \tag{5}
$$
在 $L(R)m_y(h)/a_s$ 充分小时还有线性界 $M_{y,s}\lesssim L(R)m_y(h)/a_s$，因为 (8) 可令 $t=1$。若路连接两组距 $y$ 均超过 $3s$ 的端点，命中 $y+Q_s$ 已蕴涵 $E_{y,s}$。

(5) 也能局部化到较小的 $L$。若在 $y+Q_D$ 内普通边完整且原场为零，$D\gg s$，并且全正外界的磁化 $W_{\lfloor D/4\rfloor}\le\epsilon a_s$，则 (3) 中只保留 $b$ 在 $y+Q_{\lfloor D/2\rfloor}$ 内的部分，可将 (4)、(5) 的 $L(R)$ 替换成 $L(D+2)$。
确实 $\widehat K(y,b_{\rm 近})$ 仍至少是加上近场前后磁化的增量。加前可补回小盒内的缺点与缺边，再在距 $y$ 为 $\lfloor D/4\rfloor$ 外全钉正，故适用这个新上界。加后所需的线下界完全不变。若 $s$ 有界，以上局部下界直接由线上的任一点和有限步比较得到。

在中心有 $m_y\lesssim a_R$ 且 $s$ 与 $R$ 为充分小固定比例时，(5) 只给 $O(L(R)^2)$。它尚不能消去各层的和，也不能排除大曲率。
