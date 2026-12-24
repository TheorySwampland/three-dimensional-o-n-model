# 磁旋转下两套开边的单向跳跃

**研究推导，待复核。** 本页将[条件振幅的旋转](../skew/flow.md)改成给定两实轴的绝对值和两套 Fortuin–Kasteleyn 开边。有限图上任意固定整数 $N\ge2$，零场、单位球面、非负有限边强 $J_{ij}$。无须振幅的格条件。给定其余轴的全部真实自旋也成立。

## 结论

取 $X_i=\sqrt2 s_i^1,\ Y_i=\sqrt2 s_i^2$，记
$$
  x_i=|X_i|=r_i\sin\theta_i,\qquad y_i=|Y_i|=r_i\cos\theta_i,\qquad
                        0<\theta_i<\pi/2 .
$$
$r_i$ 固定，几乎处处非零。各轴的符号分别记为 $\sigma_i,\tau_i$。按[两轴的独立符号](sign.md#两轴的独立符号)取开边表 $E_X,E_Y$，将 $\theta,E_X,E_Y$ 及其余真实坐标的联合律记为 $\mu$。记 $C_i,D_i$ 为两轴上含 $i$ 的开块。对任意两份非负格点窗 $f,g$ 写
$$
 u_C(f)=\sum_{i\in C} f_i x_i,\qquad v_D(g)=\sum_{i\in D}g_i y_i,
 \qquad
 J=\sum_C u_C(f)u_C(g)-\sum_D v_D(f)v_D(g).
$$
若与边强同时出现，$J$ 总用无下标的记号。

存在由此状态出发的 Markov 过程 $Z_t$，其中 $E_X$ 只加边，$E_Y$ 只删边。位置连续，跳跃之间
$$
  \boxed{\quad
     \dot\theta_i=u_{C_i}(f)v_{D_i}(g)=:b_i,\qquad
     \frac{d}{dt}\frac{X_i^2}2=x_i y_i u_{C_i}(f)v_{D_i}(g).
       \quad}                                                        \tag{1}
$$
因而 $x_i$ 及 $J$ 不减，$y_i$ 不增。令反向过程交换两色及 $f,g$，以 $\bar{\mathbb E}$ 表其期望。原律启动的过程在时刻 $t\ge0$ 的密度为
$$
        L_t(z)=\bar{\mathbb E}_z
                  \exp\left(\int_0^t J(Z_s)\,ds\right)
                     \le \exp(tJ(z)).
                                                                    \tag{2}
$$

## 跳率

忽略边强为零的边。闭的 $X$ 边 $e=ij$，记 $h_e=1$ 若两端已在同块，否则 $h_e=1/2$。以 $C^+$ 表加上该边以后的状态，$b_i^+=u_{C_i^+}(f)v_{D_i}(g)$。该边的开放率为
$$
             J_{ij}h_e(y_i x_j b_i^++x_i y_j b_j^+).
                                                                    \tag{3}
$$
开的 $Y$ 边 $e=ij$ 的关闭率为
$$
            \frac{J_{ij}(x_i y_j b_i+y_i x_j b_j)}
                              {\exp(J_{ij}y_i y_j)-1}.
                                                                    \tag{4}
$$
余下跳率全为零。这里 $b_i$ 在 (4) 中按**跳前**读，在 (3) 中须按**跳后**读。

确实，给定真实自旋，$X$ 边的条件开放概率是 $\mathbf1_{\{\sigma_i=\sigma_j\}}p_e$，$p_e=1-\exp(-J_{ij}x_i x_j)$，$Y$ 边类似，两套给定自旋后各边独立。记 $\mathcal R X_i=Y_i,\ \mathcal R Y_i=-X_i$ 为整图共同转角导数，$H=X(f)Y(g)$。对状态测试 $F$，先平均这些条件开边得 $\tilde F$。共同转角不改自旋律，故
$$
             \mathbb E H\mathcal R\tilde F
        =\mathbb E (X(f)X(g)-Y(f)Y(g))\tilde F
        =\int J F\,d\mu .                                           \tag{5}
$$
先取支在开角域内部的光滑测试。$\mathcal R\theta_i=\sigma_i\tau_i$，给定状态后每块符号独立等概，故 $\mathbb E[H\mathcal R\theta_i\mid Z]=b_i$。

当导数落在 $X$ 边的概率上时，取出闭边权，剩下
$$
   J_{ij}\mathbf1_{\{\sigma_i=\sigma_j\}} H
          (y_i x_j\sigma_i\tau_i+x_i y_j\sigma_j\tau_j)
                        (F_{\rm open}-F_{\rm closed}).
$$
在闭边状态下条件平均，指示的均值恰为 $h_e$，指示成立以后剩余符号的律与强制加边相同。这就给出 (3)。对于 $Y$ 边，导数带负号，取出开边权，剩下的概率比是 $(1-p_e)/p_e$，$p_e$ 改用 $y$，两端已经同号。这给出 (4)。若 $A$ 表上述漂移加跳跃的生成元，(5) 就是
$$
                              \int AF\,d\mu=\int JF\,d\mu .
                                                                    \tag{6}
$$

## 过程与反向路径

先沿每个固定边态的光滑常微分方程运行，按积分跳率取第一次跳。跳数至多为边数的两倍。不会在跳跃前离开开角域。确实 $\theta_i$ 不减，若 $i$ 是 $Y$ 的孤立点，$b_i\le C y_i$，不能在有限时间碰到 $\pi/2$。若有一条 $Y$ 开边从 $i$ 出发，则 (4) 至少为
$$
                       c\, b_i\tan\theta_i .
$$
其中 $c>0$ 允许依赖有限图。若接触 $\pi/2$ 则此率时间积分发散，必先有跳跃。反向过程同理。


固定其余坐标，$\rho$ 表 $\mu$ 在各边态上的角密度。在开角域内严格正且光滑。对一条 $X$ 边，开闭两个密度的比为 $h_e(\exp(J_{ij}x_i x_j)-1)$，因为两个独立块合并时少一份符号自由度。于是 (3) 与交换颜色及 $f,g$ 后的 (4) 满足
$$
                  \rho(z)q(z,z')=\rho(z')\bar q(z',z).
$$
另一色同样。用 $\gamma,\bar\gamma$ 表两种总跳率，由 (6) 在内部逐点成立
$$
        -\rho^{-1}\operatorname{div}(\rho b)
                     +\bar\gamma-\gamma=J .
$$
因此在两个跳跃之间，把用 $\mu$ 起步的路径权换成其末端的 $\mu$ 乘反向不跳权，须乘
$\exp\int J$。这是沿流作换元，角密度和 Jacobian 的比给第一项，正反不跳概率之比给后两项。跳跃处用密度乘跳率的等式，再按有限个跳时积分，得整条路径的同一换元。正反两边几乎处处都在开角域内，故也可先限路径在紧内域、再穷尽。这就证明 (2)。

## 密度及能量

精确的反向公式也给
$$
           \int L_t^{-1}\,d\mu
                \le \int e^{-2tJ}\,d\mu .                          \tag{7}
$$
确实按 Jensen 左边至多是反向原律启动时 $\exp(-\int J)$ 的均值。把反向过程改成正向后，额外权恰是第二个 $\exp(-\int J)$，所以该上界为正向原律启动时 $\mathbb E_\mu \exp(-2\int J)$。沿正向 $J$ 不减，即得。

若两份磁窗的单轴方差有共同常数上界，则取 $T>0$ 充分小，在 $0\le t\le T$ 上有
$$
          \int (L_t^4+L_t^{-1})\,d\mu\lesssim1 .
$$
这里是在零场原图上平均。确实 $J=\mathbb E[X(f)X(g)-Y(f)Y(g)\mid Z]$，用 Jensen、二次乘积的算术平均界和磁窗的次高斯界。条件固定其余轴时，只要相应的条件平方指数有界也可使用。

另有一份只计合并的恒等式。取 $f=g$，令 $U=\sum_C u_C(f)^2,\ V=\sum_D v_D(f)^2$。有
$$
 \boxed{\quad
 \begin{aligned}
   &2\mathbb E_\mu\sum_i f_i y_i u_{C_i}(f)^2 v_{D_i}(f)
     +2\mathbb E_\mu\sum_{\substack{ij\text{ 闭于 }X\\ C_i\ne C_j}}
             q_{ij}^{+}u_{C_i}(f)u_{C_j}(f)
                    =\tfrac12\mathbb E_\mu(U-V)^2 .
 \end{aligned} \quad}                                               \tag{8}
$$
$q_{ij}^+$ 是 (3)，每条无向边计一次。用 (6) 作用于 $U$，跳差与漂移分别给两项，右边按交换两色化简。此处 (6) 可直接从 (5) 取得。先平均开边的 $U$ 是角连续且分片光滑的函数，某坐标过零时接到该坐标的同色边开放概率同时消失，给定图上导数有界，故能沿真实整圈分部。等价地在角域边界分部，若 $x_i=0$ 则 $i$ 有同色开边时密度为零，无开边时 $b_i=0$，$y_i=0$ 同理。两色互换给只计分裂的反向版本。
