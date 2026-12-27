# 正驻定场的互离小事件与一份远端乘子

**研究推导，待复核。** 取[实驻定磁场](../realization/positive.md)、[真实核](actual.md)及[共同任意高度的谱窗](../analytic/highcut.md)。$P=P_t$，报告律为 $p_t$。全篇的非负因子均在 $[0,1]$。允许只在自己的支撑内使用私有数，同一区内可有任意多个已给定的祖先或后代，须把实际用到的未处理输入全部计入自己的支撑。不同区在给出磁场以后使用独立的私人实验。下文把联合概率亦记为 $P$。取 $d\downarrow0$，$\epsilon>0$ 预先固定。

## 有限个因子及任意一份外测

给任意 $J>0$ 和固定整数 $k_0\ge1$，可在共同小实球上有
$$
 \begin{aligned}
  |P(U V)-P(U)P(V)|
       &\le C d^{\epsilon\gamma} P(U)P(V)+d^J,\\
  \left|P\!\left(H\prod_{i=1}^k F_i\right)
                    -P(H)\prod_{i=1}^k P(F_i)\right|
       &\le C_{k_0}d^{\epsilon\gamma}
                             P(H)\prod_{i=1}^k P(F_i)+d^J ,
                                  \qquad k\le k_0.                 \tag{1}
 \end{aligned}
$$
第一式要求 $U$ 在球内，$V$ 在同心扩大至少 $d^{-\epsilon}$ 倍的球外。第二式要求每个 $F_i$ 都在这样一只内球，其余 $F_l$ 及 $H$ 在相应扩球外。允许 $H=1$。长方体或立方体只需取外接球，已给正幂的间隙可先略减 $\epsilon$ 以留固定常数。

式 (1) 是[任一球与外部的相对估计](../analytic/highmix.md#字母整批和相对预测)的直接应用。可取 $0<\gamma<\gamma_o$，所有待剥离的内因子在平均掉私有数后对共同反号不变时还可取 $1<\gamma<\gamma_e$。取该处 $M>(J+2)/\epsilon$，先给第一式的加性误差 $d^{J+1}$，每次把一只球和剩余乘积配对，误差至多传递 $2^{k_0}$ 倍。这已给出所有预定只数的小事件积。若各 $P(F_i)\le C d^\rho$，取 $J>\rho k_0+1$ 即可保留指数 $\rho k$。

## 只数无界

再用[嵌套环的联合估计](../analytic/portion.md)给出的[环的同时估计](../tag/portion.md#需要的环估计) (3)。任给 $J>0$，有
$$
      \boxed{\quad P\!\left(\prod_{i=1}^k F_i\right)
                            \le\prod_{i=1}^k(C_J P(F_i)+d^J)
                      \qquad (1\le k<\infty).\quad}               \tag{2}
$$
其中 $C_J$、参数球和 $d$ 的上界可以依赖 $\epsilon,J$，不依赖 $k$。允许不同的内球半径 $r_i$，要求 $F_i$ 在半径 $r_i$ 的球中，扩大 $d^{-\epsilon}$ 倍的球两两分离。若只要求每个中心距其余支撑至少自身半径的 $d^{-\epsilon}$ 倍，中心须取在自己支撑中，此时先将全部扩球半径缩至三分之一，再略减 $\epsilon$ 即可。

取 $D>6(J+1)/\epsilon$，再定该处的 $T,A,\kappa$。在第 $i$ 个内球和其扩球之间放
$$
            m=\left\lfloor\frac{\epsilon\log(1/d)}
                                        {6\log T}\right\rfloor
$$
段同心环。最里一环内半径 $2Tr_i$，每一环外内半径比 $T$，向外相邻两环内半径比 $T^5$。因 $A\le T$，加宽后相邻两环留空，最外端仍在扩球内。在全组环上取共同的辅助报告，标记 $e_{i,s}$ 按每球从外至内编号。

一次处理第 $i$ 球第 $s$ 段。令 $W$ 为当前环外端之外的非负乘子，包括此前保留的标记，令 $X,Z$ 为本环内外球面芽。把[条件乘积式](../tag/portion.md#条件乘积) (2) 用于 $V=E[F_i\mid X]$，由内外球面分隔，
$$
 \begin{aligned}
    E[W F_i]
       &= E[W E[V\mid Z]]
        \le \kappa^{-1}P(F_i)E W+ E[W e_{i,s} V]\\
       &=\kappa^{-1}P(F_i)E W+ E[W e_{i,s} F_i].
 \end{aligned}
$$
最后一次等号中 $W e_{i,s}$ 相对于 $X$ 已在外侧，私有数也独立。如同[字母的实际实现](../analytic/highmix.md#字母整批和相对预测)，可先将待测字母用本区内的有限实验逼近，再令深度趋于无穷。对每个固定有限布局只须取有限乘积的极限。

在第二项上向内继续。若在第 $s$ 段停，只取 $\kappa^{-1}P(F_i)$，但仍保留前 $s-1$ 段的全部 $e_{i,l}$。若 $m$ 段均未停，丢去 $F_i$ 并保留 $m$ 个标记。然后处理其余球。最后才对全体实际标记乘积使用同时估计，故
$$
 \begin{aligned}
      E\prod_i F_i
          &\le \prod_i\left[
               \kappa^{-1}P(F_i)\sum_{l=0}^{m-1}T^{-Dl}
                               + T^{-Dm}\right].
 \end{aligned}
$$
其中 $T^{-Dm}\le T^D d^{D\epsilon/6}\le d^J$。这就给出 (2)。于是对任意只数且各 $P(F_i)\le C d^\rho$，取 $J>\rho$ 后，联合概率至多 $d^{(\rho-o(1))k}$。特别，(2) 的余量在每只球分别支付，可以随球数同降。上述同时估计只用于 (2)，下文[反射比较](pairtest.md)的所有批数都可预定，只用 (1)。
