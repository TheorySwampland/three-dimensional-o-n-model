# 紧支实场与逐点变化的虚角

研究推导，待复核。三维最近邻铁磁单位球面，固定 $N\ge2$，$\beta>0$。记 $\pi$ 为零场偶周期立方盒极限，$X,Y$ 为两根坐标，$g$ 为该平面沿第一格轴的[化学势体增压](../neutrality/tile.md)，$P(h)$ 与 $M(h)$ 为 $X$ 轴齐次实场的体增压与均值。不需要 $\beta$ 在发散集或 $m_*=0$。

## 紧支实场

在任意边长 $L$ 的格点立方盒 $B$ 中给定实场 $0\le H_i\le h$，盒外为零。记
$$
  Q(H,\phi)=\log\pi\exp\left[
           \sum_{i\in B}H_i(\cosh\phi_i\,X_i+
                                      \mathrm i\sinh\phi_i\,Y_i)\right],
  \qquad T_H(i,j)=\langle Y_iY_j\rangle_H .
$$
这里 $\langle\cdot\rangle_H$ 只按 $\exp(\sum H_i X_i)$ 重权 $\pi$。对 $\lambda\ge0$，若实表 $\phi$ 在 $B$ 内相邻点上相差至多 $\lambda$，则
$$
 \boxed{\quad
       Q(H,\phi)\ \le\
              \tfrac{125}2 L^3 [g(6\lambda)+P(2h)] .
       \quad}                                                        \tag{1}
$$
尤其任意 $R>0$ 下
$$
 \boxed{\quad
      \sum_{\{i,j\}\subset B}H_iH_j T_H(i,j)|i-j|_2^2
            \le C L^3 R^2 [g(1/R)+h M(h)] .
        \quad}                                                      \tag{2}
$$
左侧按无序对求和。场表可以很稀疏。三次方所用的是容纳场表的盒长，与更大周期逼近的边长无关。这里的横向二点已按真实局部实场改变过振幅。

## 环面上的逐路比较

在边长 $n$ 的偶周期立方格 $\Lambda$ 上，$\mathcal Z_\Lambda(H,\phi)$ 表示带上述点源的未归一配分，$Z_{\Lambda,k}(\mu,h)$ 表示改为齐次实场 $h$ 且只沿第 $k$ 个格轴加化学势 $\mu$ 的配分。若实表 $\phi$ 在环面每条边上的差至多 $\lambda$，则
$$
       0<\mathcal Z_\Lambda(H,\phi)
                   \le \prod_{k=1}^3 Z_{\Lambda,k}(3\lambda,h)^{1/3}.
                                                                    \tag{3}
$$
为证此式，写 $U(a)$ 为在 $X,Y$ 平面转虚角 $\mathrm i a$ 的矩阵，其余坐标不动。它相对于双线性点积正交，$U(a)U(b)=U(a+b)$。写 $e$ 为第一坐标向量，按取向约定 $U(a)e=(\cosh a,\mathrm i\sinh a,0,\ldots)$。于是点源的向量为 $H_i U(\phi_i)e$，沿格轴的化学势则把正向边作用换成 $\beta s_i\cdot U(\mu)s_j$，也可同时将该轴所有偏移取反。

将全部点源和键作幂展开，保留每点所有半边与源腿之间的实球面配对，包含零步开路、重访和多次绕行。对每个配对图，键强、阶乘、各点球面偶矩分母相同，且都非负。剩下的内部指标收缩沿开路和闭圈分别计算。

* 在 $\mathcal Z_\Lambda(H,\phi)$ 中，每条闭圈给 $N$。从一枚 $i$ 处源腿走到 $j$ 处源腿的一条开路给 $H_i H_j\cosh(\phi_i-\phi_j)$。
* 在 $Z_{\Lambda,k}(3\lambda,h)$ 中，任意取向的闭圈给 $N-2+2\cosh(3\lambda D_k)$，开路给 $h^2\cosh(3\lambda D_k)$。$D_k$ 是沿该路第 $k$ 轴正步减反步，跨过周期接缝也按实际步向计算，因为反向边给转置矩阵 $U(-3\lambda)$。

