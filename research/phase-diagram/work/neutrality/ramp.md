# 异号源的距离一次矩

**研究推导，待复核。** 任意有限铁磁球面图，固定 $N\ge2$。用[两张非负荷源](slab.md#任意两张正荷源表)的 $F(u,v),A,B,W$。取两个不相交的标签集，分别对应 $u_i>0$ 与 $v_i>0$ 的坐标。即使同点上两表全正，仍看作两个标签。记
$$
       \mathcal F(y)=F((u_i e^{y_{i+}})_i,(v_j e^{-y_{j-}})_j),
             \qquad J_{pq}=-\partial_p\partial_q\mathcal F(0)
                               \quad(p\ne q).
$$
$J_{i+,k+}=A_{ik},J_{j-,l-}=B_{jl},J_{i+,j-}=W_{ij}$。这里的 Hessian 对角用总荷不变性确定，每行和为零。任意实表 $y$ 都有
$$
 \boxed{\quad
 \sum_{\{p,q\}} J_{pq}
       \frac{(y_p-y_q)^2}{1+|y_p-y_q|}
       \ \le C\big[\mathcal F(y)+\mathcal F(-y)-2\mathcal F(0)\big] .
 \quad}                                                               \tag{1}
$$
和取无序对，$C$ 为绝对常数。该式只用两表稳定性、配分正系数及 Hessian 的符号，不要求 $u_i=v_i$，也未假设偏移后有反射正性。

## 单位高度与逐级截取

任取 $0\le w_p\le1$，则
$$
     f(z)=\mathcal F(zw)-\mathcal F(0)-z\,\mathcal F'(0)[w]
$$
在 $|z|<\pi/2$ 解析。由[两表无零点](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，各非零表项都在开右半平面，恒零项用 Hurwitz 处理。配分非负系数给 $\Re f(z)\le f(\Re z)$，故在单位圆上有
$$
           \Re f(z)\le f(1)+f(-1).
$$
这里用到实轴凸性及 $f(0)=f'(0)=0$。右端减 $\Re f$ 为非负调和函数，取其边界第二个 Fourier 系数即得 $f''(0)\le4[f(1)+f(-1)]$。

在任意实基点，$\mathcal F''$ 都是非负加权图的 Laplacian。两个同序实表 $v,w$ 即满足 $(v_p-v_q)(w_p-w_q)\ge0$ 时，有
$$
  \mathcal F(v+w)-\mathcal F(v)-\mathcal F(w)+\mathcal F(0)
      =\int_{[0,1]^2}\mathcal F''(sv+tw)[v,w]\,ds\,dt\ge0 .
$$
将 $y$ 减去最小值，这不改变任一边。取 $w^{(k)}_p=\min(1,(y_p-k)_+)$，$k=0,1,\dots$。有限个非零层同序，负表也同序，且总和为 $y$。故 $\mathcal F(y)+\mathcal F(-y)-2\mathcal F(0)$ 至少为各层相应量的和。在一对标签上，至多 $2+|y_p-y_q|$ 层有非零差，Cauchy 给
$$
      \sum_k(w^{(k)}_p-w^{(k)}_q)^2
          \ge\frac{(y_p-y_q)^2}{2+|y_p-y_q|}.
$$
合并单位高度估计即得 (1)。

## 平行层上的应用

在三维最近邻偶周期立方盒 $\Lambda_n$ 上，取充分大的 $R$，$L=\lceil 100 R\log R\rceil$，令 $0\le u,v\le1$。第一表和第二表分别支在沿第一轴相距至少 $4L$ 的两组层中。可以每 $10L$ 重复一次，每组各占整个体积的固定比例，层内不必齐次。令 $d_n(p,q)$ 是各标签对应格点间的周期 $\ell^\infty$ 距离，$g$ 为[单平面化学势增压](plateau.md)。则
$$
 \boxed{\quad
    \limsup_{n\to\infty}\ \frac{1}{|\Lambda_n|}
         \sum_{\{p,q\}} J_{pq}\,\frac{d_n(p,q)}R
              \ \lesssim\ g(1/R)+R^{-40}.
       \quad}                                                        \tag{2}
$$
对于 $\beta\in\mathcal D_N$，余项由[全尺度下界](plateau.md#增压与定荷能)消去。这里的代价按**整个体积**计算，不能在相隔无限远的单对层上直接改成每面积 $O(Lg(1/R))$。

取任一坐标上的周期实表 $\psi$，其相邻差至多 $1/(2R)$，$y_{i\pm}=\psi(i)$。由两组层的间距，可取只依赖第一坐标的 $\phi$，在第一组为 $L/R$，第二组为 $-L/R$，相邻差至多 $1/(2R)$。用荷守恒把源换为 $u e^{-\phi},v e^\phi$，在边上施加 $\phi\pm\psi$ 的差分，符号依方向约定。此处保留的两表均至多 $R^{-100}$。配分的定向边展开及 Hölder 给对数增压至多为只施加 $2\phi$ 和只施加 $\pm2\psi$ 时的平均。后两者都只在一个方向上有化学势，逐层恒定，绝对值至多 $1/R$。因此按[逐层转移算子范数](../response/opposite.md#以转移范数付出化学势)，
$$
      \limsup_{n\to\infty}|\Lambda_n|^{-1}\mathcal F(\pm y)
                               \le g(1/R)+2R^{-100}.
$$
同一论证适用于 $\psi=0$。源非负给 $\mathcal F(0)\ge0$。

在每个坐标上将 $\psi$ 取为距一个均匀随机原点的周期距离除以 $2R$。若两坐标之距 $d\le n/4$，则以至少 $1/2$ 概率处在三角波的同一线性段。若 $d\ge n/4$，原点以一致正概率距首点至多 $n/32$，此时两读数之差的绝对值至少为 $d/(4R)$。故将三坐标的 (1) 取平均求和，控制所有 $d_n\ge R$ 的项。其余项用 $\sum_{\{p,q\}}J_{pq}\le\sum_i a_i+\sum_j b_j\le 2\mathcal F(0)$，其中 $a_i=u_i F_{u_i}, b_j=v_j F_{v_j}$，末步用单表凹性。这证明 (2)。

固定 $R$ 后取体极限，(2) 控制异号层上的各类远距离亏量。它只给距离一次矩。改用同向实场时，[共同无向图下的二次型](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)可给二次矩，但该比较依赖零偏移处的角反号对称，在本页异号表上尚缺。
