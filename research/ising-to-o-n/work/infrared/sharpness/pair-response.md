# 两点纵向响应与任意同向场的端点横向响应

取整数 $N=d+1\ge2$，有限零场铁磁单位球面图，加同向场 $\sum_i h_i X_i$，$h_i\ge0$。这里 $X,Y$ 为相互正交的单位坐标，记
$$
    m_i=\langle X_i\rangle,\quad L_{ij}=\operatorname{Cov}(X_i,X_j),
                   \qquad K_{ij}=\langle Y_iY_j\rangle .
$$
以下 $F_N(r)$ 是单位球面单点配分，$M_N=(\log F_N)'$，$g_{ij}$ 为全图零场时的点积均值。所有场导数对单独的场强取，未指定的场保持固定。

## 两点场的纵向协方差

设 $i\ne j$，只有 $h_i=h,h_j=k$ 可非零。记 $g=g_{ij}$，则
$$
       \boxed{\quad L_{ij}\ge
       \frac{N g\,M_N'(h)M_N'(k)}
        {[1+g(F_N(h+k)/(F_N(h)F_N(k))-1)]^2} .\quad}                \tag{1}
$$
特别地，两点由正强度键连通时严格正。若 $h=0$ 或 $k=0$，(1) 取等号。该结论不假设两点间背景的树宽。有关更一般共根图的非负性，见[共根图](../../longitudinal-zero/hub.md)。

**证明。** 先取 $h,k>0$。令 $P_l$ 为在一处归一到一的带状球谐，$D_l$ 为对应维数，$D_0=1,D_1=N$。记
$$
   H_l=\mathbb E_0 P_l(\sigma_i\cdot\sigma_j),\qquad
   A_l(v)=\int_{S^{N-1}} e^{v e\cdot s}P_l(e\cdot s)\,ds ,
$$
球面用均匀概率测度。由[两端球谐次序](../../longitudinal-zero/terminal.md#球谐的维数移动)，$H_0=1,H_1=g,0\le H_l\le g^l$。按球谐正交性，在场强 $h,k$ 的配分相对于零场的比为
$$
      Z=\sum_{l\ge0} D_l H_l A_l(h)A_l(k).
$$
两点完全锁定时同一恒等式以 $H_l=1$ 给 $F_N(h+k)$。所以
$$
   Z\le F_N(h)F_N(k)+g[F_N(h+k)-F_N(h)F_N(k)].
$$

按 $Z$ 中各项归一化为概率 $p_l$，记 $a_l(v)=\partial_v\log A_l(v)$。直接微分得
$$
            L_{ij}=\operatorname{Cov}_{p}\big(a_l(h),a_l(k)\big).
$$
两个分数都随 $l$ 严增。事实上由[维数移动](../../longitudinal-zero/terminal.md#球谐的维数移动)的 (5)，
$$
      A_l(v)=\frac{v^l F_{N+2l}(v)}{\prod_{s=0}^{l-1}(N+2s)},
           \qquad \frac{A_{l+1}(v)}{A_l(v)}=M_{N+2l}(v),
$$
故 $a_{l+1}-a_l=M_{N+2l}'/M_{N+2l}>0$，因为分子是严格正的单点方差。级数及所用导数在紧区间上的逐项运算可由 $A_l$ 的公式和 $D_l$ 的多项式增长得到。协方差用双份公式，只留 $l=0,1$ 之间的一项，得
$$
  L_{ij}\ge p_0p_1(a_1(h)-a_0(h))(a_1(k)-a_0(k))
          =N g\,p_0^2 M_N'(h)M_N'(k) .
$$
由 $p_0=F_N(h)F_N(k)/Z$ 即得 (1)。若 $k=0$，给定 $\sigma_i$ 时 $\mathbb E[\sigma_j\mid\sigma_i]=g\sigma_i$，故 $L_{ij}=g M_N'(h)$，恰与 (1) 相同。交换两点即得其余情况。

## 横向核对端点场的响应

现在允许任意多点有场。对任意 $i,j$，包括 $i=j$，有
$$
          \boxed{\qquad
           \partial_{h_i} K_{ii}\le0,\qquad
           \partial_{h_i}(K_{ij}/K_{ii})\le0,\qquad
                    -m_i K_{ij}\le \partial_{h_i}K_{ij}\le0 .
                      \qquad}                                        \tag{2}
$$
若 $h_i>0$ 且 $i,j$ 由正强度键连通，则 $\partial_{h_i} K_{ij}<0$。对 $i=j$ 在 $h_i>0$ 时也严格。这里改变的场位于横向核的一个端点，未涵盖第三点的场导数。

**证明。** 固定 $\sigma_i=E$，令轴向单位向量为 $e$，$x=E\cdot e$。设该点以外的图在固定 $E,e$ 下的角权为 $k(x)$，$x$ 律为
$$
                 d\nu(x)\propto
        (1-x^2)^{d/2-1} e^{h_i x} k(x)\,dx .
$$
其余点上的场为原来来自 $i$ 的非负作用乘 $E$，及各自 $h_\ell$ 乘 $e$。由[两方向均值系数](../../dimer-hit/cubic/angle.md#两个方向的均值)，
$$
    \mathbb E[\sigma_j\mid E]=a(x)e+b(x)E,\qquad
                         b(x)\ge0,\quad b'(x)\le0,\quad k'(x)\ge0 .
$$
这里所有系数都与 $h_i$ 无关。$j=i$ 时取 $a=0,b=1$。于是
$$
             dK_{ij}=E_\nu[(1-x^2)b(x)],\qquad
             dK_{ii}=E_\nu[1-x^2].
$$
在固定 $|x|=t$ 后，$x$ 的条件均值为
$$
        t\tanh\left(h_i t+\tfrac12\log[k(t)/k(-t)]\right).
$$
它关于 $t$ 不减，且 $h_i>0$ 时严格增。因此按 $1-x^2$ 重权使 $x$ 均值不增，给出第一式及其严格性。比值 $K_{ij}/K_{ii}$ 是按 $1-x^2$ 重权后的 $b$ 均值，其 $h_i$ 导数为该律下的 $\operatorname{Cov}(x,b(x))\le0$。这给出第二式和第三式右边。最后，$K_{ij}$ 乘未归一化配分在各个 $h$ 上的幂展开系数非负，直接展开边与场后每个坐标单项式的球面积分非负。对 $h_i$ 求导即给第三式左边。保留一条正强度路径可得连通时 $K_{ij}>0$，完成严格号证明。