对开路，环面格距至多为 $\sum_k |D_k|$，故
$$
    \log\cosh(\phi_i-\phi_j)
               \le\tfrac13\sum_{k=1}^3 \log\cosh(3\lambda D_k)
$$
由 $\log\cosh$ 的偶性与凸性。每条闭圈的第二种权也至少为 $N$。逐图相乘，再对全体图用 Hölder 得 (3)。固定体积时矩阵及场有界，展开逐项绝对可和。空图保证严格正。这个比较不要求 $\phi$ 是分离变量之和，也不用将环面上的净步数换成最短代表。

## 对局部源作反射铺满

先设 $\phi$ 在 $B$ 的内边界上为零。取 $n=2^a L$，在无场无偏移的偶环面把 $B$ 用三个方向的半整面反射铺满。读数为局部源的复指数，镜射时同时取复共轭。按[棋盘倍增](../neutrality/tile.md#先作条件角比较再作零场棋盘)有
$$
 \left(
       \frac{\mathcal Z_\Lambda(H,\phi)}
            {\mathcal Z_\Lambda(0,0)}
 \right)^{n^3/L^3}
    \le\frac{\mathcal Z_\Lambda(\widetilde H,\widetilde\phi)}
                   {\mathcal Z_\Lambda(0,0)} .
$$
每次反射的 Cauchy 都在原零场有正核的自旋图上计算。$\widetilde H$ 是逐次复制的实场，$\widetilde\phi$ 是每越过一个盒面多一次反号的相应复制。各个中间表的配分也由上节逐路展开严格为正。因内边界为零，最终表在环面每条边上的差都不超过 $\lambda$。故可直接把 (3) 用于右边，包括跨盒面的路。

取对数除以 $n^3$。各轴上带齐次实场的化学势配分用[单步转移的迹上界](../neutrality/tile.md#读出体增压)及[联合凸性 (6)](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)，相对无场的每点对数上极限至多为 $[g(6\lambda)+P(2h)]/2$。真实局部源固定，左边趋于 $Q(H,\phi)/L^3$。所取偶盒子列仍趋向 $\pi$，由[平移不变且内部不变态的唯一性](../../../ising-to-o-n/work/continuity/sphere.md)即可。这里没有使用任意 Gibbs 态的唯一性。

一般 $\phi$ 可先减去最大值和最小值的中点，$Q$ 不变，由逐路式即得。此时绝对值至多 $3(L-1)\lambda/2$。在每个坐标方向把 $B$ 两侧各加 $2L$ 层，得到边长 $5L$ 的扩盒。在扩盒内边界指定零，因其距 $B$ 至少 $2L$，这份表在已指定的点对上仍满足
$$
    |\phi(x)-\phi(y)|\le \lambda |x-y|_1 .
$$
在扩盒内对 $B$ 和扩盒内边界上已经指定的值 $\phi(y)$ 取
$\min_y[\phi(y)+\lambda |x-y|_1]$，即得到斜率至多 $\lambda$ 的扩展。扩盒内其它点的实场仍取零。于是 (1) 的常数可取 $125/2$。

## 在零虚角取曲率

固定 $H,\phi$。沿 $s\mapsto Q(H,s\phi)$，由[角图共同无向图比较](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)的同一证明，
$$
  Q(H,\phi)-Q(H,0)\ge
    \left.\frac12\frac{d^2}{ds^2}Q(H,s\phi)\right|_{s=0}
       =\tfrac12\sum_{\{i,j\}} H_i H_j T_H(i,j)(\phi_i-\phi_j)^2.
$$
确实给定平面外记录后，将实场边接到同一零角点，在这些边上用偏移 $s\phi_i$。条件角对数比的倍增不等式给第一步，原实场环境平均时用 Jensen，且每张表在零偏移的一阶导数为零。右端再用共同旋转 $\langle X_i\rangle_H=\sum_j H_j T_H(i,j)$。各项可从偶环面直接送局部极限。最后 $Q(H,0)\ge0$，取 $\phi_i=i_k/(6R)$，沿三个格轴分别使用 (1)，再以 $P(2h)\le4h M(h)$ 即得 (2)。
