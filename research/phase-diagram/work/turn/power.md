# 全分量活动场撤去的幂次估计

研究证明候选，待复核。在[三维两块作用](sprinkle.md)中，$\gamma$ 有固定正底，$\kappa\ge0$，其余参数在所列紧范围。记 $M(t)$ 为正活动场的体磁化，$m=M(0+)$，$\delta=\gamma-\kappa+u$。对每个固定 $2\le N<\infty$、$0<t\le1/2$，
$$
 \boxed{\quad
    0\le M(t)-m\le\sqrt{M(t)(M(t)-m)}
       \le C t^{1/56}
          +\begin{cases}
                 0,&H=0,\\
                 C(t/\delta^3)^{1/21},&\delta>0 .
            \end{cases}
       \quad}                                                       \tag{1}
$$
在两种情况都成立时取第一行。第一行包括各向同性端点，第二行允许任意有界被动场。对各向同性自身已有[更强的估计](../anisotropy/oblique.md)，这里获得经过任意易面模型的一致性。没有使用两组键或两种强度对磁化的单调性。

## 一段上的磁化增量

在 $s\le t\le 2s$ 先用[斜轴记录](diagonal.md)的有限图、$p,b,a,v$ 和 $M_s$。记
$$
      D=M_{2s}-M_s,\qquad M_\tau=\mu_\tau X_i .
$$
$t\partial_t M_t\le M_t$ 由纵横比较和空轴行和，故 $M_t$ 在该段不超过 $2M_s$。

引文 (4) 的 $M^{-8}$ 可以改成 $M^{-7}$。确实异常事件 $\mathcal B$ 上第一项至多 $b_i^-$，而
$$
  E[b_i^-\mathbf1_{\mathcal B}]
     \le C M\Pr(\mathcal B)+ C\sqrt{v\Pr(\mathcal B)}+a
                       \le C v M^{-7}
$$
由该文 (2)，在这里 $M=M_t$。其余项原有估计足够。

还可保留纵向方差的积分。按 $X_\Sigma=\sum_i X_i$ 和 $\bar M_t=E_S\mu_S X_\Sigma/V$，有
$$
     \int_s^{2s} E_S\operatorname{Var}_{\mu_S}(X_\Sigma)\,\frac{dt}V
                =\bar M_{2s}-\bar M_s\le D+C b
$$
由[撤去场的随机部分 (1)](sprinkle.md#对固定测试的误差)。于是对引文 (1) 中 $l=2s$ 的左边，用
$$
      C\sqrt{v M_s^{-7}(D+b)}+C b/M_s
$$
作上界。具体地，对两种改图读数的导数组合在场、选点和自旋上合用一次 Cauchy，第一因子平方至多 $C v M_s^{-7}\int_s^{2s}dt/t$，第二因子平方就是上述纵向方差积分。最后用原来的分部误差。

令 $P_2(t)=\mu_t(|P_i|^2)$。对斜轴，左边等于
$$
      \left|\,\tfrac14[P_2(2s)-P_2(s)]
                     -\int_s^{2s}\frac{A(t)}{2M_t}\partial_t M_t\,dt\right|
$$
其中绝对值按整个括号取，由 $Y$ 反号即得。积分至少为 $M_s^3 D/2$。当 $H=0$ 且 $\kappa$ 有正底，对每根被动轴也用刚得到的上界，$c=0$，由 $|P_i|^2=1-\sum_j(Q_i^{(j)})^2$ 控制第一项。$N=2$ 时第一项恒零。当 $\delta>0$ 时还可直接使用[被动测试方差](../track/cost.md)给出的
$$
          |P_2(2s)-P_2(s)|
                            \le C\delta^{-1/2}s^{1/6}\sqrt D .
$$
这是对协方差用 Cauchy 后积分，不需要符号。

合并得
$$
     M_s^3 D\le C\sqrt{v M_s^{-7}(D+b)}+C b/M_s+
                      C L s^{1/6}\sqrt D ,
$$
若 $H=0$ 且 $\kappa\ge\gamma/2$ 或 $N=2$，取 $L=0$。其余允许的情形取 $L=\delta^{-1/2}$。$D\le b$ 时直接保留这一界。$D>b$ 时按右边最大项求解。两种情形都有
$$
              D\le C\big(v M_s^{-13}+L^2 s^{1/3}M_s^{-6}\big).         \tag{2}
$$
$s$ 有正底时放大常数即可。这里和以下所有 $C$ 与周期边长无关。

## 两个极限

先固定 $s$ 取体极限，用[正场的周期极限](../track/array.md#证明)，此时 $v\le C s^{1/4}$ 在极限成立。(2) 右边第一项支配时
$$
         M(2s)^{13}\,[M(2s)-M(s)]\le C s^{1/4},
$$
第二项支配时将 $13$ 换为 $6$ 且右边换为 $C L^2 s^{1/3}$。对于 $0\le y\le x$ 及 $j\ge1$，有 $(xy)^{(j+1)/2}\le x^j y$。故
$$
        \sqrt{M(2s)[M(2s)-M(s)]}
                  \le C \left(s^{1/56}+(L^2 s^{1/3})^{1/7}\right).
$$
$H=0$ 且 $\kappa<\gamma/2$ 时 $L$ 有固定上界，第二项可吸收。最后分别按 $s=t/2,t/4,\ldots$ 求和。由
$M(2s)^2-M(s)^2\le 2M(2s)[M(2s)-M(s)]$，求平方后再求和即给 (1)。这里先得到正场各档的体极限，再将场送到零，未使用有限图的零场导数。
