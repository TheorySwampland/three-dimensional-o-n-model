# 无界柱纪录下大荷多项式的低能谱权

**原格推导，待复核。** 三维临界最近邻零场 XY 取自由柱，假设[非零全格距磁极限 W](../normalization.md)。用[标准柱传递](../../lee/spectrum.md)的横截面 $B_R=[-4R,4R]^2$、归一化传递 $A=K/\lambda_0$、单位真空 $\psi_0$。$\Pi(E)$ 为 $-\log A$ 在 $[0,E]$ 的全部正交谱投影。所有多项式
$$
                      F=\sum_{P\ge0,\ |P|=q} c_P z^P
$$
都限于一层，系数非负，至少一项不为零。记
$$
   V_R(E,F)=\frac{\|\Pi(E)F\psi_0\|_2}{\|F\psi_0\|_2},
    \qquad h_j=1/(j^3a_j) ,
$$
$a_j^2$ 为全格自由轴距 $j$ 的点积，$M(h)$ 为全格齐次纵场的磁化，$W_j$ 为立方盒外全正的中心磁化。

## 结论

取任一假想无界[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)纪录
$$
            T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j\to\infty .
$$
固定常数 $0<c_1<c_2<\infty$ 及 $0<C_0<\infty$。以下一致于
$$
                   c_1 T\le q\le c_2 T,\qquad E\le C_0 q/R .
$$

