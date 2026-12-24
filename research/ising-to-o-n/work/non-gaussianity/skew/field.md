# 振幅场与普通磁场的两式比较

**研究推导，待复核。** 三维最近邻铁磁单位球面，$N=3,4$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，也可取任一 $m_\beta=0$ 的正温度参数。将颜色分成维数 $d,e\in\{1,2\}$ 的两块 $A,B$，$X,Y$ 分别为两块中的一根实单位轴，置 $q_i=|P_A s_i|^2-d/N$。以下无须 W。

## 对齐次振幅场的上界

以 $P(h)$ 为[齐次振幅压强](../cascade/field.md#齐次响应)，$\mathcal M(h)=\max(P'_+(h),-P'_-(-h))$。写 $M_0(t)$ 为普通齐次磁场 $tX$ 中的磁化，可用相应压强的右导数。若固定 $0<\alpha\le 1/5$ 满足
$$
                      M_0(t)\le C t^\alpha\qquad(0<t\le1),
$$
则有
$$
       \boxed{\qquad
                   \mathcal M(h)\lesssim h^{2\alpha/(1-\alpha)}
                                         \qquad(0<h\le1).
               \qquad}                                              \tag{1}
$$
用[场下横向平方和 (1)](../../uniform-phase-diagram/ordering/bubble.md#结论)给出的 $\alpha=1/125$，得到 $1/62$，稍强于[单点支配](../cascade/power.md)的 $2/125$。这个幂仍不足以排除[薄层场的必要增长](../cascade/plate.md)。

这里的主要输入是下一节的有限图 Ward 不等式。把磁场取为 $h$ 乘以振幅上界的平方根，即可使压强比较中的误差闭合。

## 在振幅场上叠加磁场

在边长 $L$ 的偶周期立方体、体积 $V=L^3$ 上，给零场权加上
$$
                         h\sum_i q_i+t\sum_i X_i,\qquad h,t>0 .
$$
期望记为 $\langle\cdot\rangle$，写
$$
 \begin{gathered}
        m=\langle X_0\rangle,\qquad
        U=\langle X_0^2-Y_0^2\rangle,\qquad
        G_X(i)=\langle X_0 X_i\rangle,\quad G_Y(i)=\langle Y_0Y_i\rangle,\\
        \chi_Y=\sum_i G_Y(i),\qquad
        W=\sum_i\langle X_iY_iY_0\rangle,\qquad
        S=\sum_i\langle X_0Y_0 X_iY_i\rangle .
 \end{gathered}
$$
对全图作 $\partial X_i=Y_i,\ \partial Y_i=-X_i$ 的共同旋转。分别将 $Y_0,X_0Y_0$ 乘在权上再取导数，得
$$
                 m=t\chi_Y+2h W,\qquad
                      U=t W+2h S.                                  \tag{2}
$$
给定所有振幅 $a_i=q_i+d/N$ 以后，两块角变量独立。第一块是带共同轴非负场的 Ising 或 XY 模型，第二块是零场模型。振幅的后验满足[格条件](../spur/lock.md#第一枚根不能单独消失)，因为 $h$ 场只贡献单点因子。条件 $X_i$ 均值和 $X_0X_i$ 二点都非负且随各 $a_j$ 不减，条件 $Y_0Y_i$ 二点非负且不增。确实只须对各块用 Griffiths 或 Ginibre，第一块带场时将磁场接到共同幽灵点。于是
$$
                  0\le W\le m\chi_Y,\qquad
                   0\le S\le\sum_i G_X(i)G_Y(i).                    \tag{3}
$$
所有式子包括 $i=0$。由 (2) 有 $\chi_Y\le m/t$，故 $t W\le m^2$。

非零动量上的[周期高斯支配 (5)](../../uniform-phase-diagram/ordered/torus.md#二块与全图之差)给 $\widehat G_X(p),\widehat G_Y(p)\le C|p|^{-2}$，取 $p\in(-\pi,\pi]^3$。此处将 $\exp(hq+tX)$ 并入同一份单点先验。位移比较中的镜像两边仍有完全相同的单点权，沿边的平方差形式、正核及望远镜均不变。又 $\widehat G_Y(p)\le\chi_Y$。非零动量先在 $|p|\le \chi_Y^{-1/2}$ 用 $C\chi_Y |p|^{-2}$，其余用 $C|p|^{-4}$，分壳得两段总和除以 $V$ 后至多 $C\sqrt{\chi_Y}$。空段及截止低于最小非零频率时也成立，后一情形用 $O(L)$。零频率项用 $\widehat G_X(0)=V m^2+\partial_t m$。这就给
$$
 \boxed{\qquad
 U\ \le\
      m^2+2h\left[\left(m^2+\frac{\partial_t m}{V}\right)
                             \frac{m}{t}+ C\sqrt{\frac m t}\right].
          \qquad}                                                   \tag{4}
$$
除振幅格条件及两块角变量的单调性外，这里没有用到二次场下的四阶符号。

## 凸性闭合

以 $p_L(h,t)$ 记先前双场相对零场的对数配分除以 $V$。在 $t=0$ 两块各自旋转不变，故 $\partial_h p_L(h,0)=(de/N)U(h,0)$。增大 $t$ 时，$U$ 不会减小。第一项 $\langle X_0^2\rangle$ 在给定振幅下由 Griffiths 或 Ginibre 随 $t$ 不减，第二项 $\langle Y_0^2\rangle$ 在给定振幅下恒定，且带场振幅边缘随 $t$ 随机递增，见[同向场比较](../cascade/power.md#有限图的随机支配)中的角配分导数。因此 $P'_+(h)$ 可用 $p_L(2h,0)$ 的 $h$ 偏导上极限估计，再用 (4) 中任意 $t>0$ 的右端。具体由从 $h$ 到 $2h$ 的割线即可。以下在有限图使用 $2h$ 作为振幅场。

固定 $T>0$。在 $[T,2T]$ 可选到 $t=t_L$ 有 $0\le\partial_t m\le1/T$，因为 $0\le m\le1$。同时
$$
 \begin{aligned}
    m(2h,t)
      &\le \frac{p_L(2h,4T)}{2T}\\
      &\le\frac{p_L(4h,0)+p_L(0,8T)}{4T}.
 \end{aligned}
$$
首步用磁场凸性及 $p_L(2h,t)\ge0$，后者由零场均值给出。次步用 Cauchy。先固定 $h,T$ 再取热力学上极限，置
$$
               M=\frac hT\,\mathcal M(4h)+2 M_0(8T) .
$$
这就上控了 $m$ 的上极限。由 (4)，并交换两块以处理负振幅场，得
$$
      \mathcal M(h)
           \le C_0\left(M^2+\frac hT M^3
                                      +h\sqrt{M/T}\right).           \tag{5}
$$
这里 $C_0$ 与 $T,h$ 无关。没有要求双场的热力学导数连续。

写 $\zeta=\alpha/(1-\alpha)$，故 $0<\zeta\le1/4$。取 $T=K h^{1+\zeta}$，$K\ge1$ 固定充分大。若 $\mathcal M(4h)\le K(4h)^{2\zeta}$，则 $M\le C_1 K^\alpha h^\zeta$。$8T>1$ 时仍可用磁化至多一。因此 (5) 给
$$
       \mathcal M(h)\le C_2\left(
             K^{2\alpha} h^{2\zeta}+K^{3\alpha-1}h^{2\zeta}
                                +K^{(\alpha-1)/2} h^{1/2}\right)
                  \le K h^{2\zeta}.
$$
所有常数先于 $K$ 选定。以 $1\le h\le4$ 上的平凡界为起点递推即得 (1)。
