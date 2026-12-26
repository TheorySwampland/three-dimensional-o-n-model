# 远处分组后没有额外的共同频率指数

**研究推导，待复核。** 用[好尺度二点](rapidity.md) $G(1,y)$ 与[共同频率权](ray.md) $\Phi$，$m=2k$。给定实向量 $\mathbf a=(a_1,\ldots,a_k)$，均非零。记
$$
 \begin{aligned}
    I(u,\mathbf a)=\int_{\mathbb R^{2k}}\!
           \Phi(\mathbf v,\mathbf v')
                \prod_{j=1}^k
              G(1,v_j-v'_j)e^{-i u a_j(v_j-v'_j)}
                                      \,d^k v\,d^k v'.
 \end{aligned}                                                       \tag{1}
$$
则在任意符号不变的非空开参数盒内，均**不可能**有对某个 $\delta>0$ 的一致界
$$
              |I(u,\mathbf a)|\le C(1+u)^B
                         \exp[-u(\textstyle\sum_j|a_j|+\delta)]
                                      \qquad(u\ge2).                 \tag{2}
$$
允许每个 $G$ 的频谱没有原子。这里的多项式权包括第零个虚点，实轴上在碰撞处为零，不能直接把每一对改成未加权的自配对。

## 逐组取远距

在[原格求和 (1)](ray.md)中，取
$$
       (t,x)=(S,jD S),\quad (0,jD S),\qquad 1\le j\le k ,
$$
正时刻的每枚腿 $Z^{\sigma_j}$，$\sigma_j=\pm1$，对应零时刻取共轭，频率系数为 $(\mathbf a,-\mathbf a)$。$D$ 为大正整数。中性两腿还可先将词取内部角共轭偶部或奇部，两侧同时如此。对固定 $u,\mathbf a$，
$$
       \lim_{D\to\infty}\limsup_{R\to\infty}
                          |f_S(u)-c_* I(u,\mathbf a)|=0,             \tag{3}
$$
其中 $c_*=1$，取内部投影时为 $1/2$。

事实上按 $x$ 分成 $k$ 组。真实 $2k$ 腿两两至少相距 $S$，跨组至少相距 $D S$。由[跨组配对上界](../../../ising-to-o-n/work/os/cluster.md)，将各组改为独立的误差在除以 $g(S)^k$ 后为 $O_k(D^{-1})$，用[轴方向外估计 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)即可。内部共轭型的交叉项在每组不平衡，故独立组项为零。$\Phi$ 及其绝对值可积，格点 Riemann 和的远尾一致可去。剩余每一组用[二点局部极限 (3)](rapidity.md)，得到 (3)。

## 在每根腿上单独作频率平均

记 $p_j$ 为与 $v_j-v'_j$ 对偶的频率，$\lambda$ 是 [时间一的正谱](rapidity.md)，$\omega=e^{|p|}\lambda$。用不附 $2\pi$ 的负号 Fourier 变换，写
$$
       K(\mathbf b)=\int \Phi(\mathbf v,\mathbf v')
                 e^{-i\sum b_j(v_j-v'_j)}\,d^k v\,d^k v',
\qquad
       I(u,\mathbf a)=\int K(u\mathbf a-\mathbf p)
                                      \prod_j d\lambda(p_j).
$$
以 $W\ge4$，把每对的两个坐标向相反虚方向各移一单位，得 $|K(\mathbf b)|\le C e^{-2\sum|b_j|}$。固定开盒内部的 $\mathbf a^*$，令 $\epsilon_j=\operatorname{sgn}a^*_j$。作平均
$$
      J(u)=\int_{\mathbb R^k} I(u,\mathbf t/u)
             \prod_j \left[e^{\epsilon_j t_j}
                         e^{-(t_j-u a^*_j)^2/u}\right]\,d^k t.
$$
因 $e^{\sum\epsilon_j t_j}|K(\mathbf t-\mathbf p)|
                  \le C\prod e^{|p_j|-|t_j-p_j|}$，
由 $\omega$ 的多项式上界得
$e^{\sum\epsilon_j t_j}|I(u,\mathbf t/u)|\le C(1+|\mathbf t|)^C$。
故盒外部分为 $O(e^{-c u})$。若 (2) 成立，盒内也为 $O(e^{-c' u})$。

对每一 $j$ 记
$$
       M_j(u)=\int e^{-(p-u a^*_j)^2/u}\,d\omega_j(p),\qquad
                   d\omega_j(p)=e^{\epsilon_j p}d\lambda(p).
$$
$\omega_j\le\omega$，在对应半轴等于 $\omega$。由[各正比例区间的下界 (4)](rapidity.md)，$M_j(u)\ge e^{-o(u)}$。确实对任意小固定 $d>0$，在 $|p-u a^*_j|\le d u$ 内只损失 $e^{-d^2u}$ 及一个多项式。用 $b_j=t_j-p_j$ 换元得
$$
   \frac{J(u)}{\prod M_j(u)}
       =\int K(\mathbf b)e^{\sum\epsilon_j b_j}
           \prod_j
               \left[\frac{\int e^{-(p+b_j-u a^*_j)^2/u}
                                      d\omega_j(p)}{M_j(u)}\right]
                                                      d^k b .
$$
极限等于 $\int K(\mathbf b)e^{\sum\epsilon_j b_j}\,d^k b$。为说明支配，先把每个 $p$ 限在 $|p-u a^*_j|\le d u$，固定 $0<d<1/4$。括号至多 $e^{2d|b_j|}$，一致可积，且对固定 $b_j$ 趋于一，因为相应的归一高斯权在 $|p-u a^*_j|/u$ 上集中于零。舍去部分用 $e^{-|b_j|}$ 及高斯，若 $|b_j|\ge d u/2$ 先付一半指数，再对 $p$ 取多项式上界，若较小则先付高斯的指数。两者在除以全部 $M_j$ 后仍指数小。

## 极限的符号

令 $l_j=(v_j+v'_j)/2$，$x_j=v_j-v'_j$。按 $x_j$ 作 Fourier 反演至虚点 $x_j=-i\epsilon_j$，有
$$
    \int K(\mathbf b)e^{\sum\epsilon_j b_j}\,d^k b
             =(2\pi)^k\int
                 \Phi(\mathbf l-i\boldsymbol\epsilon/2,\
                           \mathbf l+i\boldsymbol\epsilon/2)\,d^k l.
$$
各 $w$ 成对共轭，乘积严格正。Vandermonde 带上原点共 $2k+1$ 枚坐标，其共轭交换 $k$ 对，故取 $2M$ 次幂后实符号恒为 $(-1)^{kM}$，除碰撞外不为零。于是此积分非零。这与 $J(u)$ 的指数小量矛盾，证明 (2) 不可能。此处对独立的 $a_j$ 在一个开盒中取平均，避免假定正谱有点态密度或逐点渐近。
