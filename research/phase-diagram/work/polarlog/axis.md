# 同时保留全部坐标绝对值的对数 Poincaré 界

研究推导，待复核。任意固定有限 $N\ge2$，有限铁磁图，$s_i=(z_i,T_i)\in S^{N-1}$，作用为
$$
         \sum_{i<j} J_{ij}s_i\cdot s_j+\sum_i(H_i\cdot z_i+h_i T_i),
          \qquad J_{ij}\ge0,\qquad h_i>0 .
$$
各处 $\sum_j J_{ij}+|H_i|+h_i\le B$。$H_i$ 是任意实向量。记 $\mu$ 为该律，取一套固定的正交坐标，以最后一轴读 $T$。在整张记录上写
$$
                    Y_{ib}=\log |s_i^b|,\qquad 1\le b\le N .
$$
零坐标只发生在零测集。则
$$
          \boxed{\qquad
      \operatorname{Var}_\mu F(Y)
          \le C_{N,B}\sum_i\frac1{h_i}\,
                           \mu|\nabla_{Y_i}F(Y)|^2 .
                    \qquad}                                         \tag{1}
$$
可取光滑有界且有界一阶导数的测试，或取其在相应一阶范数下的闭包。各点的导数可以按支撑保留。若只读某些 $h_i>0$ 的点，其余各处允许 $h_i=0$，用正场逼近即可。限于固定的一套坐标绝对值，不允许再把相应符号作为已知量。

相比[平面半径的平方根](../center/root.md)，可见的单个坐标和二维平面在零附近均可直接取对数。关键是先对一个可见坐标的**两种符号**作差，再用一维 Hardy。这里得到方差界，未声称不截断对数的二次输运不等式。

## 保留平方公式的一项对角导数

给定所有 $z$，记 $t_i=\sqrt{1-|z_i|^2}$，$T_i=t_i\sigma_i$，剩下为符号 Ising。沿用[单符号正场](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)的条件量 $m_i=\langle T_i\rangle$，$M_{ii}$ 为两枚同点标签分别到场的权。按[隐轴的两枚标号 (2)](../center/metric.md#隐轴的两枚标号)，
$$
     m_i\asymp t_i^2 b_i,\qquad M_{ii}\ge c h_i t_i^4 b_i,\qquad
       b_i=h_i+\sum_j J_{ij}\langle T_j\rangle_{-i}\le B .            \tag{2}
$$
下标 $-i$ 表删除该点。该处证明使用的单点第一枚场腿正好给 $h_i$，其它场无须与它相同。尤其 $b_i$ 不读 $z_i$。

记 $\rho$ 为可见边缘，$\mathcal L\psi=-\rho^{-1}\sum_i\operatorname{div}_i(\rho m_i\nabla_i\psi)$，$w_i=\nabla_i\psi$。由[平方恒等式 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)的正场版本，
$$
       \sum_i\mu\left[h_i m_i |w_i|^2+M_{ii}\|\partial_i w_i\|^2\right]
                          \le\mu(\mathcal L\psi)^2 ,                 \tag{3}
$$
其中 $\partial_i$ 是全部可见分量的导数。$H_i$ 只加线性势，不影响 Hessian。可先对投影多项式使用这些式子。

## 对一个坐标配对

取 $\delta>0$，将每个 $Y$ 暂换成 $\frac12\log((s_i^b)^2+\delta^2)$。对 $b<N$，在
$\mu[F(Y)\mathcal L\psi]=\sum_i\mu[m_i w_i\cdot\partial_i F(Y)]$
的对应项固定其余 $z$ 坐标，只留 $z_i^b=\pm u$。令 $R^2=1-\sum_{a<N,\,a\ne b}(z_i^a)^2$，则 $t_i^2=R^2-u^2$。给定 $u$，

* $m_i$ 在两种符号下相同，因为整个条件 Ising 图相同；
* $\partial_{Y_{ib}} F$ 在两种符号下相同；
* 符号条件均值为 $\tanh(c u)$，$|c|\le B$，整个坐标的条件密度与 $dz_i^b/t_i$ 一致可比。

故令 $W(u)=w_i^b(z_i^b=u)$、$V(u)=\mathbb E[\operatorname{sgn}(z_i^b)w_i^b\mid u,\text{其余坐标}]$，有
$$
           |V(u)|\le \tfrac12|W(u)-W(-u)|
                           +C u(|W(u)|+|W(-u)|).
$$
对 $f(u)=W(u)-W(-u)$，$f(0)=0$，权 $(R^2-u^2)^{3/2}$ 递减。对每个初段用一维 Hardy，再按层积分，得到
$$
            \int_0^R t_i^3 |f|^2 u^{-2}\,du
                        \le 4\int_0^R t_i^3 |f'|^2\,du .
$$
初段上的式子可对 $1/u$ 分部并丢去右端非正边界项。因 $u/(u^2+\delta^2)\le1/u$，由 (2) 得
$$
    h_i\mu\left[m_i^2 V(u)^2
                          \frac{u^2}{(u^2+\delta^2)^2}\right]
        \le C\mu\left[h_i m_i |w_i|^2+
                                  M_{ii}\|\partial_i w_i\|^2\right].
                                                                      \tag{4}
$$
在配对中必须先取 $V$，不作符号平均时左边对一般光滑 $W$ 未必有一致上界。

## 隐轴及极限

对 $Y_{iN}$ 的项，导数向量是 $-z_i/(t_i^2+\delta^2)$。按[单点径向 Hardy (3)](../center/root.md#两处小半径)，有
$$
       h_i\mu\!\left[\frac{m_i^2|w_i|^2}{(t_i^2+\delta^2)^2}\right]
        \le C\mu\left[h_i m_i |w_i|^2+M_{ii}\|\partial_i w_i\|^2\right].
$$
确实由 $m_i\le C t_i^2$，只需该文的 $t_i^{-2}$ 项。该证明仅用球壳 $t_i<1/2$ 上的径向积分，适用于这里的全部维数，包括可见坐标只有一维时的两个方向。单点条件律相对投影先验始终有上下界。

把各项与 $\partial_{Y_{ib}}F$ 配对用 Cauchy，结合 (3)、(4) 得
$$
     |\mu[F(Y)\mathcal L\psi]|^2
       \le C \mu[(\mathcal L\psi)^2]\sum_i h_i^{-1}\mu|\nabla_{Y_i}F|^2 .
$$
由同一平方公式的像稠密性推出 (1) 的正则化版本。令 $\delta\downarrow0$ 即得所述结论。对线性增长且有界梯度的光滑测试可先在记录空间截断，各坐标对数有二阶矩。
