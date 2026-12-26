# 整块联合测试的格位移

**原格定理，研究推导待复核。** 固定三维最近邻铁磁 XY，$\beta_\chi$，齐次非负纵场 $h$。取[正场反射缝](field.md)三只周期盒之一，以该步待加倍方向作时间 $t$，长 $n$，另两根格轴记作 $x,y$。取 $n$ 为充分大的二次幂。把两块的格点记录同交一张有界测试，可让其中一块沿一条面对角移动。这里的测试可同时读取两块全部记录，不用先拆成乘积之和。

## 一次移动

设两块 $D,E$ 分别落在边长不超过 $n/1024$ 的坐标盒内。在 $s=t+\sigma x\pmod n$ 的投影圆周上，中心间距不小于 $n/8$，$\sigma\in\{1,-1\}$。若 $F$ 是两块记录的任意有界 Borel 函数，则
$$
         f(j)=E_{\Lambda,h}F\left(s|_D,\ (\tau_{jv}s)|_E\right),
           \qquad v=e_t+\sigma e_x,
$$
对 $|j|\le c_0 n$ 的整数有共同全纯延拓至 $|z|\le c_0 n$，满足
$$
 \boxed{\quad
     |f(z)|\le\|F\|_\infty\exp(C A_{g}),\qquad
     g=n/1024,\qquad A_g=\Pi_g(0).
       \quad}                                                       \tag{1}
$$
其中记录里的 $s$ 表自旋，$\tau_{jv}$ 从 $jv$ 平移后的格点取值。$c_0>0$ 是固定的小常数。

采用[周期面对角转移](../../ward/flux/cyclic.md#环面与热迹)的同一坐标，说明不等周长和同一测试的两点变化。先置 $u=\sigma x$，其周期 $l$ 是 $n$ 或 $2n$，第三轴长为 $b$。$(s,u)$ 模 $(n,l)$ 是整图双射。层内边和场各取两半，层间 $s\to s+1$ 有从 $u$ 到 $u$ 和 $u+1$ 的两组边。使用每层坐标 $u-\lfloor s/2\rfloor$，半步转移交替为 $Q,Q^*$，两步 $P=QQ^*$ 为正，$\lambda=\|P\|$。过周期时留一份固定酉平移，与 $P$ 对易。沿 $v$ 的一步只将 $s$ 加二，不改变上述层内坐标。

在偶层上切出包含 $D,E$ 的两块板。切口与闭合缝可选在空处。用两步作单位，板长 $a_1,a_2$，两空带长 $d_1,d_2$，全长为 $n/2$，可取 $d_1,d_2\ge4g$。位移在实际整数处只将空带长改为 $d_1+j,d_2-j$，酉平移留在一条空带。把 $j$ 换成 $z$。任一空带两端记录 $\alpha,\zeta$ 的核满足
$$
    |P^{d\pm z}(\alpha,\zeta)|
       \le \lambda^{d\pm\Re z-g}\,w(\alpha)w(\zeta),
       \qquad w(\alpha)=\sqrt{P^g(\alpha,\alpha)} ,
$$
只要 $d-|\Re z|\ge g$。这是两端各保留 $P^{g/2}$ 的 Cauchy 不等式，中间用复幂的算子范数。留有酉平移也一样。$w$ 对横向平移不变。两块板内取测试绝对值的上界，去掉测试后各板正权的端点积分为
$\langle w,P^{a_i}w\rangle\le\lambda^{a_i}\operatorname{Tr}P^g$。因此绝对积分上界为
$$
    \|F\|_\infty
      \frac{\lambda^{n/2-2g}(\operatorname{Tr}P^g)^2}
           {Z_\Lambda(h)}.
$$
这也给出全纯性，可在更大的固定比例空隙内先对核用谱演算，再作有支配的积分。

设 $p(h)$ 是无限体积每点压强。$\operatorname{Tr}P^g$ 的周期向量在 $(t,u)$ 内为 $(g,g),(l,-l)$，体积 $2glb$。由[面对角周期](../../uniform-phase-diagram/cylinder/heat.md#四面对角周期)，每点压强至多 $p_g(h)$。该比较对本页的场仍成立，因为三向同样有正转移，同向场随[正则盖](../../embedding/association/regular.md)拉回。又 $\lambda^g\le\operatorname{Tr}P^g$，而 $Z_\Lambda(h)\ge e^{nlb p(h)}$，故上式至多
$$
    \|F\|_\infty \exp\{nlb[p_g(h)-p(h)]\}.
$$
用[正场与零场 (1)](field.md)，即得 (1)。这里无需假设原正交环面在斜面上反射正。

## 允许漏掉少数格点

设 $f$ 在 $|z|\le c_0n$ 上全纯，模至多 $e^B$，$B\ge1$，$B=o(n)$。取 $N=\lfloor c_0 n/8\rfloor$。若 $1\le |j|\le N$ 的整数中至多 $m$ 个以外都有 $|f(j)|\le e^L$，$L\ge0$，则
$$
    \log |f(0)|\le
       L+C\log(2+B)\big[1+B(m+B)/n\big].                            \tag{2}
$$
常数可依赖 $c_0$。$m\ge N/4$ 时用全盘上界。其余情形取 $k=\lceil C_1 B\rceil$，$C_1$ 足够大。将 $[f(Nz)+f(-Nz)]/2$ 在原点截到 $2k-2$ 次，记作 $P(z^2)$。在 $[-1,1]$ 上的一致误差至多一，且 $P(0)=f(0)$。将正负两点都合格的正指标递增排列为 $g_1,\ldots,g_G$，$G\ge N-m$。用以下好点插值，
$$
     x_j=\sin\frac{(2j+1)\pi}{4k},\quad
     y_j=g_{j+1+\lfloor(G-k)x_j\rfloor}/N,\quad
                     d=(G-k)/N,\qquad 0\le j<k .
$$
有 $d x_j\le y_j\le d x_j+1-d$，及 $y_j-y_i\ge d(x_j-x_i)$ 于 $j>i$。故对节点 $y_j^2$，在零点的 Lagrange 系数绝对值满足
$$
  \prod_{i\ne j}\frac{y_i^2}{|y_j^2-y_i^2|}
    \le
  \prod_{i\ne j}\frac{x_i^2}{|x_j^2-x_i^2|}\cdot
     \exp\left[\frac{2(1-d)}d\sum_{i=0}^{k-1} x_i^{-1}\right].
$$
第一因子至多 $C k$，因为 $x_i^2$ 是 $T_k(1-2x)$ 的根，$T_k$ 为第一类 Chebyshev 多项式。该多项式在零取一，在根处导数模至少 $2k$，最小根至少 $c/k^2$。末指数用 $x_i\ge c(i+1)/k$，$d\ge1/2$，故至多为 $C k(1-d)\log(2+k)$。对 $P(0)$ 作精确插值，每个好点的截断值至多 $e^L+1$，得到 (2)。

若二维格表 $f(i,j)$ 的两方向分别在固定另一格坐标时满足相同的全纯上界，且 $1\le |i|,|j|\le N$ 时至多 $\epsilon N^2$ 个坏格，其余 $|f(i,j)|\le e^L$，则
$$
 \boxed{\quad
       \log|f(0,0)|\le L+C\log(2+B)\big[1+B(\sqrt\epsilon+B/n)\big].
       \quad}                                                       \tag{3}
$$
最多 $\sqrt\epsilon N$ 行的坏点数超过 $\sqrt\epsilon N$。先对其余行用 (2)，再在零列用一次 (2)。不需要二维的联合全纯性。
