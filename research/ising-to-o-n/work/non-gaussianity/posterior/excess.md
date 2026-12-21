# 预测差要求高斯观测密度在弱场下有正曲率

取[整盒熵定理](entropy.md)的三维临界 XY 自由态、半径列及其高斯极限假设，即要求
$$
       X_s/X_R\le C_0(s/R)^{3/2}\quad (1\le s\le R)
$$
和沿本列所有归一磁场极限为高斯。采用[厚壳读数](shell.md)的固定正时间非负光滑窗 $U=Z_R(w)$、过去的条件期望 $P$，令 $L$ 为到全部过去自旋及其共轭的复闭线性包的投影。要求同一列上
$$
            \liminf_R \|(P-L)U\|_2>0.                                \tag{1}
$$
另设 $X_R\le R^{p+o(1)}$，$3/2\le p<2$。若假设所有临界子列均高斯，[行列式推论](../../large-charge/conedrop.md)给 $p=5/3$。没有纯接触协方差子列时，[远端传递](../../large-charge/outerleg.md)给 $p=3/2$，且[上纪录的预测秩](../spectrum/rank.md)给出同时满足所需前提的列。

## 弱场上的检验

取任意固定 $\delta>0$，$M$ 充分大，令
$$
 D=\{-\delta R\le x_1\le0,\ |x'|_\infty\le M R\},\quad S=(s_x)_{x\in D},
 \qquad Y_t=\sqrt t\,S+Z ,
$$
$Z$ 为独立标准实高斯，$t$ 是**原始**自旋每实分量的精度。记
$$
 \begin{gathered}
     C_t(y)=\operatorname{Cov}(S\mid Y_t=y),\\
     K_R(t)=\inf\{k\ge0:\Pr(t\|C_t(Y_t)\|_{\rm op}>k)\le R^{-5}\}.
 \end{gathered}
$$
这里取真实报告律下的分位数，没有取全部可能外场的上确界。存在 $T_R\to\infty$，$T_R\le\log R$，使每列 $0<b=b_R\le1$、$bR/\log R\to\infty$ 均有
$$
 \boxed{\quad
        \int_{T_R/X_R}^{b} K_R(t)\,\frac{dt}{t}
                       \ge 2\log\frac{b R}{\log R}-C .
       \quad}                                                       \tag{2}
$$
若取高斯自旋先验，则 $tC_t\le I$ 恒成立。真实自旋的弱场区间已经必须有超出这一上限的响应。具体地，取 $b=1/\log^2 R$，存在确定的 $t_R\le b$，$t_R X_R\to\infty$，使
$$
 \boxed{\quad
 \Pr\!\left\{
 \begin{aligned}
    t_R\|C_{t_R}(Y_{t_R})\|_{\rm op}&\ge 2/p-o(1),\\
    \|\sqrt{t_R}\,Y_{t_R}\|_\infty
                      &\le C_1\sqrt{t_R\log R}
 \end{aligned}
 \right\}\ge \tfrac12 R^{-5}.
 \quad}                                                             \tag{3}
$$
若要场强按幂趋零，可取 $b=R^{-\alpha}$，$0<\alpha<2-p$，右侧阈值 $2/p$ 相应换成 $2(1-\alpha)/(p-\alpha)>1$。概率界中的 $o(1)$ 是确定数列。

给定 $Y_t=y$ 的自旋律等于在原无限态加有限支实场 $\sqrt t\,y$，因为 $\|S\|^2=|D|$ 固定。若 $p_t(y)$ 为报告密度，直接微分高斯平移混合得到
$$
                       \nabla^2\log p_t(y)=t C_t(y)-I .              \tag{4}
$$
故 (3) 是对数密度有一致正曲率的必要条件。特别是 $p=3/2$ 时最大特征值至少为 $1/3-o(1)$。该方向允许根据观测选择。相应的 $C_t$ 单位特征向量 $v$ 还满足 $\|v\|_\infty\le C\sqrt{t}$，因为每个坐标条件方差至多一且 $C_t\succeq\|C_t\|_{\rm op}vv^{\mathsf T}$。

## 两个精度的方差

按[后验预测 (6)](prediction.md)，对每个固定 $T$，
$$
        \|\mathbb E[U\mid Y_{T/X_R}]\|_2^2
                                  \le \|LU\|_2^2+o(1).
$$
故由 (1) 可取 $c>0$ 和充分慢的 $T_R\to\infty$ 使
$$
       \|PU-\mathbb E[PU\mid Y_{a}]\|_2\ge 2c,
                         \qquad a=T_R/X_R .
$$
这里 $Y_a$ 只读过去和独立噪声，所以两种条件预测相同。先按 $c,\delta$ 选取[厚壳读数](shell.md)允许的 $M$，再对这个固定的 $M$ 进行对角抽取。$c$ 可以只按 (1) 选取。由增长前提 $X_R\gtrsim R^{3/2}$，所以 $a<b$。

用[厚壳估计 (1)](shell.md)取 $V$，使 $|V|\le B$ 且 $\|V-PU\|_2\le c$。同一个 $V$ 在整个 $[a,b]$ 上固定。记
$$
         q(t)=\mathbb E\,\operatorname{Var}(V\mid Y_t).
$$
复方差按实虚两项求和。投影余项为压缩，故
$$
             q(a)\ge c^2,\qquad
             q(b)\le C\left(\frac{\log R}{bR}\right)^2 .              \tag{5}
$$

## 用高分位数控制衰减

与[梯度场滤波](../../periodic-threshold/filter.md#滤波恒等式)同样，对 $tS+W_t$ 作条件均值鞅。写 $v_t$ 为 $V$ 实、虚两分量对 $S$ 的条件协方差矩阵，得
$$
 \begin{aligned}
        -q'(t)&=\mathbb E\|v_t\|_{\rm HS}^2 ,\\
        \|v_t\|_{\rm HS}^2
             &\le\|C_t(Y_t)\|_{\rm op}
                              \operatorname{Var}(V\mid Y_t).
 \end{aligned}
$$
因 $\|C_t\|_{\rm op}\le |D|$，超出分位数的部分至多支付 $B^2 |D| R^{-5}\le C R^{-2}$。故
$$
                -q'(t)\le t^{-1} K_R(t) q(t)+C R^{-2}.
$$
分位数是可测函数，例如对非负有理阈值取下确界即可。积分得
$$
      q(b)+C b R^{-2}
         \ge q(a)\exp\!\left(-\int_a^b K_R(t)\,\frac{dt}{t}\right).
$$
用 (5) 即得 (2)。当 $b=1/\log^2 R$，积分的对数区间长度至多 $(p+o(1))\log R$，故可选 $t_R$ 使 $K_R(t_R)\ge 2/p-o(1)$。把阈值再下降一个趋零正量，超越它的概率大于 $R^{-5}$。按真实报告的构造，同时所有场坐标绝对值至多 $t_R+C\sqrt{t_R\log R}$ 的例外概率为 $o(R^{-5})$，这证明 (3)。多项式版本同理。

因而若能在所选弱场区间把 (2) 左侧的平均控制在 $2/p$ 以下，或把相应的 (3) 排除，就能否定这些半径上的高斯预测情形。目前尚无此种分位数上界。这里也没有把小概率的正曲率解释为典型报告下出现的不稳定性。
