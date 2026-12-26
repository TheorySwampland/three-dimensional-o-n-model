# 最佳线性预测的精确常数与严格亏损

三维最近邻自由 XY 取 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。取逐点报告 $Y_i(\lambda)=\sqrt\lambda\,s_i+W_i$，$W_i$ 为独立二维标准高斯。记 $v(\lambda)$ 和 $v_{\rm lin}(\lambda)$ 分别为用全格报告预测原点两分量磁化的真实预测及最佳线性预测的平方均值。以 $G$ 表点积二点，$X_L=\sum_{Q_L}G$，$b_L^2=X_L/L^3$。置 $p=3-2\Delta$，$\alpha=3/p$。$3/2<p<2$ 由[严格端点](../endpoint/strict.md)得到。以下为研究推导，待复核。

## 一次项的系数

记
$$
        c_p=\frac{2^{p-1}\pi^{3/2}\Gamma(p/2)}
               {\Gamma((3-p)/2)\displaystyle\int_{[-1,1]^3}|x|^{p-3}\,dx},
             \qquad
        P_{\rm G}=\frac{c_p^\alpha}{6\pi\sin(\pi(2-\alpha))}.
$$
不要求柱曲率界，所有 $t>0$ 都有
$$
  \boxed{\begin{aligned}
       \lim_{L\to\infty} b_L^{-2}v_{\rm lin}(t/X_L)
                           &=2\alpha P_{\rm G} t^{\alpha-1},\\
       \liminf_{L\to\infty} b_L^{-2}v(t/X_L)
                           &\ge(2\alpha P_{\rm G}+\delta)t^{\alpha-1}
   \end{aligned}}                                                   \tag{1}
$$
其中 $\delta>0$ 与 $t$ 无关。若再设标准柱曲率一致有界，按[有噪观测的熵率](density.md)有
$$
         P>P_{\rm G},\qquad
          \lim_{\lambda\downarrow0}
                 \frac{v(\lambda)-v_{\rm lin}(\lambda)}{v(\lambda)}
                                         =1-\frac{P_{\rm G}}P>0.    \tag{2}
$$
这是非线性部分相对**预测到的方差**的贡献，未将整个单点方差用来作分母。

## 频谱

记 $U(k)=\widehat G(k)/2$，Fourier 变换用相位 $e^{-\mathrm i k\cdot x}$，积分用 $dk/(2\pi)^3$。由[反射频率比较](../../infrared/scale.md#频率比较)有
$$
              \frac{U(\xi/L)}{X_L}\longrightarrow c_p|\xi|^{-p}
                                                \quad\text{几乎处处}.
                                                                    \tag{3}
$$
说明取极限。测度 $X_L^{-1}\sum_x G(x)\delta_{x/L}$ 在缓增分布意义下收敛到 $|x|^{p-3}dx/\int_{Q_1}|x|^{p-3}\,dx$，由磁二点收敛、轴向正规变化及立方形截断得到。无穷远按 $X_{M L}/X_L\lesssim M^2$ 控制。故左侧在分布意义下收敛，右侧的常数由 $|x|^{p-3}$ 写成高斯的 Gamma 积分再作 Fourier 变换得到。又由反射正性，$U$ 对每个 $|k_i|$ 在 $[0,\pi]$ 内不增，高温侧的逐坐标单调性在谱测度极限中保持。选取此单调版本。在不碰坐标面的各点用两侧小盒平均夹住，右端连续，得 (3)。

在 $\xi\in[-\pi L,\pi L]^3$ 内，取 $3/2<p'<p$，上式左边被
$$
             C|\xi|^{-2}\ \ (|\xi|\le1),\qquad
             C|\xi|^{-p'}\ \ (|\xi|>1)
$$
控制。前者用滑动红外界，后者用 $X_r/X_L\lesssim(r/L)^{p'}$。故 $x^2/(1+x)$ 作用于 $t U(\xi/L)/X_L$ 后有固定 $t$ 下的可积上界。

## 投影与额外增益

按平移不变性，两色的二点矩阵分别为乘子 $U$，异色正交。原点第一色到报告的线性协方差乘子为 $\sqrt\lambda\,U$，而本色整份报告的协方差乘子为 $1+\lambda U$。给定所有报告的线性闭包，最佳系数因此为 $\sqrt\lambda\,U/(1+\lambda U)$。它在权 $1+\lambda U$ 下平方可积，可由三角多项式逼近。于是
$$
            \lambda v_{\rm lin}(\lambda)=
                2\int_{[-\pi,\pi]^3}
                      \frac{(\lambda U(k))^2}{1+\lambda U(k)}
                                            \frac{dk}{(2\pi)^3}.
$$
取 $\lambda=t/X_L$，变元 $\xi=L k$，用 (3) 和支配收敛，
$$
       \lim_{L\to\infty} L^3\lambda v_{\rm lin}(\lambda)
        =\frac{(t c_p)^\alpha}{p\pi^2}
                  \int_0^\infty\frac{x^{1-\alpha}}{1+x}\,dx
        =2\alpha P_{\rm G}t^\alpha .
$$
这是 (1) 第一式。若真实磁场恰为同一二点的高斯过程，线性投影就是条件期望，故 $P_{\rm G}$ 也是这一基准的相对熵率常数。

真实非高斯场的两层投影方差差等于投影差的平方均值。对任意 $\lambda\downarrow0$，取 $r_\lambda=\min\{r:\lambda X_r\ge1\}$，则 $\lambda X_{r_\lambda}\to1$。在[一次局部三次项 (2)](cubic.md#结论)用该尺度和剂量，得
$$
             \lambda(v(\lambda)-v_{\rm lin}(\lambda))
                                            \ge c r_\lambda^{-3}.
$$
取 $\lambda=t/X_L$，$r_\lambda/L\to t^{-1/p}$ 即得 (1) 第二式。最后在额外柱曲率界下使用[熵率与其导数 (1)、(2)](density.md#结论)，得到 (2)。
