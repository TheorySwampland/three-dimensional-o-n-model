# 逐面报告直到碰到一根普通腿

**研究推导，待复核。** 采用[薄层试验](thin.md)的三、四分量零场周期磁化率端点，或自由临界 XY。这里证明直到点 $i$ 自己的报告完成，带一根普通腿的后验磁矩在所有 $i$ 和时刻上一致稳定。结论包含原图和[平衡倾斜](bounded.md)，只用时钟的上界。**不要求 W。**

## 结论

用不带 $\sqrt2$ 的实坐标，$N=d+e$，两块各至多二维，$q_j$ 是第一块平方振幅减 $d/N$。二进 $R$ 满足
$$
             b_l\lesssim(R/l)^\rho b_R\qquad(1\le l\le R),
       \qquad 1<\rho<6/5 .
$$
$g_l,b_l$ 分别为[普通轴值和二荷轴值的平方根](../front.md)。设 $I\subset[1,R]\times[-R,R]^2$，逐张面向前，每面一个单位时段，$e_i$ 为第 $i_1$ 面的结束时刻。$f\ge0$ 有限支撑于 $x_1\le-cR$，在原图 $\mu$ 上归一到单色方差一。先验 $\nu$ 可取 $\mu$，或乘 $\cosh(a X_f)\cosh(b Y_f)$ 归一化，$X,Y$ 在不同块，$a,b\ge0$ 固定。取任一实色 $Z$ 沿所在块标出的轴。下文还允许一个非负磁窗 $h\le f$。

后验均值用帽表示。逐面振幅布朗报告取任意可预测有界速率，要求对每一段对齐二进块 $B$ 及其内的活跃格点 $j$，
$$
      \lambda_j(s)\sum_{v\in I:\ v_1\in B} C_{jv}(s)
                        \le \tau (|B|/R)^\gamma,\qquad
        \rho/2<\gamma<3-2\rho,\qquad 0<\tau\le1 .                   \tag{1}
