# 单份固定端柱中的角响应与磁化增量

采用[双角实验](lock.md)的标准柱，以下固定两端实际角均为零，不引入随机端标，也不给振幅。设左、右端角可独立变为 $a,b$，所有导数在 $a=b=0$ 取值。$u,v$ 为两端相邻内层的场强表。记 $s_i=(s_i^1,s_i^2)$，
$$
       F=\sum_i u_i s_i^2,\qquad G=\sum_i v_i s_i^2 ,
       \qquad \partial_\theta=\partial_a+\partial_b .
$$
这里 $s_i^2$ 表第二个实坐标。$F,G$ 是两端角的得分，均值为零，$\mathbb E FG=T$ 为固定端曲率。以下有限图等式不预设任何临界估计，幂次后果保留[曲率纪录](lock.md)的全格距假设。研究推导，待复核。

## 真实角场的预测

$Y$ 为给定自旋后的独立单点报告，各通道不显含端角，允许无报告。对任意有界端角无关读数 $h$，
$$
  \partial_a\mathbb E_{a,b}[h\mid Y]
      =\operatorname{Cov}(h,F\mid Y),\qquad
  \partial_b\mathbb E_{a,b}[h\mid Y]
      =\operatorname{Cov}(h,G\mid Y).                               \tag{1}
$$
按真实权求导，固定分母消去。$\widehat F=\mathbb E[F\mid Y]$ 与 $\widehat G=\mathbb E[G\mid Y]$ 则是边缘报告对两角的得分。记 $I_\theta(Y)=\mathbb E(\widehat F+\widehat G)^2$，它是共同转角的 Fisher 信息。由协方差分解，
$$
 \mathbb E\operatorname{Cov}(F,G\mid Y)
    =T-\tfrac14 I_\theta(Y)
                      +\tfrac14\mathbb E(\widehat F-\widehat G)^2 .   \tag{2}
$$
特别地，给定一张真中面 $J$，其位置正好距两端相等，则两侧条件独立，且两侧条件期望由反射完全相同，所以
$$
      \boxed{\quad
       I_\theta(J)=4T,\qquad
       \|\mathbb E[F\mid J]\|_2^2=T .
      \quad}                                                        \tag{3}
$$
对任何由 $J$ 降级的报告，两条件期望仍相等。对中段内的整张分隔表，条件协方差为零，故其共同转角 Fisher 至少是 $4T$。

## 一道消边切口

取任一完整横向割边表，$M_e=\sqrt\beta(s_i+s_j)$ 对应割边 $e=(i,j)$。另取独立标准 Brownian 路径，读 $Z_l=lM+N_l$，$0\le l\le1$。记 $m_e(l)=\mathbb E[M_e\mid Y,Z_l]$，导数保持报告数值不变。在 $l=1$ 时，[精确消边](../risk/cut.md)使 $F$ 与 $G$ 在给定 $Y,Z_1$ 后条件独立。于是
$$
 \boxed{\quad
 \begin{aligned}
 \int_0^1\sum_e \mathbb E[\partial_a m_e(l)\cdot\partial_b m_e(l)]\,dl
    &= T-\tfrac14 I_\theta(Y)
                      +\tfrac14\mathbb E(\widehat F-\widehat G)^2 ,\\
 \int_0^1\sum_e \mathbb E|\partial_\theta m_e(l)|^2\,dl
    &= I_\theta(Y,Z_1)- I_\theta(Y)
                      \ \ge\ 4T-I_\theta(Y) .
 \end{aligned}
 \quad}                                                             \tag{4}
$$
事实上沿 $l$ 对 $F,G$ 的两个条件预测是鞅，其共同驱动为 $dZ_l-m(l)\,dl$，系数由 (1) 分别是两端角对 $m(l)$ 的导数。第一个等式是鞅乘积公式，第二个是和的等距式，末步由 (2)。故即使没有原有报告，第一行也精确等于 $T$。无需在给定报告后声称每个单点的响应有同号。

## 整片弱报告

取距两端至少 $cR$ 的任意点集 $D$，同时读
$$
            Y_t(i)=t\,s_i/\sqrt{X_R}+W_t(i),\quad i\in D .
$$
在无界纪录下，取 $t_*=T^\gamma$、$0<6\gamma<\delta$。用[旋转匹配界](rotation.md)及[幂增长精度](lock.md#一精度可以增长)，有 $I_\theta(Y_{t_*})\le C T^{1-\delta+6\gamma}$，这里两端一直固定为零，故没有 $\rho$ 参数。对任意 $0\le t\le t_*$，同样的鞅公式给
$$
 \boxed{\quad
 \frac1{X_R}\int_0^t\sum_{i\in D}
       \mathbb E|\partial_\theta\mathbb E[s_i\mid Y_w]|^2\,dw
                      = I_\theta(Y_t)\le C T^{1-\delta+6\gamma}.
 \quad}                                                             \tag{5}
$$
将它与 (4) 比较，任意一张内部割面的两端角响应内积在追加精度时都至少积出 $T-o(T)$，而整片弱报告下共同方向的平方积分仍是 $o(T)$。同样，(2) 说明给出整片弱报告后，两端角得分的剩余协方差在平均中仍至少为 $T-o(T)$。这些结论含 $\Delta=3/4$。

## 中面可见的非线性量

令 $H_T=T^{-1/2}\mathbb E[F\mid J]$。由 (3)，它均值为零、二阶矩为一。若只在中面读上述报告 $Y_t^J$，
$$
            \|\mathbb E[H_T\mid Y_t^J]\|_2^2
                   = I_\theta(Y_t^J)/(4T)
                   \le C T^{-\delta+6\gamma}.                      \tag{6}
$$
更一般地，若 $Y_t$ 支在左半柱（包括中面），则
$\mathbb E[H_T\mid Y_t]=T^{-1/2}\widehat G$，因给定中面以后右端与全部报告独立。若支在右半柱，则换成 $\widehat F$。因此 (5) 只控制两预测之和，不能在这种不对称的观测中直接推出 (6)。

这些式子把额外问题留给一个固定端、单份样本中的估计。例如，若对任一固定正比例的中段 $D$ 及某个允许的 $t\le t_*$，能使任一张切口在 (4) 第一行的有号积分至多 $(1-c)T$，$c>0$ 固定，即排除无界纪录。未从弱剂量的 (5) 取得该反向比较。