* 仅用 W，取[单臂指数](../charge/soft.md#一臂与软场) $\theta<1/2$。若 $F$ 的全部单项式合计仅用 $N$ 个点，则
$$
       \boxed{\qquad
       V_R(E,F)\le
        \left[C a_R T^\theta \sqrt{1+N/T}\right]^q .
             \qquad}                                               \tag{1}
$$
特别地，对任意 $\epsilon>0$，$N\le T^{1-2\theta-\epsilon}/a_R^2$ 时至多为 $e^{-c_\epsilon q\log T}$。若支撑点数 $O(R)$，至多为 $e^{-c q\log R}$。这里 $T\le C R$，$\Delta>1/2$。

* 另加单侧输入
$$
           M(h_j)\le C a_j\quad\text{于 } j=\lfloor R/T^{1/3}\rfloor .      \tag{2}
$$
则**整层**的任意上述 $F$ 都有
$$
       \boxed{\quad
       V_R(E,F)\le (C_\nu T^{-\nu})^q
                  \qquad (0<\nu<(D_2-\Delta)/6) .
             \quad}                                                \tag{3}
$$
若只在某个 $j\in[R T^{-1/2+\epsilon},C R T^{-1/3}]$ 有 (2)，$0<\epsilon<1/6$，仍有 (3)，此时可取 $0<\nu<\epsilon(D_2-\Delta)$。常数也可依赖固定的输入常数。所用磁化上界不涉及正场指数质量和二阶矩长度。

[有限时段正场的谱权](../../large-charge/pulse.md#临界纪录上的二择一)控制的是正场施加在真空后所得的向量，在相应区间还须比较刚度 $\rho(h)$ 与 $T/R$。这里用一次同号荷多项式，结论是除以它的实际范数以后的统一上界。

## 只读一张硬层

在无限长柱中给定时间 $R$ 层的角表 $\omega$。时间零处条件均值满足
$$
      \mathbb E[F(z(0))\mid z(R)=e^{\mathrm i\omega}]
                   =\frac{A^R(F\psi_0)(\omega)}{\psi_0(\omega)} .
$$
这是两层联合密度的公式。给定该层后，按[任意整数荷的边界比较 (2)](../../continuity/order.md#正边界的极端性与四单位电荷)，每项模至多是时间 $R$ 全正时的对应荷矩，记作 $C_+(P)$。比较先在有限长柱作，再向后延伸到无穷。因而
$$
       \|\Pi(E) F\psi_0\|_2\le
               e^{RE}\|A^R(F\psi_0)\|_2
                \le e^{RE}\sum_P c_P C_+(P) .                        \tag{4}
$$
真实条件核只在分母 $\psi_0$ 中出现，取范数时消去。自由侧壁的点仍离所固定层 $R$。

记 $N_0=\lfloor R/2\rfloor$，$w=W_{\lfloor N_0/8\rfloor}$。有
$$
                    C_+(P)\le w^q,\qquad
                    w\le C a_R T^\theta .                          \tag{5}
$$
首式由[同号比较 (4)](packing.md#物理同号源的比较)逐枚取出，再把每一枚的均值增边增场到全正盒外，末式是单臂估计及正规变化。故 (4) 与[稀疏表下界 (5)](norm.md#稀疏支撑的另一种下界)给 (1)。其中 $a_R T^\theta\lesssim T^{-c}$ 由 $T\le CR$ 及 $\Delta>\theta$ 得到。

## 用有限场改善单臂

令 $n=\lfloor N_0/40\rfloor$。在边长 $2n+1$ 的内盒加场 $h_j$，其外按[内外环带](../charge/soft.md#一臂与软场)的同一 Ward 分解得到
$$
               w\le W_{5n}\le M(h_j)+C T/(n^3 h_j) .                 \tag{6}
$$
确实内盒场配回自身的一项先去掉外场，再补齐到全格齐次场；内外端横向曲率至多 $6\mathcal T_n$。因此若 (2) 在所说的任一 $j$ 成立，$T(j/R)^3\le C$ 给 $w\lesssim a_j$。按正规变化取充分小的固定 $c_3>0$，令 $s=\lfloor c_3j\rfloor$。则
$$
                 s\le N_0/1000,\qquad w\le\epsilon_0 a_s ,
$$
$\epsilon_0$ 取[同号荷比较](packing.md#适用区域)所需常数。

## 把全部标签放在同一层

记 $r=\lfloor R/\sqrt q\rfloor$。只需考虑 $s\ge r$，在 (2) 的两个区间内均有 $s/r\to\infty$。取 $0<\alpha<D_2-2\Delta$，把这一层分成 $B\le C (R/s)^2$ 个直径至多 $s$ 的片。对其中一张表 $P$，令各片标签数为 $q_i$。将每片的中心作为局部原点。固定层诱导的纵场在局部 $Q_{N_0}$ 以外，穿过自由侧边的部分只涉及删弱。故[任意阶同号加入 (2)](packing.md#结论)可用，其余片的正标签允许作为背景。于是
$$
   C_+(P)\le(C w)^q\prod_{i=1}^{B}\prod_{k=1}^{q_i}
                             \max\{k^{-\alpha/2},s^{-\alpha}\}.
$$
把各片内的序号 $k$ 全部从小到大排列，排第 $l$ 的序号至少是 $l/B$。因 $q\le C R$，$B$ 可用 $C(R/s)^2$ 代入，使截断项也被放大后的 $(B/l)^{\alpha/2}$ 控制。由 $q!\ge(q/e)^q$，
$$
                    C_+(P)\le[Cw(r/s)^\alpha]^q .                   \tag{7}
$$
[整层范数下界 (1)](norm.md#结论)与 (4)、(7) 给
$$
           V_R(E,F)\le [C (a_s/a_r)(r/s)^\alpha]^q
                         \le[C_\delta(r/s)^{\delta+\alpha}]^q,
                   \quad 0<\delta<\Delta .
$$
分别用 $r/s\lesssim T^{-1/6}$、$r/s\lesssim T^{-\epsilon}$，即证 (3)。

## 还需何种反向估计

[原柱的逐荷归约 (1)](../../lee/spectrum.md#横截面传递谱与大电荷判据)保证在无界纪录上，$1\le q\le T/2$ 都有 $R E_q(R)\le C q$。取 $q=\lfloor T/2\rfloor$，固定充分大的 $C_0$，故 $\Pi(C_0q/R)$ 在这个扇区非零。在 (2) 下，如能保证任一无界纪录列有无穷多个半径，存在至少一个本文的 $F$ 满足
$$
                V_R(C_0q/R,F)\ge e^{-o(q\log q)},
$$
即足以反驳无界纪录并得到 H。这里只需有一个低能方向，也不必先证明它是首态。若能使用 (1) 的稀疏支撑，则不需 (2)。

上面的上界证明的是假想无界纪录上这些方向**全部看不见**的定量版本。即使扇区首态可以取 Fourier 系数严格正，也不能把首态除以 $\psi_0$ 后直接写成只有非负频率的齐次多项式。反向谱权仍是缺口。
