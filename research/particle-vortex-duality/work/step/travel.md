# 先取内极限的稀释费用及逐点乘子

**研究推导，待复核。** 在[整表的远距运输](../dilution/total.md#实验和结论)中改用原紫外逐点乘子。实际整数表只需有固定正物理间距，允许各自的中间极限和最后的远距极限有不同程度的集中。

## 坐标

沿用[有符号聚集费用](residue.md#点阵结论)的 $G,C,A(t,\cdot)$、齐次 GG 参数、正方偶周期及 $\Xi^{\rm pt}_{N,L}$ 的乘子。固定 $T\ge2$，取有界整数荷，总变差至多 $K L^2$，点间物理距离至少 $r_*>0$，支撑和归一测度满足
$$
    \frac{x_i}{LT}\in K_0,\qquad
      \rho_{N,L,T}=L^{-2}\sum_i n_i\delta_{x_i/(LT)}
                    \rightharpoonup\rho_T,\qquad
                  \rho_T\rightharpoonup\rho .
$$
$K,K_0,r_*$ 与 $T$ 无关，$K_0$ 紧，每张表中性。第一重极限是每层先取热力学聚点，再送 $N,L\to\infty$，相对速度任意，也允许先对每一张表去格距。最后送 $T\to\infty$。用外层坐标，$Y(F)=J_N(F(\cdot/(LT)))/(TL^3)$，$s=TL^3$，$F$ 为实 Schwartz 一形式。

取固定正物理半径 $r_0$、光滑紧支非负径向概率核 $\xi$，
$$
          S_T=\lim_{\rm in}\|\xi_{r_0/(LT)}*\rho_{N,L,T}\|_{\dot H^{-1}}^2
                                      \ \in[0,\infty] .
$$
允许按内层子列读取。该数与 $r_0,\xi$ 无关，见[格核换算 (11)](residue.md#固定物理间距时的换算)。

## 两套乘子之差

若 $S_T$ 有限，记 $V_T$ 为 $\rho_T$ 的 Coulomb 场，$\lambda=\eta(3/2)/\sqrt{4\pi}$。内层的整表定标与逐点定标只差一项确定费用，
$$
 \boxed{\quad
    \lim_{\rm in}\frac1s
         \log\frac{\Xi^\#(1)}{\Xi^{\rm pt}(1)}
         =\frac{S_T}{2CT^2}+\frac\lambda T\int |V_T|^{3/2}
         =\frac{S_T}{2CT^2}
                    +O\!\left(\frac{1+\log(1+S_T)}T\right).
 \quad}                                                              \tag{1}
$$
若 $S_T=\infty$，左边为正无穷，且取极限前除以对应的平滑能趋于 $1/(2CT^2)$。这里 $\Xi^\#$ 采用[完整格 Maxwell 和自由标量行列式](../localcost/limit.md#结论)，两份测度共用同一真空和同一带荷真磁通，故在任意实窗下乘子之差不变。

**证明。** 在 $x/L$ 坐标下，第一重极限电荷测度是 $\rho_T$ 按 $y\mapsto Ty$ 的推前。平滑能在该坐标等于所定义能量除以 $T$。因此[格交叉能 (11)](residue.md#固定物理间距时的换算)给 (1) 的首项。若 $S_T<\infty$，有 $\|\rho_T\|_{\dot H^{-1}}^2\le S_T$，因 $\dot H^{-1}$ 弱极限仍是给定分布。$V_T$ 在放大坐标变成 $T^{-2}V_T(\cdot/T)$，三半次积分不变。由[标量余项 (4)](residue.md#可变间距和荷量)，最大归一单点荷趋零，故没有原子扣除，正好给 (1) 第二项。$S_T=\infty$ 时，用同页 (3) 的对数增长界即可。

在共同大球外 $|V_T(y)|\le c(1+|y|)^{-3}$，只用中性和共同总变差。球内有[一致弱三半次界](../localcost/measure.md#coulomb-场和紧支化)，故 $1<|V_T|\le(1+S_T)^2$ 部分的三半次积分至多 $c(1+\log(1+S_T))$。更高值部分至多 $\|V_T\|_2^2/(1+S_T)$，由此即得误差。$\square$

## 稀释读数

若 $S_T/T^2\to S<\infty$，则对[闭路半径](../dilution/window.md#实窗半径的闭路读法) $r(F)\le h_*(t)=h$，有
$$
           \lim_{T\to\infty}\lim_{\rm in}
                \frac1s\log \Xi^{\rm pt}[e^{sY(F)}]
                                    =-D_F(\rho)-S/(2C).
                                                                    \tag{2}
$$
$r(F)>h$ 给正无穷。$h>0$ 时同一速度的强、弱缓增分布好大偏差费用是
$$
           h\|v\|_{\rm TV}+S/(2C),\qquad
             \operatorname{div}v=\rho
$$
且 $v$ 为有限向量测度，其余为正无穷。这里 $D_F$ 是[有向费用](../dilution/screen.md#边界偏置)。若 $S_T$ 有限但 $S_T/T^2\to\infty$，则 (2) 的内层极限再除以 $S_T/T^2$ 趋于 $-1/(2C)$，仍只要求 $r(F)\le h$。由 (1) 及[整表的远距运输 (1)–(2)](../dilution/total.md#实验和结论)直接得出。发散时用 $T(1+\log(1+S_T))/S_T\to0$。即使某个 $S_T$ 无穷，归一律始终与整表归一律相同。

例如每个满足共同面积增长的单位阵列，在物理球内总变差至多 $K(1+r^2)$ 且总点数 $O(L^2)$ 时，每点其余点的物理距离倒数之和为 $O(L)$。在 $L$ 分壳内按面积增长求和，在 $L$ 外用总数。故 $S_T=O(T)$，不必指定经验极限是否有面积增长共同常数。逐点乘子此时就有 [U53](../dilution/total.md#实验和结论) 的全部首阶结论，无须另用整表乘子。一般情形只依赖同一份有符号平滑能的大小，未对全体位置的绝对 Coulomb 能作假设。
