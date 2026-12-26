# 优化两轴实场后，反向响应必须几乎全沿同一方向

**研究推导，待复核。** 普通自由立方体，固定 $N\ge5$，$m_*(\beta)=0$。假定[局部反向响应](../oneaxis/reverse.md#必要条件)的固定中心异常。取场支撑 $S=Q_{\lfloor L/8\rfloor}$，考察固定根 $x$。也允许从 $S$ 删去[远处加场 (2)](../oneaxis/perforate.md#删除预算)允许的位置。以下各场都只在 $S$ 上，$S$ 表示删除后的支撑。

固定一个维数 $2\le k\le N-3$ 的子空间 $E$，其中取正交单位轴 $A,Y$。用 $G=Y+\lambda A$，$\lambda>0$ 固定。在 $E^\perp$ 另取单位轴 $Z$。对任意 $E$ 值场 $H$，记
$$
    m=\langle s_x\rangle_H\in E,\qquad
    K_j=\langle Z_x Z_j\rangle_H,\qquad
    C_j=\operatorname{Cov}_H(G\cdot s_x,\Pi_E s_j)\in E .
$$
分量下标如 $Z_x=Z\cdot s_x$。$K_j\ge0$ 由空轴符号图，$m=\sum_j H_j K_j$ 由整体旋转，$|C_j|\le |G| K_j$ 由[实场协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)。

## 终点允许很大的不齐次场

取 $w_*=A_0(\log L/L)^{3/2}$，$A_0$ 充分大。以星号表示只加 $w_* A$ 的参考场图，并令
$$
         M_*=m_*^{\rm ref}\cdot A=w_*\sum_{j\in S}K_j^*,
               \qquad p_j= w_*K_j^*/M_* .
$$
这里 $m_*^{\rm ref}$ 是这个场下的根均值。$p_j>0$，和为一。对 $R\ge2$，定义
$$
      \mathcal C_R=\left\{(u_j)_{j\in S}:u_j\in E,\quad
           A\cdot u_j\ge1,\quad \sum_{j\in S}p_j|u_j|^2\le R^2\right\}.
$$
则在任意 $H=w_* u,\ u\in\mathcal C_R$ 下有
$$
                 |m|\le C R^2 M_* .                               \tag{1}
$$
事实上由[半圆的两背景比较 (4)](../../../ising-to-o-n/work/ising-ii/semicircle.md#两个不同背景的点态比较)，
$$
     |m-M_* A|\le w_*\sum_{j\in S}|u_j-A|\sqrt{K_jK_j^*}
                  \le R\sqrt{M_*(m\cdot A)} .
$$
末步用了 $|u_j-A|\le |u_j|$ 及 $w_*\sum K_j\le m\cdot A$。特别，允许的球约束只按参考响应 $p$ 加权。没有逐点模长上界的要求。

## 一张图上的轴向集中

取 $0<\theta<7/135,\ 0<\gamma<7/71$，再取
$$
    0<2d<3\theta/2,\qquad
    0<\delta(3/2-\gamma)<3\theta/2-2d ,\qquad R=L^d .
$$
令 $w_b=c_\gamma L^{-3+\gamma}\log^{-\gamma}(2L)$。在 $[w_b,w_*]$ 有一组 $dw/w$ 长度至少 $c\log L$ 的场强 $w$，在每个这样的 $w$ 有一张实际场 $H=w u$，$u\in\mathcal C_R$，满足下式。记 $a=m\cdot A>0$，$m_\perp=m-aA$，$g=G\cdot m$。有非负数 $s_j$，只支在 $A\cdot u_j=1$ 上，且
$$
 \boxed{\begin{aligned}
   &g\ge\lambda a,\qquad w\sum_j s_j\ge\delta g,\\
   &\left(\sum_{j\in S}\frac{|C_j+s_j A|^2}{p_j}\right)^{1/2}
                      \le \frac{C a}{w R},\\
   & w\sum_j s_j\,[u_j-(A\cdot u_j)A]=aY-\lambda m_\perp .
 \end{aligned}}                                                      \tag{2}
$$
特别 $w\sum_j|C_j\cdot Y|\le Ca/R$，而 $w\sum_j C_j\cdot A\le-\delta g$。这要求转向 $Y$ 以及 $E$ 中其它轴的协方差**逐点取绝对值再求和**后很小。删去根附近许多点也仍可在相同的 $S$ 上检验。

### 极值和导数

取 $f(w)=\max_{u\in\mathcal C_R}\langle G\cdot s_x\rangle_{wu}$。由[远处加场 (2)、(5)](../oneaxis/perforate.md#每一份保留表上的反向斜率)，$M_*\le C_\theta w_*^\theta$，且在 $[w_b,w_*]$ 内有 $w_p$ 使纯 $A$ 场下根磁化不小于 $c_x/\log L$。因此
$$
             f(w_p)\ge c_x\lambda/\log L,\qquad
             f(w_*)\le C L^{2d}w_*^\theta .
$$
对每张有限图，约束集紧，$f$ 正且局部 Lipschitz。在可导点取任意达到最大值的 $u$，双侧方向比较给 $f'(w)=\sum_j C_j\cdot u_j$。将全体 $u_j$ 绕 $A$ 在正交补中共同反号不改可行性，因此达到最大时 $m\cdot Y\ge0$，故 $g\ge\lambda a$。

对线性泛函 $\sum_j C_j\cdot u_j$，该点同样是约束集上的最大值，否则沿可行线段移动即可提高原目标。约束有严格内点，故有乘子 $\eta\ge0,\ s_j\ge0$ 使
$$
      C_j=\eta p_j u_j-s_j A,\quad
      s_j(A\cdot u_j-1)=0,\quad
      \eta\left(R^2-\sum_j p_j|u_j|^2\right)=0 .
$$
置 $P=\eta R^2$，$B=\sum s_j$，于是
$$
         f'(w)=P-B,\qquad
        B\le |G|\sum_j K_j+\eta\sum_j p_j(A\cdot u_j)
                     \le |G|a/w+P/R .
$$
故 $w f'\ge-|G|a\ge-(|G|/\lambda) f$。由上下端值的对数差，$w f'\le-\delta f$ 的可导点必至少有 $c\log L$ 的对数长度。在这些点，$wB\ge\delta g$ 且 $w P\le C a$，由乘子公式得到 (2) 第二行及 $w\sum C_j\cdot A=w(\eta\sum p_j A\cdot u_j-B)\le w f'$。

对任意 $V\in E$ 垂直于 $A$，在 $A,V$ 平面取共同转动，其反对称生成元为 $J=V A^{\mathsf T}-A V^{\mathsf T}$。对 $H\mapsto e^{tJ}H$ 下的根均值求导，得
$$
         G\cdot Jm=w\sum_j C_j\cdot J u_j=w\sum_j s_j(V\cdot u_j).
$$
左边即 $a(Y\cdot V)-\lambda m\cdot V$，证明末行。

对任一 $D\subset S$，第二行还能给 $w\sum_{j\in D}|C_j+s_j A|\le C a\sqrt{p(D)}/R$。误差特别集中在参考响应能到达的区域。未排除纵向负响应集中在约束 $A\cdot u_j=1$ 上的情形。
