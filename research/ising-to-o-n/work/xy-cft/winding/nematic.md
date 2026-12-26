# 有限剂量二荷外场下的磁场响应

**条件推导，待复核。** 使用[实二荷外场](tilt.md)与[普通桥两端估计 (6)](tail.md#两个普通端的单位)的条件、记号及原图范围。取 $f\ge0$，$|t|\le T$，写 $\langle\,\cdot\,\rangle_t$ 为以 $e^{tD_f}$ 改权的物理自旋期望。取两端 $a,b\in Q_{C_0 R}$，记
$$
      \mathcal B_{ab}=A^2\left(\frac R{\min(d_{ab},R)}\right)^{2\delta},
      \qquad H_{ab}(x)=\langle z_a z_b \bar z_x^2\rangle .
$$
以 $X,Y$ 表示两轴，$\sigma_X=1,\sigma_Y=-1$。对 $U=X,Y$，
$$
     \boxed{\quad
      2\langle U_aU_b\rangle_t
          =G(a,b)+\sigma_U\frac{t}{2M}\sum_x f_x H_{ab}(x)
                           +O_T(t^2\mathcal B_{ab}).
            \quad}                                                \tag{1}
$$
并且当原二点 $G(a,b)\gtrsim \mathcal B_{ab}$ 时
$$
             \langle U_aU_b\rangle_t\asymp_T G(a,b).
                                                                    \tag{2}
$$
若另有 $\sum f_x H_{ab}(x)\gtrsim M\mathcal B_{ab}$，则所有 $0\le t\le T$ 都有
$$
            \langle X_aX_b-Y_aY_b\rangle_t\asymp_T t\mathcal B_{ab}.
                                                                    \tag{3}
$$
三式也可将 $a,b$ 按同一份非负联合权平均，所有条件仅需在平均后成立。

## 开桥与余表

以 $\Pi_{ab}$ 表示原图实际时间普通桥，质量为 $G(a,b)$。读出一枚桥 $\Gamma$，置
$$
    L=\sum_x f_x T^\Gamma_x/M,\qquad q=1-T^\Gamma,\qquad
    Z_q(t)=\left\langle e^{tD_f}\right\rangle_q ,\qquad
    V_q=\left\langle D_f^2\right\rangle_q,
$$
余表上 $D_f$ 使用实际半径，即 $q_x\cos 2\theta_x$。无下标表示初始图。由[颜色法](mass.md#沿圈的颜色)，
$$
        2\langle U_a U_b\rangle_t
             =\int e^{\sigma_U t L}
                      \frac{Z_q(t)}{Z(t)}\,d\Pi_{ab},
      \qquad
           \int L\,d\Pi_{ab}=\frac1{2M}\sum_x f_x H_{ab}(x).         \tag{4}
$$
后一等式也可从前一式在零处求导并用整体旋转对称得到。给定任何余表，
$$
           e^{-t^2(V-V_q)/2-C_T t^4}
                 \le \frac{Z_q(t)}{Z(t)}\le1 .                     \tag{5}
$$
上界因整体旋转可设 $t\ge0$，用正 Fourier 展开与 Ginibre。下界来自[扣方差界 (1)](tilt.md)，其证明允许初始半径先减小。关键是 $V$ 大时，损失仍满足
$$
   0\le \int(V-V_q)\,d\Pi_{ab}
                \le \int L^2\,d\Pi_{ab}\lesssim\mathcal B_{ab}.     \tag{6}
$$
确实 $V-V_q\ge0$ 逐表成立，而 Ginibre 给 $\langle X_a X_b D_f^2\rangle\ge\langle X_a X_b\rangle V$，因两因子都是余弦的非负线性组合。左端加倍恰为 $\int(V_q+L^2)d\Pi_{ab}$。最后用[桥矩 (6)](tail.md#两个普通端的单位)，其余还给
$$
         \int(1+L^2)e^{T L}d\Pi_{ab}\lesssim_T\mathcal B_{ab}.     \tag{7}
$$

将 (4) 先对 $e^{\sigma_U tL}$ 作线性近似，误差由 (7) 支付。将 $Z_q(t)/Z(t)$ 换为一时，常数项的误差由 (5) 与 (6) 控制在 $C_T t^2\mathcal B_{ab}$ 以内。一次项用 Cauchy 与 $0\le 1-Z_q(t)/Z(t)\le1$ 得同一界。这证明 (1)。当 $G(a,b)\gtrsim\mathcal B_{ab}$，取足够大的固定常数 $C_1$，在 $L\le C_1$ 且 $V-V_q\le C_1$ 的桥上仍有至少一半的原质量，给出 (2)。在 (3) 的条件下，用 (6)、(7) 及 Cauchy 使上述桥保留至少一半的 $L$ 积分。两轴作差后 $\sinh(tL)\ge tL$，由 (5) 给 (3)。这些步骤均可先对端点作所述平均。

## 全格使用

设有[非零全格距磁场极限且标准柱曲率有界](tail.md#临界使用)。取 $M=R^3\sqrt{K(Re_1)}$，则对相距 $R$ 同阶的两端，(2) 适用。又取小的固定二进 $\varepsilon>0$，两端在 $Q_{3\varepsilon R}$ 内独立均匀，$f$ 为 $R e_1/2+Q_{\varepsilon R}$ 的指示。此时 $\mathcal B_{ab}$ 的平均可比于 $G(Re_1)$。对每个 $x$ 在外场窗用[单远二荷下界 (3)](../exact.md#先打开远端)，得
$$
         \operatorname{av}_{a,b} H_{ab}(x)
                           \gtrsim_{\varepsilon} G(Re_1)\sqrt{K(Re_1)} .
$$
这里可取内窗半径为相邻的二进尺度，用非负性及固定倍率比较，所需纪录由正规变化取得。因此 (3) 对该平均成立，任意正的固定剂量均让两轴响应在磁场定标后严格分开。即使三半端点的二荷白噪声与磁场独立，按分离核单位施加外场时仍有这个效应。

更一般地取支于 $Q_{C_0R}$ 的实窗 $|g|\le1$，则在两轴上
$$
       \left\langle\exp\!\left(
              s\frac{\sum_x g_x U_x}{R^3\sqrt{G(Re_1)}}\right)\right\rangle_t
                          \le e^{C_T s^2},\qquad s\in\mathbb R .     \tag{8}
$$
在各偶次矩按普通端配偶展开。给定每一配偶，所有桥带 $e^{\sigma_U t L}$，余真空只带最后一份 $Z_q(t)/Z(t)\le1$。从最后读的桥起逐条用 (7)，每一对由 $2\delta<3$ 可作端点平均并付 $C_T$。奇次矩为零，按配偶数求和得 (8)。这些物理自旋界先在有限图使用，再在固定 $R$ 下取自由极限。
