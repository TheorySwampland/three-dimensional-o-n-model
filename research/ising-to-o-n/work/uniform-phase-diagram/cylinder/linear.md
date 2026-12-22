# 线性荷数已经读出体刚度

三维最近邻零场单位球面模型，$2\le N\le4$，固定 $\beta>0$ 在有序区。用[平板](slab.md)及[整层谱隙](spectrum.md)的记号。横截面为周期正方形 $B_L$，面积 $M=L^2$。$\rho=m^2/A_T$ 是体刚度。以下为研究证明，待复核。

## 结论

沿 $L\to\infty$，有
$$
 \boxed{\begin{aligned}
    g_{B_L}(\mu)&\sim \rho\mu^2/2
                    &&(\mu\to0,\ \liminf L|\mu|>0),\\
    t_n(B_L)&\sim \rho M/n
                    &&(n\to\infty,\ n=O(L)),\\
    E_L(q)&\sim q^2/(2\rho M),\qquad
    E_L(q)-E_L(q-1)\sim q/(\rho M)
                    &&(q=o(M),\ \liminf q/L>0).
 \end{aligned}}                                                       \tag{1}
$$
在同一荷数范围，时间再取周期 $a$，只要 $a\to\infty$ 且 $\liminf aq/M>0$，有
$$
        \boxed{\qquad
        -\log\Pr(W=q)\ \sim\ -\log\Pr(|W|\ge q)
                     \ \sim\ a q^2/(2\rho M).
                 \qquad}                                             \tag{2}
$$
其中 $W$ 是一个平面的净绕数。对多个两两正交平面，精确荷用指定荷向量，尾部用其一范数，$q$ 是指定荷的一范数。

这将[稀荷定理 (1)、(2)](../../continuity/charge-ordered.md)的两处发散条件降为正下界，并涵盖圆周。特别地，立方盒中 $q=\lceil cL\rceil$ 对每个固定 $c>0$ 都适用。这里没有把 $q/L$ 降到任意趋零的数列。[固定荷的面积尺度极限](charge.md)仍可能涉及只由柱宽子列选出的扩散系数。

## 从短平板到小偏移

上界 $\limsup 2g_{B_L}(\mu)/\mu^2\le\rho$ 已由[倍增到固定区间](spectrum.md#一有限截面自身的真空)得到。取充分小而固定的 $\delta,\eta>0$，
$$
    j=\lfloor\delta L\rfloor,\qquad k=\lfloor\eta j\rfloor .
$$
在[按荷取范数 (4)](slab.md#二固定中层和真空项)取 $a=(j-k)\mu$，由端角下界得
$$
      \frac{2g_{B_L}(\mu)}{\mu^2}
         \ge\frac{(j-k)t_j(B_L)}{M}
                   -\frac{2D_{k,B_L}}{\mu^2(j-k)M}.
$$
[同向硬端归一化 (1)](heat.md#结论)给 $D_{k,B_L}=o(L)$，故误差趋零。这一步需要小于线性，只有同阶上界无法令 $\delta,\eta$ 任意小。由[逐行相对误差 (2)](row.md#结论)及 $j s_j\to\rho$，首项下极限至少 $(1-\eta)(1-C\delta)\rho$，得第一行。

对第二行，上界在每个固定距离 $k$ 将柱分段并固定中层，[分段式 (3)](slab.md#二固定中层和真空项)给 $t_n\le t_k/\lfloor n/k\rfloor$。先令 $L,n\to\infty$，再令 $k\to\infty$ 即可。反向在[平板 (2)、(4)](slab.md)取 $\mu=u/n$，固定 $u>0$，得
$$
         \liminf n t_n(B_L)/M\ge
                           \rho u^2/[2(\cosh u-1)] .
$$
令 $u\downarrow0$。同样对每个固定实数 $u$，当 $n=O(L)$，
$$
              \frac nM F_{n,B_L}(u)\longrightarrow \rho u^2/2 .
$$
下界由[平板 (2)](slab.md) 的端角二次式，上界由该页 (4) 次行，先取 $k=\lfloor\eta n\rfloor$ 再令 $\eta\downarrow0$，这里用[硬端归一化的宽截面版本](heat.md#三真空中同向固定的两个面)。由[端角的解析界](slab.md#一任意有限分量的端角上界)可在 $|\operatorname{Im}u|<\pi$ 局部一致传递，包括实端角 $|\theta|<\pi$ 及各阶导数。

## 能量、绕数和方向

对 $x=q/M$，第一行给 $x^{-2}g_{B_L}(tx)\to\rho t^2/2$ 在每个固定 $t$ 成立，零点自动成立。由[有限荷凸性](../../continuity/charge-face.md)和[稀荷的紧区间对偶](../../continuity/charge-ordered.md)，即得第三行及差分。联合荷首能量由[荷合并](../../continuity/charge-sum.md)给出。

对任意固定 $0<\delta<1$，
$$
        \mathcal H_{B_L}(\delta a)=o(a M x^2).
$$
确实，当 $a\le L$，按[周期压强与热迹](heat.md)右边只需 $p_{\lfloor\delta a\rfloor}-p_\infty=o(a^{-2})$ 和 $a x$ 的正下界。当 $a>L$，用热迹递减及 $\mathcal H_{B_L}(\delta L)=o(L)$，再用 $Lx$ 的正下界。按[留出一段热迹](../../continuity/heat-cost.md#二立方体中单个绕数事件)，精确荷首值给概率下界，全部尾部用 $\delta a$ 计热迹、余段用首能量。令 $\delta\downarrow0$ 得 (2)。

若 $N=3,4$，时间可以为无穷，或在 (2) 的范围。只限制第一个平面的荷时，[局部定荷态](../../continuity/charge-box.md#结论)的方向混合在这些范围就是第一平面上的均匀方向。按[等号选择方向](../../continuity/charge-ordered.md#三等号确定磁化方向)，该处 (3) 不需要偏移速度的下界，其余输入只需 (1) 和有限时间下的 (2)。因此沿偶宽可直接沿用原证明。奇宽也可在倍增步骤先取任意有限宽，倍增到固定偏移后的体极限只靠横向拼接，最后的体上界可另用偶周期图计算。未将只限制一个平面的方向断言用于任意给定的联合荷。
