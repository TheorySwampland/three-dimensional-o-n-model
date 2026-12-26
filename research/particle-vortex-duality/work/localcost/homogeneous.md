# 二次和三次增长之间的无源球估计

**分析引理，研究推导待复核。** 目标是对[小磁源三次律](../match/conformal.md#极限和命题)下的对偶问题给统一的局部估计。只用球内极小性，不假设磁源压强可微或有通常的二阶椭圆界。

## 结论

给参数 $S>0$，写
$$
       b(r)=\frac{r\min(r,S)}{\min(1,S)},\qquad d(r)=r b(r)
                    \qquad (r\ge0).
$$
对 $s\ge1$，有 $s\le b(sr)/b(r)\le s^2$、$s^2\le d(sr)/d(r)\le s^3$，$r>0$。令 $g$ 为 $\mathbb R^3$ 上有限凸函数，满足
$$
               c d(|z|)\le g(z)\le C d(|z|) .                       \tag{1}
$$
若 $u\in W^{1,2}(B)$ 在球 $B$ 内以给定迹极小化 $\int_B g(\nabla u)$，且
$$
                        \fint_B b(|\nabla u|)\le M ,
$$
则存在 $q>3/2$ 及 $K_M<\infty$，使
$$
       \boxed{\quad \fint_{\frac12 B} b(|\nabla u|)^q\le K_M .\quad} \tag{2}
$$
$q$ 只依赖 $c,C$，两常数均与 $S$、球尺度和边值无关。特别即使 $S$ 很大，输入也只要一次 $b$ 积分。固定 $S$ 时 $d$ 在大值端为二次，故所有本页初始的 $\int d$ 均有限。

## 能量的逆 Hölder 界

写 $f=d(|\nabla u|)$。在同心子球 $B_r\subset B_R\subset B$ 中，以在 $B_r$ 等于常数 $m$、外缘回到 $u$ 的线性截断作比较，截断斜率至多 $2/(R-r)$。由 (1) 及 $d(x+y)\le 8[d(x)+d(y)]$，
$$
      \int_{B_r} f\le K\int_{B_R\setminus B_r} f
                         +K\int_{B_R}d(|u-m|/(R-r)).
$$
将右边环带的负内球项移到左边，可将第一项改成 $\theta\int_{B_R} f$，$\theta<1$ 一致。固定 $B_R,m$，从 $r$ 到 $R$ 插入半径 $R-(R-r)\gamma^j$，$\theta<\gamma^3<1$。逐段迭代，源项至多按 $\gamma^{-3j}$ 增大，故
$$
       \fint_{B_r} f
          \le K\left(\frac R{R-r}\right)^3
                         \fint_{B_R}d\left(\frac{|u-m|}{R}\right)
                       \qquad(R/2\le r<R).
                                                                    \tag{3}
$$

取 $m$ 为外球均值。将外球缩到单位球，$u$ 同时除以 $R$。记 $P(t)=\int_0^t\sqrt{\min(s,S)/\min(1,S)}\,ds$，它单调凸，且 $P(t)\asymp \sqrt{d(t)}$ 一致。沿从球内 $x$ 到各点的线段积分再平均，有
$$
            |u(x)-m|\le K\int_{B_1}|x-y|^{-2}|\nabla u(y)|\,dy .
$$
右边的积分核总量一致有界，补一份在零的权可化为平均。对 $P$ 用 Jensen，结合 $P(Kt)\le C_K P(t)$，得到
$$
     \sqrt{d(|u(x)-m|)}
       \le K'\int_{B_1}|x-y|^{-2}\sqrt{f(y)}\,dy .
$$
由三维分数积分 $L^{6/5}\to L^2$ 即得
$$
      \fint_{B_R}d(|u-m|/R)
                           \le K\left(\fint_{B_R} f^\sigma\right)^{1/\sigma},
                           \qquad \sigma=3/5 .                     \tag{4}
$$
这里也可直接将对 $h=\sqrt f\,\mathbf1_{B_1}$ 的卷积分为距离 $r$ 内外，分别以 $Kr\,\mathcal M h$ 和 $K r^{-3/2}\|h\|_{6/5}$ 控制，$\mathcal M$ 是球极大函数。平衡两者并用极大函数的 $L^{6/5}$ 界即得。线段不等式先对光滑逼近使用，再按 $W^{1,2}$ 收敛取极限。

## 从通量一次平均到能量

缩放 $B=B_1$。因 $\sqrt d\le 1+b$，所有 $R\in[7/8,1]$ 上 $\fint_{B_R}\sqrt f\le K(1+M)$。在 (4) 中用 $\sigma=(4/5)(1/2)+1/5$ 插值，合 (3) 得
$$
     \int_{B_r}f
       \le K_M(R-r)^{-3}\left(\int_{B_R}f\right)^{1/3}
       \le \tfrac14\int_{B_R}f+K'_M(R-r)^{-9/2},
                         \qquad 7/8\le r<R\le1 .
$$
按 (3) 的几何半径迭代，取 $\gamma^{9/2}>1/4$，便有 $\int_{B_{7/8}} f\le K''_M$。该估计不含原来的 $\int_{B_1} f$。

## 自行提高可积指数

给 $1/2\le r<R\le7/8$。若 $\lambda\ge \lambda_0=K(1+K''_M)(R-r)^{-3}$，则对 $B_r$ 中 $f>\lambda$ 的 Lebesgue 点，可取以此点为心的球 $Q$ 满足
$$
        10Q\subset B_R,\qquad
                       \fint_Q f=\lambda,\qquad \fint_{10Q}f\le\lambda .
$$
确实从零增半径到 $R-r$，在 $[(R-r)/10,R-r]$ 上平均已小于 $\lambda$，取达到 $\lambda$ 的最大半径即可。由 (3)–(4) 对 $Q,2Q$ 使用，存在固定 $c_0,c_1>0$ 使
$$
            \int_{2Q\cap\{f>c_0\lambda\}} f^\sigma
                                      \ge c_1\lambda^\sigma |Q|.
$$
选出不交的 $2Q$，使相应 $10Q$ 覆盖所读点。相加得
$$
       \int_{B_r\cap\{f>\lambda\}} f
          \le K\lambda^{1-\sigma}
                  \int_{B_R\cap\{f>c_0\lambda\}} f^\sigma.
$$
以 $\delta\lambda^{\delta-1}$ 积分到任意有限 $m_0$，记
$A(r)=\int_{B_r} f\min(f,m_0)^\delta$。取 $0<\delta<1/2$，右边用
$$
 f^\sigma\min(f/c_0,m_0)^{1+\delta-\sigma}
                      \le K f\min(f,m_0)^\delta .
$$
补上 $\lambda_0$ 以下的项即得
$$
          A(r)\le K_M (R-r)^{-3\delta}+K\delta A(R).
$$
对 $m_0<\lambda_0$ 同式直接成立。取 $\delta$ 足够小，重复几何半径迭代，得 $A(1/2)\le K'_M$。送 $m_0\to\infty$，即 $\int_{B_{1/2}} f^{1+\delta}\le K'_M$。最后对 $t\ge1$ 有 $b(t)\le t^2$，故 $b^{3/2}\le d$，对 $t\le1$ 用 $b\le1$，这给出 (2)，$q=3(1+\delta)/2$。
