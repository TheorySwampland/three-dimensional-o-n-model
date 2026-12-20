# 用有限横向平均同时保留短距和远距的体积

三维最近邻铁磁 XY 取 $\beta_\chi$。沿用[保留强带](guard.md)的原自由侧壁纪录 $T=\mathcal T_R=\max_{j\le R}\mathcal T_j$。两端全固定为角 $0,\varphi$，间隔 $2R+2$。另对全格自由极限，写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\quad
 M=\langle\cos\theta_0\rangle_h,\quad
 \chi=M/h,\qquad L=(hM)^{-1/3},\quad r=R/L,\quad H_*=\sqrt{T}/R^2.
$$
本页直接在有限横向范围内对短距项作谱分割。慢谱只需要平移至半径 $2n$，其代价按 $n^5$ 而非整个辅助柱的尺寸计算。

## 任意场的逐点估计

对一切充分大的纪录，所有正场及所有整数 $n\ge1$，设 $w_0=(1+r^3/T)^{1/2}$。有
$$
 \boxed{\qquad
 R^2K_h(n e_1)\ge
 \frac{c e^{-Cn/R}}
 {1+(h/H_*)^2\left[1+(n/R)^5 e^{C w_0 n/R}\right]} .
 \qquad}                                                               \tag{1}
$$
特别地，给定 $B>0$，可取只依赖 $B$ 及模型的 $c_B>0$，使
$$
 \boxed{\quad
 r\le c_B T,\quad h\le H_*,\qquad
 1\le n\le\lceil BL\log(2L)\rceil
 \quad\Longrightarrow\quad
 K_h(n e_1)\ge c R^{-2} e^{-C n/R} .
 \quad}                                                               \tag{2}
$$
若 $r\le T^{1/3}$ 可同时去掉场强及距离限制。仅写成 $r,T,R$ 的充分条件时，可用
$$
               r\le \min\{c_B T,\ c (R T^2)^{1/9}\}.                    \tag{3}
$$
故 $r\le\min(c_B T,c'R^{1/7})$ 即可，包含 $1/7$ 端点。[单频响应 (2)](reach.md)给出的无附加场强限制窗口为任意固定 $\nu<1/9$ 的 $r\le\min(c_0 T,R^\nu)$。这里 $R$ 的起点可依赖 $B$。

## 证明

记 $A=T/R^3$，$k=K_h(n e_1)$。在[强带证明 (5)–(9)](guard.md)中选一次 $D,b,K,K'$，用 $a=1+n/R$，$u=8b/R$，这些选择不涉及场 $h$。远过辅助宽度的项仍由该文 (7) 吸收。在 (8) 的第一步保留 $H+h$，用 $K_h(x)\le k$ 于 $|x|\ge n$，得到远距项除以 $P N$ 后的上界
$$
            C e^{C a}(H_*^2+h^2) R^3 k .
$$
短距段只余普通场。令
$$
 d_j=\sum_{v\in\mathbb Z^2}K_h(j,v)\prod_{i=1}^2(1-|v_i|/(2n))_+
      =\int e^{-E|j|}\,d\nu(E).
$$
如该文所证，这是正半定层传递的矩，且 $\sum_j d_j\le\chi$。所需估计为 $C h^2\sum_{|j|<n}d_j(\cosh(uj)-1)$。

这次选切点 $\gamma=C_1 w_0/R$，$C_1\ge16b$ 充分大。对 $E\ge\gamma$，由几何级数及 $u\le1$，
$$
 \frac{\sum_j e^{-E|j|}(\cosh(uj)-1)}{\sum_j e^{-E|j|}}
   =\frac{\cosh u-1}{\cosh E-\cosh u}
   \le C u^2/\gamma^2 .
$$
$E=\infty$ 取零。于是快谱贡献至多
$C b^2 h^2\chi/(C_1^2 w_0^2)\le C b^2 A/C_1^2$，可吸收。这对 $\gamma>1$ 也成立。

对 $E<\gamma$，将 $0\le j<n$ 移到 $j+n$。保留短距段的平方角差，得到
$$
 \begin{aligned}
 h^2\sum_{|j|<n}d_j^{<}(\cosh(uj)-1)
 &\le C h^2 (un)^2 e^{(u+\gamma)n}\sum_{j=n}^{2n-1}d_j\\
 &\le C h^2 (n/R)^2 e^{Cw_0 n/R} n^3 k .
 \end{aligned}
$$
最后用了三角权的支撑和同点轴向比较。将两段代回 $D A$ 的下界，再用 $H_*^2=A/R$ 即为 (1)。

当 $r\le T^{1/3}$ 用[强带下界 (1)–(2)](guard.md)即可。余下 $r>T^{1/3}$，由[临界全尺度下界](../lee/series.md)有 $r\ge c>0$，故 $L\le C R$。只需在 $h\le H_*$ 证明 (2)，因均摊给 $T\le C R$，此时 $h\to0$，$L\to\infty$。临界性还经[正场磁化下界](../lee/transverse.md) $M\ge c h^{1/3}$ 给出
$$
          (h/H_*)^2\le C\,\frac{r^{9/2}}{\sqrt R\, T}.                 \tag{4}
$$
在 (2) 的距离内，$n/R\le C_B\log(2R)/r$，故 $C w_0 n/R\le C_B'\sqrt{r/T}\log(2R)$。取 $c_B$ 充分小，(1) 分母中最后一项至多
$$
       C_B\frac{r^{9/2}}{\sqrt R\,T}
             \frac{\log^5(2R)}{r^5} R^{1/4}\le C_B' .
$$
这证明 (2)。在 (3) 下 $T\le C R$ 保证 $L\to\infty$，由 $hM(h)=L^{-3}$ 得 $h\to0$，故 (4) 保证 $h\le H_*$。当 $r\le c_BT$ 且 $r\le c'R^{1/7}$ 时，用 $r^9\le (c')^7 R c_B^2 T^2$ 即得最后的充分条件。

(1)–(4) 没有控制临界模型的反向衰减。尤其当 $r$ 远大于一时，保留一个小质量分量仍可与二阶矩长度很短相容。
