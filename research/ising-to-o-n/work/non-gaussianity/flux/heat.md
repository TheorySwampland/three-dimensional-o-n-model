# 沿观测强度的角速度分解

**研究推导，待复核。** 用[弱观测](probe.md)的 $Y,\sigma,p,J,S$，固定 $h=L$ 和 $0<c<\delta/(1+\delta)$。以下 $\mathbb E$ 包括外界；带 $\sigma$ 下标时给定它。把观测改写为
$$
      Z_s=sY+B_s,\qquad s\ge0,
$$
$B_s$ 为独立标准布朗运动。记 $m_s,C_s$ 为给定 $\sigma,Z_s$ 后 $Y$ 的条件均值和协方差。定义
$$
      R_s=Jm_s-C_sJZ_s,\qquad
      D_sF=\operatorname{Cov}(Y,F\mid\sigma,Z_s).
$$
对依赖 $\sigma,Y$、逐表平方可积的实测试，若导数存在且分部成立，则
$$
 \boxed{\begin{aligned}
   \mathbb E_\sigma[JY\cdot\nabla F]
       &=\mathbb E_\sigma[S F]
          =\int_0^\infty \mathbb E_\sigma[R_s\cdot D_sF]\,ds,\\
   \int_0^{L^{-1+c}}\mathbb E |R_s|^2 ds&\lesssim L^{1-\epsilon},\qquad
   \int_0^\infty\mathbb E|R_s|^2 ds\lesssim L\log(2L),
   \qquad \epsilon=\delta-c(1+\delta)>0.
 \end{aligned}}                                                      \tag{1}
$$
两份平方积分的比值不是这里的结论。后者只是上界。

确实，给定截至 $s$ 的观测路径时，$Y$ 相对 $p$ 的后验密度正比于
$\exp(Z_s\cdot Y-s|Y|^2/2)$。对 $Y$ 作旋转分部得
$$
       \mathbb E[S\mid\sigma,Z_s]=-(JZ_s)\cdot m_s.
$$
关于 $Z_s$ 求导，即得 $D_sS=R_s$。观测路径的鞅创新为 $dZ_s-m_s\,ds$，它的二次变差为 $I\,ds$。条件均值 $\mathbb E[F\mid\sigma,Z_s]$ 对此鞅的系数是 $D_sF$，由上述指数比值求导和 Itô 公式即得。因 $Z_s/s\to Y$，在无穷远恢复原测试，故两个条件鞅的协变差给第一行。可先取有界测试再用平方等距逼近。第二行第一项由[弱观测 (3)](probe.md#转动后的弱观测)对 $s=L^{-1+c}$ 和测试 $S$ 得出，第二项由[原记录的角得分](../nullcone/speed.md#角度得分)得到。

## 梯度的同一分解

若测试方差大，不宜直接把第一段的 $R_s$ 与 $D_sF$ 作 Cauchy。改对 $G=\nabla F$ 的每个坐标使用同一鞅。对任一 $s_0>0$，
$$
 \begin{aligned}
     \mathbb E_\sigma[JY\cdot G]
       &=\mathbb E_\sigma[Jm_{s_0}\cdot G]
          +\int_{s_0}^\infty\mathbb E_\sigma[(JC_s):K_s]\,ds,\\
         K_s&=\operatorname{Cov}(G,Y\mid\sigma,Z_s),\\
     \int_{s_0}^\infty\mathbb E_\sigma\|K_s\|_{\rm HS}^2 ds
       &\le \mathbb E_\sigma|G|^2 .
 \end{aligned}                                                       \tag{2}
$$
这里 $A:B$ 为逐元内积。第一个均值只付[任意低熵标签 (1)](probe.md)给出的
$\mathbb E|m_{s_0}|^2\lesssim L^2(s_0+L^{-1})^\delta$。

还可只保留真自旋信号的条件协方差。写 $Y=X+\xi$，$\xi$ 独立标准正态，$X$ 是裸信号。给定 $X,Z_s$，$Y$ 的均值为 $(X+Z_s)/(1+s)$，协方差为 $I/(1+s)$。故
$$
      C_s=\frac I{1+s}+\frac{A_s}{(1+s)^2},\qquad
        A_s=\operatorname{Cov}(X\mid\sigma,Z_s).
$$
对光滑紧支 $F$，
$$
 \boxed{\quad
       \mathbb E_\sigma[JY\cdot G]
            =\mathbb E_\sigma[Jm_{s_0}\cdot G]
                +\frac1{1+s_0}\int_{s_0}^\infty
                    \frac{\mathbb E_\sigma[(J A_s):K_s]}{1+s}\,ds .
       \quad}                                                       \tag{3}
$$
令 $H(s)=\mathbb E_\sigma[(JY-Jm_s)\cdot G]=\mathbb E_\sigma[J:K_s]$。由 (2)
$$
     -[(1+s)H(s)]'=\frac{\mathbb E_\sigma[(J A_s):K_s]}{1+s}.
$$
给定 $X,Z_s$ 后 $G,Y$ 的条件协方差是 Hessian 的条件均值除以 $1+s$，故与 $J$ 的内积为零。其余部分是给定 $Z_s$ 后两份均值的协方差，对 $X$ 的 Lipschitz 常数均为 $O_F((1+s)^{-1})$。固定 $L$ 时 $X$ 有界，故 $(1+s)H(s)\to0$。积分即得 (3)。

公式 (3) 把第一段换成对梯度的估计，且只余真实信号的协方差。为量化后面能作的截断，换参 $u=s/(1+s)$。在给定 $\sigma$ 后，$X$ 的当前观测等价于 $\sqrt u\, X$ 加独立标准高斯。因此再对 $X$ 的条件均值用鞅等距，
$$
       \int_0^\infty\frac{\mathbb E_\sigma\|A_s\|_{\rm HS}^2}{(1+s)^2}\,ds
                    =\mathbb E_\sigma|\mathbb E[X\mid Y,\sigma]
                                              -\mathbb E[X\mid\sigma]|^2 .
$$
单用 (2) 的梯度控制作 Cauchy，一般还要付右边的整份信号。在[双报告](extra.md)上可以只把中间信噪比所需的协方差留作条件。