$$
这里 $C$ 是 $\nu$ 的报告后验振幅协方差。特别 $\rho=1+\eta,\ \gamma=1-3\eta$ 时可用[薄层速率 (1)](thin.md#结论)，有该处的平均逆速率预算。

写
$$
      M_i(s)=\frac{\widehat{Z_i Z_h}(s\wedge e_i)
                             -\mathbb E_\nu Z_i Z_h}{\sqrt{g_R}} .
$$
对任意固定 $p\ge2$ 及 $0<\alpha<(\gamma-\rho/2)/2$，
$$
 \boxed{\quad
   \left\|\sup_{i\in I,\ s\le R}|M_i(s)|+
            \sup_{\substack{i\ne j\in I\\s\le R}}
             \frac{|M_i(s)-M_j(s)|}{(|i-j|_\infty/R)^\alpha}
                 \right\|_p\le C_{p,\alpha}\sqrt{\tau}.
 \quad}                                                             \tag{2}
$$
常数允许依赖固定参数。两处停止的时刻可以不同。第二根腿 $h$ 可换成预先指定的固定根数的磁腿乘积，每根都是沿 $X,Y$ 轴、非负窗受 $f$ 控制。非负性要求针对窗，乘积本身可带号。

## 一段时钟的高阶估计

记报告信息为 $\mathcal F_s$。在 (1) 的单块 $B$ 或它的子段 $[a_0,b_0]$，写 $u=\tau (|B|/R)^\gamma$。对固定原图读数 $L$，令 $D_s=\widehat L_s$，$A_s=[D]_s-[D]_{a_0}$ 为本段内的累计二次变差。由[顺序时钟 (2)](clock.md#伴随估计)，
$$
         \mathbb E[A_{b_0}-A_s\mid\mathcal F_s]
                        \le u\,\widehat{L^2}_s .
$$
若 $L\ge0$，取任意确定 $K>0$，可将右边改为
$u(KD_s+\widehat{L^2\mathbf1_{L>K}}_s)$。因此对 $p>2$ 有
$$
 \begin{aligned}
   \|\sup_{[a_0,b_0]}|D_s-D_{a_0}|\|_p^2
       &\lesssim_p\|A_{b_0}\|_{p/2}\\
       &\lesssim_p u
       \begin{cases}
            \|L\|_p^2,&\text{任意 }L,\\
            K\|\sup_{[a_0,b_0]}D_s\|_{p/2}
                +\|L\mathbf1_{L>K}\|_p^2,&L\ge0 .
       \end{cases}                                                   \tag{3}
 \end{aligned}
$$
确实令 $r=p/2$，则
$A_{b_0}^r=r\int(A_{b_0}-A_s)\,d(A_s^{r-1})$。
用上面的条件估计，把右端被积函数换成相应上界，再用 Hölder 和 Doob。可对确定分割的右端点和式逐项条件化后取限，先取有界读数及有界速率，二次变差有确定上界。首行用鞅平方函数不等式。非负行的好处是只需在 $K$ 上付一次幂。

## 普通点的高阶预测和差分

先指出在本页的 $\rho$ 也有
$$
            g_l\lesssim (R/l)^\rho g_R,\qquad 1\le l\le R.          \tag{4}
$$
[普通增长 (1)](../../twoplane/regular.md#结论)原取 $\rho>3/2$。其证明所用[远端壳平均 (1)](../../twoplane/average.md#结论)对 $0<\rho<3$ 原样成立，辅助距离的选择允许任意固定正指数，普通桥分格只用 $m(3-\rho)>3$，$2\rho>3$ 只在该页最后一行逐尺度相加时使用。普通增长证明的四盒和同一桥分格也只用 $m(3-\rho)>3$，末节的普通轴值比较即给 (4)。

令 $1\le l\le R,\ t=l/R$，在第 $k$ 面的真实自旋过去 $\mathcal P_k$ 上置
$$
              U(v)=\mathbb E_\mu[Z_v\mid\mathcal P_k]/\sqrt{g_R}.
$$
对 $l\le v_1-k\le 4l$，任意固定 $p\ge2$ 有
$$
       \|U(v)\|_p\le C_p t^{-\rho/2},\qquad
       \|U(v+e)-U(v)\|_p\le C_p t^{-\rho/2}/l                      \tag{5}
$$
对正坐标单位向量 $e$ 成立。第一式由[单点预测 (1)](../../../large-charge/pointprediction.md#结论)和 (4) 的盒和界，固定倍率用[轴值比较](../../twoplane/envelope.md#二荷纪录处的普通轴值)。这里可将 $4l$ 换成任意固定倍数，也可把下限改为 $c'l$。在 $l=1$ 时，允许端点恰在过去的末面，由 $g_R\gtrsim R^{-\rho}$ 直接成立。

为证差分式，对任意固定正整数 $m$ 用反射内积和[联合谱锥](../../../ward/flux/cone.md#联合谱的下界)，得到
$$
     \|\Delta_{he}^m U(v)\|_2
              \le C_m(h/l)^m t^{-\rho/2},\qquad 1\le h\le l .
$$
此处 $\Delta$ 是前向差分。谱锥证明只用此全格态的反射正性和晶格对称性，如[远预测](../../../continuity/prediction.md#结论)所用。确实法向或切向差分的乘子模至多 $C h E$，保留一半法向距离后，$(Ch E)^m e^{-l E/2}\lesssim_m(h/l)^m$，余下向量范数由镜像二点控制。与 $2p$ 阶的第一式插值，取 $m>3(p-1)$，得到 $p$ 阶差分范数至多 $C_p (h/l)^3 t^{-\rho/2}$。从 $j=m-1$ 逐级降到 $j=1$，用
$$
         \Delta_{2he}^j
            =2^j\Delta_{he}^j+
             \sum_{a=1}^j \binom ja 2^{j-a}\Delta_{he}^{j+a}.
$$
余项用第 $j+1$ 阶差分在平移点的估计，右移总距离只须允许 $O_m(l)$。对 $h,2h,\ldots$ 迭代到 $l$ 量级，$j\ge2$ 时保留 $(h/l)^{3/2}$，$j=1$ 得 $h/l$。这就证明了 (5)。

## 还剩正距离时的非负读数

令 $P$ 为 $Z_h$ 或上述任一固定磁词。到本段末面 $k$ 为止，取
$$
           L=\mathbb E_\nu[Z_i P/\sqrt{g_R}
                              \mid (q_j)_{j\in I,\ j_1\le k}].
$$
给定这些振幅以后，已读报告不再提供新信息，故 $\widehat L_s$ 在本段上正是 $\widehat{Z_iP}_s/\sqrt{g_R}$。且 $L\ge0$。确实给定全部振幅后各块零场角度独立，实轴偶词均非负，倾斜的双曲余弦有非负系数。有限图上的结论用任意有界连续非负振幅函数检验，传到全格。若点到末面的距离为 $l$ 量级，放大到真实自旋过去，$Z_i/\sqrt{g_R}$ 可换成 (5) 的 $U(i)$。倾斜只用过去。由 Hölder、磁窗指数矩及 (5)，
$$
               \|L\|_p\lesssim_p t^{-\rho/2}.
$$
首值有界，用最初的空带预测即可。若点恰在末面，取 $l=1$。

记 $D_i(s)=\widehat{Z_iP}_{s\wedge e_i}/\sqrt{g_R}$。把读到 $i$ 为止的时段按面距 $[l,2l)$ 分档，$l$ 取二的幂，另加同面。每档可用至多两个长 $l$ 的对齐块的子段，取它们各自的末面投影。置 $K=t^{-\rho/2-\epsilon}$，$\epsilon>0$ 固定充分小。由任意高阶界，$\|L\mathbf1_{L>K}\|_p\lesssim_{p,\epsilon}1$。在 (3) 用非负行得本段增量的极大函数范数至多
$$
            C_p\sqrt\tau\, t^{(\gamma-\rho/2-\epsilon)/2}
                   (1+\|\sup_s D_i(s)\|_p)^{1/2}.
$$
逐档相加后吸收右侧平方根，得到 $\|\sup_s D_i(s)\|_p\lesssim_p1$，从而每一段的增量都至多 $C_p\sqrt\tau\,t^\xi$，其中 $\xi=(\gamma-\rho/2-\epsilon)/2>0$。相同的估计适用于距末面在 $[l/2,4l]$ 的任一目标。若 (1) 用长 $l$ 的对齐块而本段只是其子段，仍可用该块的整个行和。

## 空间差分和所有位置

把 $M_i$ 换成对应磁词的中心化版本。对 $m$ 个等长正向坐标步的 $m$ 阶差分，步长 $a$，令 $i$ 为初点。在 $l\ge 2m a$ 的段上，(5) 证明中的反射估计给 $2p$ 阶差分上界 $C_{m,p}t^{-\rho/2}(a/l)^{m/(2p-1)}$。在 (3) 用带号行，并同逐点的 $t^\xi$ 界插值。对每个固定 $p$ 取 $m$ 充分大，使插值后的幂为二，且 $t$ 的指数至少为 $\xi-\epsilon$。于是这一段上停止读数的 $m$ 阶差分增量至多
$$
                C_{m,p}\sqrt\tau\,t^{\xi-\epsilon}(a/l)^2 .
$$
从 $l<2m a$ 到最后一枚点读完，每一点只用自己的末段估计，费用共至多 $C_{m,p}\sqrt\tau\,(a/R)^\xi$。求和给
$$
           \|\sup_s |\Delta_{ae}^m M_i(s)|\|_p
                   \le C_{m,p}\sqrt\tau\,(a/R)^{\xi-\epsilon}.
$$
再用 (5) 的降阶恒等式，因 $\xi-\epsilon<1$，所有阶都保留这一幂。边界处可以向正方向扩充 $O_m(R)$ 的目标点，面号大于 $R$ 时取终时停止。这样的点仍用真实过去投影，$l>R$ 的有限多个额外档位都用整段时钟上界，$t$ 只大一个固定倍数。所有小步长差分都向正坐标方向作，降阶只用正向平移。

因而两个任意点之间的 $p$ 阶极大差范数至多 $C_p\sqrt\tau (|i-j|_\infty/R)^{\xi-\epsilon}$。在格盒上按逐级减半的网格估计相邻增量的最大值，第 $n$ 级边数 $O(2^{3n})$，至格距一级为止。取 $\epsilon$ 足够小，再取所用矩阶 $p'$ 足够大使 $\xi-\epsilon-3/p'>\alpha$，望远镜求和即得 (2)，低阶范数随之成立。
