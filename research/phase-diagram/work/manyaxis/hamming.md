# 去掉一根轴的投影，可以把整点不等费用压到磁窗标准差

**研究推导，待复核。** 取[单符号的有限差分式](signcost.md)，$N\ge2$，图有限，度数、每点总边强有上界。$z_i$ 包含除 $T_i$ 外的所有坐标。给非负权 $a_i$，记
$$
                 X=T(a)=\sum_i a_i T_i,\qquad
                         V=\mu X^2 ,
$$
其中 $\mu$ 是各向同性原零场。以下不仅适用于固定位置上函数的和，也允许任意非线性联合读数。

## 结论

若实函数 $F$ 满足
$$
              |F(z)-F(z')|\le\sum_i a_i\mathbf1_{\{z_i\ne z'_i\}},
$$
则对任意实 $p\ge2$，
$$
          \boxed{\qquad
              \|F-\mu F\|_p\le C p\sqrt V .
          \qquad}                                                  \tag{1}
$$
于是对两份任意改权 $\nu^\pm$，记 $D=D(\nu^+\Vert\mu)+D(\nu^-\Vert\mu)$，有一份耦合满足
$$
          \boxed{\qquad
            E\sum_i a_i\mathbf1_{\{z_i^+\ne z_i^-\}}
                      \le C(\sqrt D+D)\sqrt V .
           \qquad}                                                 \tag{2}
$$
费用要求可见投影在该点的全部连续值完全相等。只保留 $N-1$ 个坐标中的任意部分或任意逐点函数时，结论仍成立。$N\ge3$ 时包括任意平面长度，且**不必给倍率容差**。本页没有把略去的一根符号也补齐。

## 邻点的磁窗

记 $\widehat a_j=\sum_i a_i J_{ij}$，则
$$
                  \mu T(\widehat a)^2\le C V .
                                                                  \tag{3}
$$
确实由给出可见表后的符号 Griffiths 比较，对 $i\sim j$，
$K_{ik}\ge c J_{ij} r_i^2 K_{jk}$，其中 $K_{il}=E[T_iT_l\mid z]$，$r_i=|T_i|$。$K_{jk}$ 随 $r_i$ 非降，给出其余长度时 $r_i$ 在 $[1/2,1]$ 上的概率有一致正下界，故
$\mu T_i T_k\ge c' J_{ij}\mu T_j T_k$。按度数上界在两端各用一次即得 (3)。

## 在真实场中做高阶差分

只需证 $p$ 为二次幂，再向上取整。$V=0$ 时权全零。先假定 $a_i\le\sqrt{V/p}$。取
$$
             t=\sqrt{p/V},\qquad h_i=t a_i,\qquad
                d\mu_h=e^{tX}d\mu/(\mu e^{tX}).
$$
由[删点式](signcost.md#符号长度到零处)可知
$$
        m_i(z)/r_i^2\le C\left(h_i+\sum_j J_{ij} m_j(z)\right).
$$
确实先按删点图的单点磁化上估，再用补满该点只增加各邻磁化。故
$$
       B(z)=\sum_i\frac{a_i m_i(z)}{t r_i^2}
                 \le C\sum_i a_i^2+C t^{-1}E_h[T(\widehat a)\mid z],
           \qquad \|B\|_{L^{p/2}(\mu_h)}\le C V .                  \tag{4}
$$
最后一步用 (3) 和两窗各自的[非负窗次高斯界](mean.md#单窗的四阶参数)。具体由 Cauchy，
$$
 \|T(\widehat a)\|_{L^{p/2}(\mu_h)}
      \le \|T(\widehat a)\|_{L^p(\mu)}
                             (\mu e^{2t X})^{1/p}\le C\sqrt{p V}.
$$
且 $N^{-1}\sum a_i^2\le V$。

写 $Y=F-\mu_h F$、$y_q=\|Y\|_{L^q(\mu_h)}$、$a_*=\max a_i$。对二次幂 $2\le q\le p$，将[差分式 (1)](signcost.md#结论)用于 $|Y|^{q/2}$，逐点把输入定成任一常值，得
$$
        y_q^q-y_{q/2}^q
                   \le C q^2 V (y_q+a_*)^{q-2}.
$$
确实差分模至多 $\tfrac q2 a_i(|Y|+a_*)^{q/2-1}$，再用 (4) 和 Hölder。$q=2$ 时也可直接对 $Y$ 应用原方差式，得 $y_2^2\le C V$。若 $y_q\ge q\sqrt V$，则 $(y_q+a_*)^{q-2}\le e\,y_q^{q-2}$。故每步都有
$y_q^2\le y_{q/2}^2+C q^2 V$，累加即得 $y_p\le C p\sqrt V$。

因 $Y$ 只读可见表，给出它后原符号律仍有全反号对称，故 $\mu(e^{tX}\mid z)\ge1$。从而
$$
                 \|Y\|_{L^p(\mu)}
                     \le(\mu e^{t X})^{1/p} y_p\le C p\sqrt V .
$$
再换回原均值即可。

若有 $a_i>\sqrt{V/p}$，先在 $F$ 内把这些坐标固定。总误差至多
$\sqrt{p/V}\sum_i a_i^2\le N\sqrt{p V}$。在其余点沿用相同 $t$，把重权位置的场降到零。其余点的两个磁窗方差上界仍用原 $V$，因为各真实二点非负。故前述证明完整适用。

## 运输与事件

由 (1) 的指数级数和中心化，$|s|\le c/\sqrt V$ 时
$\log\mu e^{s(F-\mu F)}\le C s^2 V$。对两份改权用相反符号作熵变分并优化，即得 (2)。严格地用连续代价
$\sum_i a_i\min(1,m |z_i-z_i'|)$ 逐渐逼近不等点费用，任一该度量的 $1$-Lipschitz 测试都满足 (1) 的条件。由连续输运对偶和耦合紧性送 $m\to\infty$，可直接处理连续坐标相等的要求。

三维最近邻零磁化点，在 $n$ 个等权位置上，$V\le C n^{5/3}$，由[点值红外界](../../../ising-to-o-n/work/continuity/maximal.md)及分层求和。于是两份各有质量至少 $e^{-D}$ 的事件，可在条件律间耦合到可见整表的期望不等数至多 $C(\sqrt D+D)n^{5/6}$。此处在无限体积上可先对有限点读数取周期极限。有限组上的原边缘有一致有界连续密度，或先用连续输运代价的对偶测试取极限即可。
