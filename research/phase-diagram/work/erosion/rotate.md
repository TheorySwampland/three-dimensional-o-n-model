# 用整体旋转测试冻结振幅后的热响应

研究推导，待复核。在任意有限无场铁磁 XY 图上用[一轴平方](shuttle.md#两份标量配分)的 $s_i=X_i^2$，律为 $\mu$。本文的参数方向 $q=(q_e)$ 允许按任意无向点对添加普通各向同性键，记 $\partial_q$ 为相应方向导数。对没有键的位置只在零处向右求导。记
$$
 \begin{aligned}
  f_{ij}(s)&=\mathbb E[X_iX_j\mid s],&
  D_{ij}(s)&=f_{ij}(s)f_{ij}(1-s),\\
  C_q&=\sum_{ij}q_{ij}(X_iX_j+Y_iY_j),&
  g_q(s)&=\mathbb E[C_q\mid s]
      =\sum_{ij}q_{ij}(f_{ij}(s)+f_{ij}(1-s)).
 \end{aligned}
$$
点对和只取一次，$D$ 矩阵另含对角 $D_{ii}=s_i(1-s_i)$。写 $H(q,q')=\operatorname{Cov}(C_q,C_{q'})$。冻结振幅时两色分别为条件 Ising，所以对非负 $q$，
$$
    \partial_q f_{ij}\ge0,\qquad
    \partial_q D_{ij}\ge0,\qquad
    \partial_q D_{ii}=0 .
$$
但 $\operatorname{Cov}_\mu(g_q,g_{q'})$ 可以为负，见[串接四边形](../xy/diamond.md)。下面用旋转产生的一类测试替代直接取 $g_{q'}$。

## 微分测试

置
$$
    L F=\sum_i(1-2s_i)\partial_i F
                    +2\sum_{i,j}D_{ij}(s)\partial_i\partial_j F .
$$
对闭立方体上的任意二阶连续可微实函数 $F$，
$$
  \boxed{\qquad
       \operatorname{Cov}_\mu(g_q,-L F)
                =4\sum_{i<j}\mu[(\partial_q D_{ij})\partial_i\partial_j F].
       \qquad}                                                     \tag{1}
$$
因此若 $F$ 所有异坐标混合二阶偏导非负，则 $-L F$ 与所有非负 $q$ 的振幅热响应同号。该式同时允许支撑相距任意远的点对。

证明令 $R=\sum_i\partial_{\theta_i}$。有 $R s_i=-2X_iY_i$，$R^2s_i=2(1-2s_i)$。给定 $s$ 后两套条件符号独立，故 $D_{ij}=\mathbb E[X_iY_iX_jY_j\mid s]$，从而 $L F=\tfrac12\mathbb E[R^2 F\mid s]$。整体转角不改变 Gibbs 权，给出
$$
     \mu[L F]=0,\qquad
     \mu[F_1(-L F_2)]=2\mu\sum_{ij}D_{ij}\partial_i F_1\partial_j F_2 .
$$
对第一个等式取 $\partial_q$ 即得 (1)。微分时条件符号总共只有有限种，涉及参数的导数在振幅上有界。

## 一个带权上界

对非负数列 $v_i$，记 $U=\sum_i v_i(s_i-1/2)$，$T=\sum_i v_i X_iY_i$。取 $F=U^2$，则 $-L F=4(U^2-\mathbb E[T^2\mid s])$。故
$$
       \sum_{i,j} v_i v_j\,\mu[\partial_q D_{ij}]
         =\operatorname{Cov}_\mu(g_q,U^2-\mathbb E[T^2\mid s]).
                                                                    \tag{2}
$$
利用条件期望投影并只对第二项作条件化，得到
$$
 \begin{aligned}
  \left|\sum_{i,j} v_i v_j\,\mu[\partial_q D_{ij}]\right|
  &\le \sqrt{\operatorname{Var}_\mu(g_q)\,\mathbb E[(U^2-T^2)^2]}\\
  &\le \tfrac1{4\sqrt2}
         \sqrt{H(q,q)\,\mathbb E|\textstyle\sum_i v_i z_i^2|^4}.
 \end{aligned}                                                       \tag{3}
$$
最后一步用 $U+\mathrm iT=\tfrac12\sum_i v_i z_i^2$ 及共同旋转不变。也能把 $\operatorname{Var}_\mu(g_q)$ 换成恰好扣去一部分冻结响应的
$$
             H(q,q)-2\sum_{ij}q_{ij}\mu[\partial_q f_{ij}],
$$
由全协方差公式。这里仍按无向点对计一次。

(2) 左边为非负 $q$ 时也等于
$$
         2\sum_{ij}v_i v_j\,\mu[f_{ij}(1-s)\partial_q f_{ij}(s)]
$$
其中取全部有序对。故它只控制第一色响应再乘上互补振幅的第二色二点。这个乘积确实有自然尺度，因为 $8\mu[D_{ij}]=\langle\cos(2\theta_i-2\theta_j)\rangle$。还不知道能否用改变 $F$ 的方法，在全格齐次升温下保留单色二点的量级。
