# 用层谱原子和复参数圆盘控制真质量的变化速度

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。取实场 $hX$，记 $\tau=\tau(\beta,h)$ 为[真实横向指数质量](pole.md)，允许 $h=0$ 且 $\beta\notin\mathcal D_N$。置
$$
                       u(\beta,h)=\log\tanh(\tau/4).
$$
以下比较用真正的谱端点，不要求它与其余支撑之间有隙。

## 结论

任意 $\beta>0$ 和 $h_1,h_2>0$ 有
$$
    \boxed{\qquad
        |u(\beta,h_2)-u(\beta,h_1)|
                    \le |\log(h_2/h_1)|.
        \qquad}                                                       \tag{1}
$$
因而 $\tanh(\tau/4)/h$ 随 $h$ 不增，$h\tanh(\tau/4)$ 不减。没有得到 $\tau$ 本身关于场单调。若 $\beta\in\mathcal D_N$，则 $\tau(\beta,h)\to0$。确实 $\chi(h)=M(h)/h$ 趋于无穷，见[弱场下界](../disorder/average.md)，而[轴值谱](../../../ising-to-o-n/work/continuity/charge-mass.md#一柱上的一荷能量)给 $G(x)\le e^{-\tau|x|_\infty}$。于是沿 $h\downarrow0$，
$$
          \frac{\tau(\beta,h)}h
             \quad\text{有严格正或无穷大的极限}.
$$
其中 $G(x)$ 表示实际场下一根横轴的二点。这里未要求零场磁化为零。

$u$ 在正参数处局部 Lipschitz，且在严格零场磁化率有限的区域也对 $(\beta,h)$ 局部 Lipschitz，允许 $h$ 变号。在正紧逆温区间上有
$$
 \boxed{\quad
    |\partial_\beta u(\beta,h)|
            \le \begin{cases}
               C/h,&0<h\le1,\\
               C/w_\beta,& h=0,\ \beta\notin\mathcal D_N ,
                \end{cases}
         \quad\text{在每个所列的水平线上几乎处处}.
        \quad}                                                       \tag{2}
$$
$w_\beta$ 是[联合复邻域](../disorder/analytic.md#结论)中零场实锥宽度与一取小后，沿偶周期盒的下极限。在所列零场区域 $w_\beta>0$。例如 $N\ge3$ 时可用该文 (2) 的下界。这改进了[严格零场的连续性指数](holder.md)，没有给温度变化指定符号。

## 层和作为参数圆盘上的函数

取 $l\ge0$，写
$$
        f_l=\sum_{y\in\mathbb Z^2} G(l,y)
              =\int_{[0,1]} r^l\,d\omega(r),\qquad
       q=\max\operatorname{supp}\omega=e^{-\tau}.
$$
实参数在上述有质量的区域内，$\omega$ 是正测度，$0<q<1$，且 $\omega(\{q\})$ 一致离零于紧集，见[谱边原子](pole.md#结论)及[严格零场](diffusion.md#结论)。相应的 $f_0$ 在这些紧集一致有界。

下面各复单位圆盘 $|z|<1$ 上，$f_l$ 关于 $z$ 全纯，并在紧集上一致有界，上界不依赖 $l$。

* 固定正逆温度，取任意 $h_*>0$，$h=h_*(1+z)/(1-z)$。
* 固定所给实参数为中心，按[联合复邻域](../disorder/analytic.md#结论)取任一直线圆盘，标量键与场增量为 $z$ 乘一对实数。正场 $h\le1$ 可取两数绝对值和至多 $c h$，零场可取至多 $c w_\beta$。缩小常数后实直径留在对应的有质量区域。大正场也有局部圆盘，由该文[大正场估计](../disorder/analytic.md#大正场的局部估计)及矩形延拓。

说明一致有界性。在偶周期盒上给纵向场外再加横向复场
$(a e^{\mathrm i k x_1}+b e^{-\mathrm i k x_1})Y_x$，$k$ 为一维格频。在任意较小闭圆盘上，两系数可以在统一的小开圆盘中取值且配分非零。第一种情形用[球面锥管](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)，第二种直接用上引联合复邻域。取体积归一化的对数，在实中心零附加场处选实值，它在各紧子集有统一上界于实部，中心值也有界。因此由 Borel–Carathéodory，再以 Cauchy 估计，混合导数 $\partial_a\partial_b$ 在附加场零点有一致上界。该导数正是 $\widehat G(k,0,0)$。按第一轴频率作离散逆变换即得周期层和的一致界。实直径上的体极限由[正场指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)与[可和区指数尾](../disorder/stable.md)得到，故正规族给出所需的全纯性。局部联合 Lipschitz 所用的圆盘可在充分小的实参数邻域一致选取，直接在上面的开域中平移中心即可。

## 圆盘上的谱端点

下面只用上一节的圆盘条件。对实直径 $-1<x<1$，把层和、测度与端点记为 $f_l(x),\omega_x,q(x)$。证明
$$
   \left|\log\tanh\!\frac{\tau(x_2)}4-
          \log\tanh\!\frac{\tau(x_1)}4\right|
           \le 2|\operatorname{artanh} x_2-\operatorname{artanh} x_1|.
                                                                    \tag{3}
$$
固定 $0<a<1$，置
$$
         \phi(r)=2\operatorname{artanh}\sqrt{a r},\qquad
                       b(x)=\phi(q(x)).
$$
对任意实频率 $\xi$，$C_\xi(r)=\cos(\xi\phi(r))$ 在 $|r|<1/a$ 全纯，因余弦为偶函数。该域内 $|\Im\phi|<\pi/2$，因为
$(1+\sqrt{a r})/(1-\sqrt{a r})$ 的实部严格正，故 $|C_\xi|\le e^{\pi|\xi|/2}$。取 $1<R<1/a$，将 $C_\xi$ 的 $r^l$ 系数与 $f_l(z)$ 配对，则系数的模至多 $R^{-l}e^{\pi|\xi|/2}$。由此
$$
               A_\xi(x)=\int C_\xi(r)d\omega_x(r)
$$
延拓到参数圆盘。在每个 $|z|\le d<1$ 上有 $|A_\xi(z)|\le C_d e^{\pi|\xi|/2}$，而在实直径段上有 $|A_\xi(x)|\le C_d$，常数还可依赖 $a$。

令 $K(t)=(\sin(t/2)/(t/2))^2$，零点取一，即
$K(t)=\int_{-1}^1(1-|v|)e^{\mathrm i vt}dv$。对固定实数 $c>0$ 和正整数 $n$ 取
$$
 \begin{aligned}
  F_{n,c}(z)&=2\int_{-1}^1(1-|v|)\cos(nvc) A_{nv}(z)\,dv,\\
  F_{n,c}(x)&=\int\big[K(n(\phi(r)-c))+K(n(\phi(r)+c))\big]
                                                \,d\omega_x(r).
 \end{aligned}
$$
在 $|z|<d$ 的上下半圆用两常数定理，得到
$$
        |F_{n,c}(z)|\le C'_d
             \exp\left(n\left|\arg\frac{d+z}{d-z}\right|\right).
                                                                    \tag{4}
$$
因为上半圆的弧调和测度为 $\tfrac2\pi\arg[(d+z)/(d-z)]$，下半圆取相反数。尤其在任何实紧子段上 $|\partial_x F_{n,c}|\le C n$，只须在半径 $c_0/n$ 的小圆上用 (4) 和 Cauchy。此界不依赖 $c$。

先证 $b(x)$ 局部 Lipschitz。在实紧子段上设原子重下界为 $w>0$，总质量上界为 $M$。若 $b(x)>b(y)$，取 $c=b(x)$，则 $F_{n,c}(x)\ge w$，而
$$
                  F_{n,c}(y)\le
                              \frac{8M}{n^2(b(x)-b(y))^2}.
$$
取 $n$ 为 $4\sqrt{M/w}/(b(x)-b(y))$ 向上取整，由导数界得 $b(x)-b(y)\le C|x-y|$。反向交换两点。此步允许常数依赖原子重，固定 $a$ 后也得到 $\tau,u$ 局部 Lipschitz，因为 $q$ 局部留在 $(0,1)$。

## 放大后消去原子重

取 $b$ 的可微点和 $x\mapsto\omega_x(\{q(x)\})$ 的 Lebesgue 点。这些条件分别在几乎处处成立，原子重可测是由
$\omega_x(\{q(x)\})=\lim_l q(x)^{-l} f_l(x)$。先以圆盘自同构把该点移到零，下文导数采用新坐标。写 $c=b(0)$，$w_0=\omega_0(\{q(0)\})$。由 (4)，$F_{n,c}(z/n)$ 在趋于全平面的圆盘上为正规族。每个整函数极限 $F$ 满足
$$
                      |F(z)|\le C'_d e^{2|\Im z|/d}
                                 \qquad(0<d<1).                      \tag{5}
$$
这里固定 $d$ 再令 $n$ 趋于无穷。

在实线紧段有
$$
                 F_{n,c}(t/n)\ \longrightarrow\
                            w_0 K(b'(0)t)
                       \qquad\text{在 }L^1(dt)\text{ 中}.
                                                                    \tag{6}
$$
确实 $\omega_x$ 随 $x$ 弱连续，由各阶矩连续和紧支撑得到。对任意 $\eta>0$，$\phi(r)$ 落在 $[c-\eta,c+\eta]$ 内的质量在 $x\to0$ 时上极限至多为 $\omega_0$ 在同一闭区间原像的质量。再让 $\eta\downarrow0$，上界趋于 $w_0$。已知端点原子重在 $t/n$ 处于实紧段上按 $L^1$ 趋于 $w_0$，故该邻域除端点原子外的平均质量可任意小。邻域外的第一项由 $4/(n\eta)^2$ 上估，第二项在整个支撑上由 $4/(nc)^2$ 上估。端点处 $n(b(t/n)-b(0))$ 在实紧段一致趋于 $b'(0)t$，得到 (6)。

于是 $F(z)=w_0 K(b'(0)z)$。$w_0>0$，在虚轴沿 $z=\mathrm i y$ 令 $y\to\infty$，其对数除以 $y$ 趋于 $|b'(0)|$。由 (5) 送 $d\uparrow1$，得 $|b'(0)|\le2$。变回原坐标给 $|b'(x)|\le2/(1-x^2)$ 几乎处处。用已证的局部 Lipschitz 性积分，再送 $a\uparrow1$。因
$$
       2\operatorname{artanh}(e^{-\tau/2})=-\log\tanh(\tau/4)
$$
即得 (3)。代回第一种圆盘有 $2\operatorname{artanh}x=\log(h/h_*)$，得到 (1)。第二种按圆盘半径换元给 (2) 及所述局部联合控制。
