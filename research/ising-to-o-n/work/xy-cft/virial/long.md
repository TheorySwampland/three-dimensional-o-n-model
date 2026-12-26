# 同向四点的交叉项与每枚标记的完整历史增益

**研究推导，待复核。** 取[历史比](envelope.md)与[多座四荷](forest.md)的三维最近邻自由 XY、$\beta_\chi$、$Y_l=l^{o(1)}$。位置及半径至多为 $R$ 的任意固定次幂。记
$$
     r(p,q)=1+|p-q|_\infty,\quad L_d=\max_{2^j\le d}(2^j)^{3/2}a_{2^j}.
$$
$U\preceq V$ 表示 $U\le R^{o(1)}V$ 一致成立，常数允许依赖预先固定的参数和点数。

## 两个近点的反号与同号

给任意固定 $\theta>0$，$d\ge R^\theta$，$p,b$ 距 $u$ 均至少 $c d$，$c>0$ 固定。可以一致选取二进纪录点 $s=s(d)$，使
$$
 \begin{gathered}
       L_d\preceq L_s\le L_d,\qquad s=o(d/\log^3 R),\\
       v=u+s e_1,\qquad W=G_{uv}\asymp s^{-3/2}L_s,\\
       G_{pu}\asymp G_{pv},\qquad G_{pu} G_{ub}=o(W G_{pb}).
 \end{gathered}                                                       \tag{1}
$$
这是对[稀疏偶极 (6)–(7)](envelope.md#允许的共同背景)的改进。只要求 $L_s$ 的近似，$s$ 与 $d$ 的幂次不必相同。

证明时固定小 $0<\epsilon<\theta\delta/4$，$\delta$ 为[严格下界 (1)](envelope.md)。在不超过 $d$ 的刷新纪录的二进点中，取 $k,s$ 分别首达 $R^{-\epsilon}L_d$、$R^{-2\epsilon}L_d$。由增量有界及 $L_l/L_j\lesssim(l/j)^{1/2}$，
$$
    L_k\asymp R^{-\epsilon}L_d,\quad
    L_s\asymp R^{-2\epsilon}L_d,\quad
    s/k,\ k/d\lesssim R^{-2\epsilon}.
$$
令 $v'=u+k e_1$，$W'=G_{uv'}\asymp k^{-3/2}L_k$，则 $W'/W\lesssim R^{-2\epsilon}$。由[相对梯度](../../large-charge/directionalratio.md#结论)，从 $p,b$ 到 $u,v',v$ 的二点分别可比。对两枚偶极 $p-u,b-v'$ 用 Ginibre，再用复 Wick，得到
$$
 \begin{aligned}
    2G_{pu}G_{bv'}
      &\le C(p+b-u-v')+C(p+v'-u-b)\\
      &\le C(p+b-u-v')+G_{pu}G_{bv'}+W' G_{pb}.
 \end{aligned}
$$
第一项由[两侧裂腿 (2)](envelope.md#真空下的两侧增益)至多为
$R^{-\epsilon+o(1)}G_{pu}G_{bv'}$。移项得
$$
                G_{pu}G_{bv'}\lesssim W' G_{pb}.
$$
再用 $W'/W$ 的小量，即得 (1) 最后一式。最后把 $\epsilon$ 沿足够慢的阶梯趋于零，以保留所有一致的小量和 $L_d\preceq L_s$。也可始终固定 $\epsilon$ 至最后，仅在最终上界取任意小幂。这里用到了 Ginibre 中的系数二，只有一个不带该系数的三角不等式时不能作此扣除。

## 任意正重数

给 $n$ 个不同的正中心 $x_j$，重数 $a(j)\ge1$，以及 $k$ 个负二荷标记 $u_i$ 和四个末端 $z_l$，满足
$$
        \sum_j a(j)=2k+4,\qquad
        r(x_j,z_l)\ge c R^{1-\eta}\quad(0<\eta<1/4).
$$
置 $t_i=\min_j r(x_j,u_i)\le C R^{1+\eta}$。给定 $d_i\ge R^\theta$，要求
$$
         t_i,\ r(u_i,z_l)\ge c d_i,\qquad
         r(u_i,u_h)\ge c\max(d_i,d_h)\quad (i\ne h).
$$
$T$ 为正中心上的任意生成树。则
$$
 \boxed{\quad
   C\left(\sum_j a(j)x_j-2\sum_i u_i-\sum_l z_l\right)
        \preceq R^{C_k\eta}\frac{a_R^4}{L_R^3}
             \frac{\prod_{e\in T} L_{r_e}}{\prod_i t_i^3 L_{d_i}} .
        \quad}                                                       \tag{2}
$$
$C_k$ 不依赖 $\theta$。

事实上对每一标记按 (1) 取辅助点 $v_i$，共同背景 $D=\sum_i(v_i-u_i)$。由 (1) 有[共同背景一腿和两腿 (8)–(11)](envelope.md#保留两侧增益)，因该证明只用到了 (1) 所给两腿收缩和 $s_i=o(d_i)$。因此[负标签及正树边 (3)、(6)](forest.md#一枚标记的辅助偶极)仍成立，分母中的 $L_{s_i}$ 现在都能换回 $L_{d_i}$。按树序安放 $n$ 枚首正荷，再重复各中心已有的一枚，直到重数达到 $a(j)$。若 $L_*=\max(L_R,\max_i L_{t_i})$，同一负源为 $\omega$，则
$$
   C_D\left(\sum_j a(j)x_j-\omega^{2k+4}\right)
        \preceq R^{C_k\eta} L_*^{-(2k+3)} \prod_{e\in T}L_{r_e}.
$$
取各枚 $z_l$ 及各一枚 $u_i,v_i$，乘回 $C(D)$ 并除源权重。因 $L_*/L_R\lesssim R^{\eta/2}$，得到 (2)。

也可允许 $d_i<R^\theta$，相应标记照取为普通的两枚同点负标签，权重仍为 $t_i^{3/2}/L_*$，在 (2) 中将该枚 $L_{d_i}$ 换成一。确实[树边估计 (5)](forest.md#对每条树边使用一次同号比较)只用该枚标签的 $G_{p u_i}\lesssim t_i^{-3/2}L_{t_i}$。若保留其余标记，假设中的彼此分离继续保证这些普通标签是背景的外点。若不分大小而统一写 (2)，这至多多付 $C_k R^{k\theta/2}$，所以所有 $d_i\ge1$ 也适用，$\preceq$ 的含义不变。具体地，先固定 $\theta$，取 $R$ 上极限后再令 $\theta$ 向零，点数及 $C_k$ 不变。
