# 真内球与整圈白噪声报告的平方密度

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 的非高斯伸缩协变磁子列，分量二点 $\delta_{ab}|x-y|^{-q}$，无接触，$1<q=2\Delta<3/2$。不用柱曲率、原格二点平方紧性、全格距收敛或连续场的 Markov 性。以 $X$ 表 $B_{1/8}$ 内**全部真实磁记录**，$Y$ 为
$$
              Y=W+\tau\Phi\big|_D,\qquad
                D=\{1\le|x|\le L\},\qquad L>1 ,
$$
其中 $W$ 是独立双分量标准白噪声。以 $\mu$ 为 $X$ 的真实边缘，$\gamma$ 为纯噪声律，$p\,d\gamma$ 为报告真边缘 $\nu$。则存在
$$
             f=\frac{d\mathcal L(X,Y)}{d(\mu\otimes\gamma)},\qquad
             k=\frac{d\mathcal L(X,Y)}{d(\mu\otimes\nu)} .
$$
每个固定 $2\le b<\infty$ 和任意有限 $\tau\ge0$ 下有
$$
  \boxed{\quad
      \|f\|_{L^2(\mu;L^b(\gamma))}
                 +\|k\|_{L^2(\mu;L^b(\nu))}
                 \le \exp(C_{L,b}(1+\tau)^{A}) .
         \quad}                                                     \tag{1}
$$
$A<\infty$ 只依赖场。特别是真内球到整个带噪外壳的预测为 Hilbert–Schmidt 算子。与[原格六面分带](../pressure/box.md)相比，这里使用严格的 $q<3/2$ 和非高斯伸缩协变，只在连续场上取值；优点是基准可取纯噪声、内球变量的指数可直接到二。

## 一侧的任意剂量

取固定坐标平面，内球在过去侧。对未来一侧距平面至少 $c>0$ 的有界区域 $E$，先取有限个互不相交格胞的归一指示，格胞关于所用平面反射后仍在同一细分内。以 $S_i=\Phi(h_i)$ 记这些窗的信号，包括两种颜色，$h_i=|Q_i|^{-1/2}\mathbf1_{Q_i}$。令 $f_X$ 为报告给定 $X$ 后相对标准高斯的密度。有
$$
  \begin{aligned}
    \int f_X(y)^2\,d\mu(X)d\gamma(y)
       &=\sum_{m\ge0}\frac{\tau^{2m}}{m!}
                 \sum_{i_1,\ldots,i_m}
                           E\left|E\left[\prod_l S_{i_l}\mid X\right]\right|^2\\
       &\le E\exp\left(\tau^2\sum_i S_i\vartheta S_i\right)
                    \le \exp(C_{c,L}(1+\tau)^A).
  \end{aligned}                                                       \tag{2}
$$
第一式可给定 $X$ 后取两独立样本，按高斯密度比积分再展开。有限表的各固定强度平方指数矩由[正窗的严格增压](../coboundary/power.md)及 Hölder 得到。中间一步仅需平面反射 Cauchy，任一未来侧磁多项式 $P$ 的条件二阶范数平方至多 $E[P\vartheta P]$，因为可与过去侧任意真二阶单位变量配对。最后一步为[连续格胞的镜像重叠 (3)](mirror.md#在连续场格胞中使用熵估计)，未扣的平均在固定正间距有常数界。若平面不经过原点，先平移即可。

## 在同一对条件样本上分六面

将 $D$ 略放大为两只同心坐标立方之间的差，使外立方边长固定，内立方半边长为 $1/2$。将该区域分为至多六个不交部分，各自严格在一张 $x_j=\pm1/4$ 平面的外侧且距离至少 $1/4$。取所有切面和立方边界都对齐的递增二进细分，必要时将外立方再扩大固定倍数。按[成对先验的分面法](../entropy/pair.md#成对先验的磁重叠)，给定 $X$ 后抽两份独立条件样本 $S,S'$。对整张有限表有
$$
      \int f_X(y)^2\,d\mu(X)d\gamma(y)
              = E\exp\left(\tau^2\sum_{a=1}^6 O_a\right),
                    \qquad O_a=\sum_{i\in E_a} S_i S_i'.
$$
此处 $E_a$ 给一面的全部坐标，包括两色。按 Hölder 上界为 $\prod_a(E e^{6\tau^2 O_a})^{1/6}$。每一项恰是该面单独报告、振幅放大到 $\sqrt6\tau$ 时的条件密度平方积分，故 (2) 可逐面使用。六面共用同一对真实条件样本，无需给出其它面之后再作半空间预测。这证明 (1) 中 $f$ 的 $b=2$ 估计。按细分密度鞅取极限，再投影回 $D$ 内的报告即可。初始的内球记录始终没有截断。

## 换成真报告边缘

给定内记录，放大振幅再按 Ornstein–Uhlenbeck 核降低剂量，恰好恢复原报告密度。由[高斯超收缩和反超收缩](../arm/report.md#整盒报告的负矩)得到
$$
  \|f_\tau\|_{L^2(\mu;L^b(\gamma))}
          \le\|f_{\sqrt{b-1}\tau}\|_{L^2(\mu\otimes\gamma)},\qquad
                  \|p_\tau^{-1}\|_{L^b(\gamma)}
                        \le\exp(C_{L,b}(1+\tau)^A).
$$
第二项用放大到 $\sqrt{2(1+b)}\tau$ 时 $p$ 的二阶界，由均值一先插到 $1/2$ 阶再反超收缩至 $-b$ 阶。均可先在每个有限坐标表作，再用下半连续性及鞅极限。现在
$$
          \|f_X/p\|_{b,\nu}
                \le\|f_X\|_{2b,\gamma}\|p^{-1}\|_{2(b-1),\gamma}^{1-1/b}
$$
逐个 $X$ 成立。取外面的二阶范数即得 (1)。
