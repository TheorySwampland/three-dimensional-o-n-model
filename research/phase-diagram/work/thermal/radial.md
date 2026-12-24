# 单点半径微分与一份正的边界项

三维最近邻单位球面铁磁，任一有限整数 $N\ge2$。令 $\beta$ 为任一有序点，$m=m_*(\beta)$，$\nu$ 为沿 $T$ 的定向纯态，$Y$ 为一根横轴。以下使用[绝对求和的温度微分](mixed.md)及[横向倒数](inverse.md)，为研究推导，待复核。

## 结论

给每点半径平方 $\lambda_i>0$，写 $x_i=\sqrt{\lambda_i}s_i$，$X_i=x_i^T$、$Z_i=x_i^Y$。作用为每条无向边一次 $x_i\cdot x_j$，取 $\lambda\equiv\beta$ 为基点，允许只在有限多个点改变半径。相应期望为从 $\nu$ 用这些局部改动的指数密度直接加权。写
$$
       u_i=\langle X_i\rangle,\qquad
       R_{ij}=\frac{\langle Z_i Z_j\rangle
                             -\operatorname{Cov}(X_i,X_j)}{u_i}.
$$
在基点 $R_{ij}\ge0$ 由[实场标记路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)经正场撤场得到。记 $\partial_i=\partial_{\lambda_i}$，微分时统计量里的半径也改动。在基点有
$$
       \boxed{\qquad
           m'(\beta)=\frac m2\left(\frac1\rho-\frac1\beta\right)
                       +\frac1{\sqrt\beta}\sum_{i\in\mathbb Z^3}
                                                      \partial_i R_{i0} .
             \qquad}                                               \tag{1}
$$
$\rho$ 为零场刚度，首项严格正，空间和绝对收敛。这里 $R$ 只在本页用作二点函数，不表示场尺度。

记 $u=\nu(s_0\cdot s_{\mathbf e_1})$，
$$
       a=\nu(T_0^2-Y_0^2),\qquad
       b=\nu(T_0T_{\mathbf e_1}-Y_0Y_{\mathbf e_1}),\qquad
       q=6\beta(1-u)-(N-1).
$$
此处 $T_i,Y_i$ 表示单位自旋分量。和式中本点的值为
$$
               2\sqrt\beta\,\partial_0 R_{00}
                    =(1+q)m-\frac{6\beta}{m}(b-a).                 \tag{2}
$$
这份恒等式将完整热响应中的一项确定为刚度的倒数，并把其余项改为只改一个半径的响应。没有证明余项的符号。

## 逐点恒等式

在只改变 $i$ 处半径时，令 $H$ 为重权的配分比乘 $\lambda_i^{N/2-1}$。对任意固定坐标 $a$ 和光滑的自旋多项式 $F(x)$，有
$$
       2\partial_i\big(H\langle x_i^a F\rangle\big)
             =H\left\langle\sum_{k\sim i}x_k^a F
                                             +\partial_{x_i^a}F\right\rangle .
                                                                  \tag{3}
$$
确实在给定其它点后，以 $\lambda_i^{N/2-1}d\lambda_i$ 乘角度测度正比于欧氏体积元。把两侧乘 $\lambda_i$ 的紧支测试再积分即是欧氏分部，所有系数光滑故为逐点恒等式。$H$ 中除去基点旧边的作用后，原 Gibbs 核恰给当前 $\exp(x_i\cdot\sum_{k\sim i}x_k)$。

置 $D_i=2\partial_i\log H$。对 $F=1$ 有 $2\partial_i u_i+D_i u_i=\sum_{k\sim i}u_k$。再对 $F=Z_j,X_j$ 分别使用 (3)，相应取 $a=Y,T$，同点产生的 $\delta_{ij}$ 相消。将 $X$ 二点扣去均值乘积后，有
$$
       2\partial_i(u_i R_{ij})+D_i u_i R_{ij}
              =\sum_{k\sim i} u_k R_{kj}+2 u_i\partial_i u_j .
$$
除去 $u_i$ 并代入一次式，
$$
             2\partial_i R_{ij}
                =2\partial_i u_j+\sum_{k\sim i}
                        \frac{u_k}{u_i}(R_{kj}-R_{ij}) .            \tag{4}
$$
只用在基点邻域内 $u_i>0$ 的情形即可。

## 为什么边界项不能删掉

在基点 $u_i=\sqrt\beta m$，由局部指数扰动
$$
       \partial_i u_0=\frac{m\mathbf1_{i=0}}{2\sqrt\beta}
             +\frac{\sqrt\beta}2\sum_{k\sim i}
                         \operatorname{Cov}_\nu(T_0,s_i\cdot s_k).
$$
按[混合交矩 (1)、(2)](mixed.md#结论)绝对求和得 $m/(2\sqrt\beta)+\sqrt\beta m'$。

设 $\mathcal L$ 为正格点 Laplace 算子，乘子为 $s(k)^2=4\sum_v\sin^2(k_v/2)$。写 $Q_0$ 为零场横向谱，$Q_\parallel$ 为纵向中心化谱。则
$$
           \widehat{\mathcal L R_{\cdot 0}}(k)
                   =\frac{\sqrt\beta}m s(k)^2
                                           (Q_0(k)-Q_\parallel(k)).
$$
按[横向倒数 (1)](inverse.md#结论)和[纵向低频公式 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/scale.md#结论)，对任意 $0<c<1$，
$$
             \widehat{\mathcal L R_{\cdot 0}}(k)
                       =\frac{\sqrt\beta m}{\rho}+O_c(|k|^c).
$$
此乘子在基本盒上有界，由零场非零频率红外界。由[带符号小盒平均](mixed.md#从谱回到局部交矩)的证明，$\mathcal L R_{i0}=O_c((1+|i|)^{-3-c})$。确实仅需在接触项外取该乘子的常数项相消，再对有限个固定步平移的二点用同向高阶反射差分。可先取比 $c$ 略大的幂次，挽回小盒宽度的损失。于是
$$
                      \sum_i(\mathcal L R_{\cdot0})_i=
                                         \frac{\sqrt\beta m}{\rho}.
$$
在 (4) 中邻点和给 $-\mathcal L R_{\cdot0}$，它在无限格上的和并不为零，代入即得 (1)。另外 $\rho\le\beta\nu(T_0T_{\mathbf e_1}+Y_0Y_{\mathbf e_1})<\beta$，第一步用[正交余项 (3)](residual.md#两个-ward-恒等式)，第二步用单点条件密度严格正。故首项严格正。

最后在基点 $D_0=(N-2)/\beta+6u$，所以 $2\sqrt\beta\,\partial_0 u_0=(1+q)m$。而 $R_{00}-R_{\mathbf e_1,0}=\sqrt\beta (b-a)/m$。在 (4) 取 $i=j=0$ 得 (2)。
