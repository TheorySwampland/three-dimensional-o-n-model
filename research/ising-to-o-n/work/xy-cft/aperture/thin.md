# 两弱端的普通响应不足时，真时间也不足

**原格条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取[二荷近纪录](../column/pair.md)的半径 $s$。即 $b_s^2$ 是全格零场真二荷轴值，并有
$$
      b_l\le C_0(s/l)^\rho b_s\quad(1\le l\le s),\qquad
                             3/2<\rho<3 .
$$
$g_s$ 记全格复点积轴值，$\Gamma_s=s^3 b_s$。以下有限零场删弱图只要求 $Q_{Ls}$ 内保留全部原格边及振幅，$L$ 固定足够大，两弱端 $x,y$ 在该盒外。$G,C,\mu_{xy}$ 是当前图的复点积、整数荷矩及质量 $G(x,y)$ 的普通桥。取 $F=\operatorname{unif} Q_{3s}$，
$$
    M=G(x,F)G(y,F)/g_s,\qquad
    P=\mu_{xy}\{\text{命中 }Q_{5s/2}\},\qquad
    H=\Gamma_s^{-1}\int T_{Q_{5s/2}}\,d\mu_{xy} .
$$
$T$ 是真实时间。存在固定 $\zeta>0$ 使
$$
                \boxed{\qquad
                  H\lesssim M^\zeta (P+M)^{1-\zeta} .
                \qquad}                                            \tag{1}
$$
这里不用无高斯聚点或其它半径的增长条件。在[乘积命中纪录](product.md#乘积上界的纪录)上，若母半径 $s$ 合格，放大盒命中上界及 (1) 使 $H$ 至多为 $C A^{-\zeta}$ 乘原命中质量，$A$ 是所用纪录常数。

## 单个近纪录的稀疏集

取 $D=Q_{5s/2}$，$n=|D|$，同一字母也用于均匀概率。写 $A=C(x+y-2D)/g_s\lesssim M$，用普通 Wick。由[两弱端的时间矩](../column/pair.md#消去已释放的辅助偶极)有
$$
                        \int (T_D/\Gamma_s)^2\,d\mu_{xy}
                                       \lesssim A+H .
$$
并且对于任意 $E\subset D$、固定的 $0<\theta<(3-\rho)/3$ 和充分大的奇数 $m$，
$$
       \int (T_E/\Gamma_s)^m\,d\mu_{xy}
                 \lesssim_m (|E|/n)^{\theta m}(A+H).               \tag{2}
$$
确实按[两弱端的稀疏集 (1)](../../non-gaussianity/fourarm/sparse.md)选标记。边长 $l$ 的子格上，分离项中至多四枚位置变量留在实际弱链上。用[单纪录的输出 (3)](../column/pair.md)，先消去每枚释放偶极自己的分母，再对未用的 $m-4$ 个位置变量按 $E$ 计费。若其辅助位置保留，用边缘概率 $O_m(l^{-3})$ 后仍可对原位置限制在 $E$ 求和。因此每一层除以 $(A+H)\Gamma_s^m$ 后的分离项至多
$$
 C_{m,L'}(l/s)^{(3-\rho)m-15-3\rho}
           \min\{1,(|E|/n)(s/l)^3\}^{m-4}.
$$
这里 $L'$ 为分格倍率。选 $m$ 满足 $\theta m<m-4$、$(3-\rho-3\theta)m>15+3\rho$，再选 $L'$ 大即可求和，底层用 $\Gamma_s\gtrsim s^{3-\rho}$ 和非空时 $|E|/n\gtrsim s^{-3}$。不含稀疏因子的两链二次矩已经由单纪录估计支付。固定倍率改变 $s$ 只改比较常数。

## 平均一枚辅助端

取边长为 $s/10$ 量级的格块 $V\subset Q_{3s}\setminus D$，$V$ 也表示其均匀概率。每个 $i\in D$ 有 $G(i,V)\gtrsim g_s$，用[近纪录的普通行](../column/pair.md#普通行下界)。先看 $x$ 与 $V$ 之间的桥，记 $X=G(x,F)$。对 $v\in V$ 用上节的二次矩估计，完整邻域条件只用于格块 $D$，所需外根只须在 $D$ 外。此时 $C(x+v-2D)/g_s\lesssim X$，由 $G(v,D)\lesssim g_s$ 及普通 Wick，$G(x,V)\lesssim X$。对 $v$ 平均再用 Cauchy，$H'=\int T_D\,d\mu_{xV}/\Gamma_s$ 满足 $(H')^2\lesssim X(X+H')$。故
$$
           \sum_{i\in D} C(2i-x-V)\lesssim \Gamma_s X.
$$
对 $y$ 同样成立。这里也可直接用[两弱端相对矩 (1)](../../non-gaussianity/fourarm/pair.md)中的单纪录修改，分离项的普通外腿未用任何距离下界。

设 $Y=G(y,F)$，可设 $XY>0$。给定 $B\ge1$，删去 $D$ 中满足 $G(x,i)>BX$ 或 $G(y,i)>BY$ 的点，删去集合 $E$ 的占比至多 $C/B$。由[同号三角](../../large-charge/collisionlimit.md)有
$$
 C(2i-x-y)G(i,V)
   \le C(2i-x-V)G(i,y)+C(2i-y-V)G(i,x).
$$
在留下的点上求和，上界为 $C B\Gamma_s XY$。删去点用 (2) 及命中质量作 Hölder。因此
$$
          H\lesssim B M+B^{-\theta}P^{1-1/m}(A+H)^{1/m}.
$$
先取 $B=1$ 得 $H\lesssim M+P$，代回再取 $B=(1+P/M)^{1/(1+\theta)}$ 即证 (1)，其中 $\zeta=\theta/(1+\theta)$。
