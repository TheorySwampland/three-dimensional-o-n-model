# 有序区越过相关长度后的横轴局部极限

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，$\beta$ 在有序集内任一紧区间。令 $h=R^{-2}$，$T_h$ 是一根横轴的实际二点，写
$$
        \lambda=m/\rho,\qquad A=m^2/\rho,\qquad
        b=\sqrt\lambda/R .
$$
时间坐标为 $l\in\mathbb N$，横向坐标为 $y\in\mathbb Z^2$。这里 $b$ 是由零场体量给出的标度质量，$\tau_h$ 是[真实指数质量](pole.md)。

## 结论

任取 $0<\delta<1/8$。沿 $R\to\infty$ 且 $l/R\to\infty,\ l\le R^{1+\delta}$ 的任意列，
$$
 \boxed{\qquad
      \sup_y\left|l e^{b l} T_h(l,y)
                    -\frac{A}{4\pi}
                           \exp\left(-\frac{b|y|_2^2}{2l}\right)\right|
                          \longrightarrow0 .
       \qquad}                                                       \tag{1}
$$
还有
$$
               \sum_y T_h(l,y)\sim\frac{A}{2b}\,e^{-bl}.
                                                                    \tag{2}
$$
故按该层二点归一，$\sqrt{b/l}\,y$ 有二维标准高斯局部极限和任意固定阶矩收敛。式中 $b$ 均可换为 $\tau_h$。这补充了[固定相关长度倍数的终点公式](../thermal/endpoint.md#终点)，这里只读二点本身。未得到先固定 $h$ 再送 $l$ 到无穷的同一结论。

## 带质量的转移谱锥

说明所用锥下界。对于两维横向实频率 $p$，在时间 $l$ 写
$$
       F_l(p)=\sum_y e^{\mathrm i p\cdot y} T_h(l,y)
                      =\int e^{-l E}\,d\omega_p(E).
$$
由[正层谱](diffusion.md#固定横向频率时的正谱)，$E\ge\tau_h$。置
$$
      a=4\sinh^2(\tau_h/2),\qquad y_j=2-2\cos p_j,\qquad
                          d(v)=(\sqrt{4+v}-2)^2.
$$
则在 $\omega_p$ 支撑上有
$$
       4\sinh^2(E/2)\ge y_1+y_2+a-d(a)-d(y_2+a).
                                                                    \tag{3}
$$
事实上在[坐标和面对角切片的三次延拓](../erosion/cone.md#三次延拓)中，初始的每个坐标切口已可取 $(-\infty,-a]$。这由 (3) 前的层谱表示、几何求和、坐标置换即得。只用到单点自旋的同一二点函数，齐次实场保留所需反射正性。若在某两个坐标中，第三个频率固定，两条切口均已缩到 $(-\infty,-c]$，该文第二、三次延拓以 $c$ 代入给第一坐标的谱下界 $y_1+c-d(c)$。称这里的 $y_1$ 为第二坐标的 Laplace 变量。先把 $y_2$ 对应的坐标与另两轴分别配对，得到另两轴的切口可取 $c=y_2+a-d(a)$。再对这两轴应用刚才的延拓，用 $d$ 不减即得 (3)。只在实坐标频率变动，所有紧集上的一致性由固定 $h$ 时绝对可和和缩小切口的正谱表示保证。

由 (3)，当 $p$ 充分小时，设 $q=|p|_2$，则
$$
             E\ge \tau_h+c\min(q^2/b,q)-C b^3 .
$$
用 $d(v)\le C v^2$ 和 $a\asymp b^2$，可先得 $4\sinh^2(E/2)\ge a+c q^2-C b^4$，再按 $q\le b$ 与 $q>b$ 分开。对其余频率由[无质量项](../erosion/cone.md#转移能量和格点动量的显式下界)亦可取同一形式。由于 $F_0(p)\le F_0(0)\lesssim 1/b$，有
$$
          b e^{b l} F_l(p)
                   \le C e^{-c l\min(q^2/b,q)}
                     \qquad(l\le R^{1+\delta}).
                                                                    \tag{4}
$$
这里 $F_0(0)$ 的上界来自非零频率的红外界和 $\widehat T_h(k)\le M(h)/h$，沿时间频率积分并在 $b$ 处分开。还用了[质量误差 (2)](pole.md#结论)，它给 $l|\tau_h-b|\to0$。

## 单个低频率上的集中

取固定 $\xi\in\mathbb R^2$，令 $p=\sqrt{b/l}\,\xi$，于是 $R p\to0$。按[四次谱矩比较](mass.md#归一谱在主要质量附近集中)在该横频率取概率
$$
     d\gamma_p(E)=
          \frac{\coth(E/2)}{\widehat T_h(0,p)}\,d\omega_p(E),
       \qquad U(E)=\frac1{4R^2\sinh^2(E/2)} .
$$
有
$$
    \widehat T_h(0,p)\sim A/b^2,\qquad
    \int\left(U(E)-\frac1{\lambda+|R p|_2^2}\right)^2d\gamma_p(E)
                               \le C_\epsilon R^{-5/4+\epsilon}.
                                                                    \tag{5}
$$
确实把时间频率取为 $v/R$，除以时间零频值，按[场波谱的首次修正](../thermal/correction.md#结论)和[固定频率导数](../thermal/fluctuation.md#结论)，在 $v=0$ 到四次等于
$$
                \frac1{1+v^2 U_*}+O_\epsilon(R^{-5/4+\epsilon}),
       \qquad U_*=\frac1{\lambda+|R p|_2^2+O(R^{-1})}.
$$
这里分母的 $O(R^{-1})$ 不读 $v$。将时间正谱的几何和同样展开，得 (5)。

取 $0<\eta<1/2-\delta$。在
$|U-(\lambda+|Rp|_2^2)^{-1}|\le R^{-\delta-\eta}$
上，一致有
$$
   \frac{\tanh(E/2)}b\longrightarrow\frac12,\qquad
          l(E-b)=l(\sqrt{b^2+|p|_2^2}-b)+o(1)
                         \longrightarrow\frac{|\xi|_2^2}2 .
$$
补集概率由 (5) 趋零。在整个支撑上
$e^{-l(E-b)}\tanh(E/2)/b$
一致有界，因为 $l b\to\infty$ 且 $E\ge\tau_h=b+o(1/l)$。故
$$
                b e^{bl} F_l\big(\sqrt{b/l}\,\xi\big)
                          =\frac A2 e^{-|\xi|_2^2/2}+o(1).
$$
取 $\xi=0$ 即为 (2)。在缩放频率下 (4) 由可积函数 $C\exp[-c\min(|\xi|_2^2,|\xi|_2)]$ 控制。以 $dp=(b/l)d\xi$ 作 Fourier 逆变换，绝对误差对所有 $y$ 一致，得 (1)。最后由[扩散尾界 (1)](diffusion.md#结论)及 $\chi\tau_h\asymp 1/b$ 得归一化后的所有固定阶矩一致可积。
