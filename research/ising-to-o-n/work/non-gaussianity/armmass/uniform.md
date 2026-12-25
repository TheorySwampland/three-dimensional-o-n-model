# 普通二点平方和有界时所有有限分量的弱端概率下界

**研究推导，待复核。** 任意固定有限整数 $N\ge2$，任意有限零场铁磁球面图，可有不同的确定半径。令 $G$ 为乘 $\sqrt2$ 的一根实轴的二点矩阵，$P_i(f)=G(i,f),\ \|f\|^2=G(f,f)$。同一平面读数 $z_i=s_i^1+\mathrm i s_i^2$ 已含实际半径，故 $\langle z_i\bar z_j\rangle=G(i,j)$。取非负速率 $v$ 与非负原窗 $F$。写
$$
   H(v)^2=\sum_{ij}v_i v_j G(i,j)^2,\qquad
   B_i(l,h)=\tfrac12\langle z_i^2\bar z_l\bar z_h\rangle,\qquad
     g_i=\frac{v_i B_i(F,F)}{P_i(F)} ,
$$
零分母处取零。沿用[一访映射](../slow/circuit.md#非线性映射)和[实际普通桥](../traceaxis/active.md#普通链的绝对时间)。

## 结论

给定 $C<\infty,\ \eta>0$。存在仅依赖 $N,C,\eta$ 的 $c,\epsilon>0$，使
$$
       \|F\|=1,\qquad H(v)\le C,\qquad
                    1-\tfrac13\langle(\sqrt2\Re z_F)^4\rangle
                              \le\epsilon
$$
时，可以对任意预给的格点集 $D$，在其中选出 $S$，令 $p=g\mathbf1_S,\ u=v\mathbf1_S$。有
$$
    \boxed{\begin{gathered}
       \|g\mathbf1_D-p\|\le\eta,\qquad
       v_i B_i(p,p)\ge c p_i P_i(g)\quad(\text{所有 }i),\\
      \mu_{w,p}\{T(u)\ge c\}\ge c G(w,p)
                        \qquad(\text{所有 }w\ge0).
     \end{gathered}}                                                \tag{1}
$$
例如取 $D$ 为全图，若 $\sum v_i B_i(F,F)\ge b>0$，则 $G(F,p)\ge b-\eta$。这里的 $H(v)$ 只需在**初图**上控制。相比[三、四分量的结论](common.md)，它比二荷 $K(v)$ 的平方根可能大，不能在这个比值发散时把常数视为统一。

## 预先保留的行

由[平方和的初图界](extension.md#设定与结论)，$\|g\|\le C,\ K(v)\le2C^2$。先在 $D$ 内保留 $g_i>0$ 且满足
$$
                        v_iP_i(g)\le M g_i                          \tag{2}
$$
的点，记为 $D_0$。由于
$$
       \|g\mathbf1_{D\setminus D_0}\|^2
           \le\sum_{i\in D\setminus D_0}g_i P_i(g)
           \le M^{-1}\sum_i v_i P_i(g)^2\le C^3/M,
$$
可固定 $M$ 使该范数至多 $\eta/2$。

在 $N=2,3,4$，可对 $D_0$ 用[预留分母 (2)](../arrival/damped.md#在逐点下界中预留分母)，以 $\eta/2$ 为误差，即有 $S\subset D_0$ 满足 (1) 的第一行。下文对 $N\ge4$ 另给统一做法。

## 大实场二分

对 $N\ge4$，直接沿用[按大实场二分](../larger/divide.md#二分过程中只需大实场的正交)，把该处的失效假设换成 (1) 第一行在 $D_0$ 上失败，误差为 $\eta/2$。说明具体接口。若不存在统一正常数和亏损门槛，就有图列使亏损趋零且候选常数趋零。逐图取 $D_0$ 内满足该逐点条件的最大集合 $S$，余集 $J_0$ 仍有 $\|g\mathbf1_{J_0}\|>\eta/2$。依[小重叠估计 (4)](../arrival/subset.md#映射和一个小重叠估计)，取每个子集 $I$ 的 $g_I=g\mathbf1_I,\ v_I=v\mathbf1_I$，有
$$
            \|g_I\|^{4/3}\le C_1 \sqrt{K(v_I)}\,G(F,g_I)^{1/3}.      \tag{3}
$$
因此 $G(F,g_{J_0})$ 有正底，任一联合极限的大实场二次型 $A$ 有 $A(g_{J_0},g_{J_0})\ge A(F,g_{J_0})^2>0$。这里用 $F$ 高斯给 $A(F,\cdot)=G(F,\cdot)$。

在引文的变分中，每次都有一份 $0\le h\le g$，大实场能量恰为父集的一半，且在低权子集 $J\subset D_0$ 有 $B_{v_J}(h,h)\to0$。所需的结论是 $A(h,g_J)=0$，现在由 (2) 和[补入小磁源 (2)](extension.md#设定与结论)给出。因此原来的二分可重复任意固定次，不必假设所有余图的二荷有上界。分成 $m=2^d$ 份后，每份 $A$ 能量都有 $c_0/m$ 的下界。但 $\sum_I K(v_I)$ 和 $\sum_I G(F,g_I)$ 有界，故有一份的两数同时至多 $C_2/m$。由 (3) 它的 $A$ 能量至多 $\|g_I\|^2\le C_3m^{-5/4}$，取足够大的固定 $m$ 即矛盾。

## 同一集合的实际时间

写 $a>0$ 为第一行中已得到的逐点常数。由[核上符号](../traceaxis/active.md#一访的矩阵)，对任意弱端 $w$ 有
$$
             \int T(u)\,d\mu_{w,p}\ge(a/2)G(w,p).
$$
由 (2) 又有 $D_u G p\le M p$，其中 $D_u=\operatorname{diag}u$。所以[单路二访 (2)](cycle.md#记号与结论)给
$$
     \int T(u)^2\,d\mu_{w,p}\le
               C_4 \big(H(u)^2+M^2\big)G(w,p).
$$
事实上 $\operatorname{tr}(D_u G D_u G)\le C^2$，且 $(D_uG)^2p\le M^2p$。在 $T(u)\ge a/4$ 的部分保留至少 $aG(w,p)/4$ 的一阶矩，用 Cauchy 再缩小常数即得 (1) 第二行。
