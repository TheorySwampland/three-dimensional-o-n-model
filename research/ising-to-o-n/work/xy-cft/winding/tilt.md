# 实二荷外场的方差扣除与长圈

**条件推导，待复核。** 用[正边界条件 (1)](tail.md)的三维最近邻临界自由 XY、$R,B,\rho$，这里取 $F=Q_R$，$M=R^3B$，允许有限子图及任意逐边削弱。取初始半径为一，$K(x,y)$ 为该图的真实二荷核。对实权 $0\le f_x\le1$，支撑在 $F$，置
$$
      D_f=M^{-1}\sum_x f_x\cos(2\theta_x),\qquad
      V_f=\langle D_f^2\rangle
              =\frac1{2M^2}\sum_{x,y}f_x f_y K(x,y).
$$
这里的 $V_f$ 不要求有界。固定任意 $T>0$。对实数 $|t|\le T$，
$$
     \boxed{\qquad
      \left|\log\langle e^{tD_f}\rangle-\tfrac12 t^2 V_f\right|
                                \le C_T t^4 .
        \qquad}                                                    \tag{1}
$$
下界方向对所有 $t\in\mathbb R$ 有效，常数可统一，与 $f$ 的符号无关。扣除后在 $\Re(t^2)\ge0$ 的复扇区还有解析控制。

在[非零磁场全格距极限及标准柱曲率有界](tail.md#临界使用)下，$D_2=3/2$ 时可在所有尺度上取 $M=R^3\sqrt{K_\infty(Re_1)}$，并且在 $f=\mathbf1_{Q_R}$ 和全格上有 $V_f\to\infty$，由[边界白噪声](../integrated.md)。因此 (1) 将外场推进到了真二荷的分离单位，误差仍有统一界。$D_2<3/2$ 时用同一单位适用于所有 $R$，无需扣除发散方差。

## 指定圈的因子

用[时间与颜色](mass.md#沿圈的颜色)，记 $\ell_\gamma=T^\gamma(F)/M$，$l_\gamma=\sum_x f_xT_x^\gamma/M$。有
$$
       \langle e^{t D_f}\rangle
                  =\mathbb E^\circ\prod_\gamma\cosh(t l_\gamma),
                     \qquad V_f=\mathbb E^\circ\sum_\gamma l_\gamma^2.
$$
由 $\log\cosh u\ge u^2/2-Cu^4$、Jensen 及[单圈矩 (2)](tail.md)，即得下界。上界中用到一项统一规则。令 $a\ge0$，$b\ge0$，在每枚圈上有
$$
       f_\gamma^*=1+a l_\gamma^2+
                       b\,\ell_\gamma^4 e^{T\ell_\gamma}.
$$
对这些因子有
$$
                   \mathbb E^\circ\prod_\gamma f_\gamma^*
                         \le \exp(aV_f+C_T b).                      \tag{2}
$$
确实在任一余表中，$l^2$ 的单圈和均值只减不增，由 $f\ge0$ 及二荷 Ginibre。
其余项用[单圈超指数矩](tail.md#在任意弱化图上读实际时间)，余表上的单圈和均值至多 $C_T$。按[读不同圈的规则](mass.md#不同圈的费用)展开乘积后逐圈读取，$k$ 枚圈的项至多 $(aV_f+C_Tb)^k/k!$，无须圈数有限。

令 $\Re(t^2)\ge0$，$|t|\le T$。用 $|1+z|\le 1+\Re z+|z|^2/2$ 得
$$
 |\cosh(t l_\gamma)|
 \le 1+\tfrac12\Re(t^2) l_\gamma^2+
                 C |t|^4\ell_\gamma^4 e^{T\ell_\gamma}.
$$
故对
$$
   P_f(t)=e^{-t^2V_f/2}\prod_\gamma\cosh(tl_\gamma),
                      \qquad A_f(t)=\mathbb E^\circ P_f(t)
$$
有 $|A_f(t)|\le \exp(C_T|t|^4)$，包括 (1) 的实数上界。对整数 $p\ge1$，逐圈将模的 $p$ 次幂也按二次与四次以上分开，用 (2) 的 $pT$ 版本，得
$$
          \mathbb E^\circ |P_f(t)|^p
                    \le \exp(C_{p,T}|t|^4).                          \tag{3}
$$
实数 $t$ 时真空上改权 $P_f(t)/A_f(t)$，双向相对熵都至多 $C_T t^4$。正向由 (3) 的二阶与 (1) 下界，反向由 (1) 上界与逐圈的 $\log\cosh$ 下界。

## 实轴上的导数

对 $1\le j\le4$ 及实数 $|t|\le T$，还有
$$
          \left|\left(\frac d{dt}\right)^j
           \left(\log\langle e^{tD_f}\rangle-\tfrac12 t^2 V_f\right)\right|
                      \le C_{j,T}|t|^{4-j}.                           \tag{4}
$$
取 $t\ne0$。在 $|z-t|\le |t|/3$ 上，$|A_f(z)|\le e^{C_T |t|^4}$，中心有 $A_f(t)\ge e^{-C_T |t|^4}$。故 $A_f(z)e^{-C_T|t|^4}$ 映入单位圆盘，中心到实数一的距离至多 $C'_T|t|^4$。由 Schwarz–Pick，在半径缩小一半的圆盘上 $|A_f(z)-A_f(t)|\le C''_T |t|^4$，再缩小一个仅依赖 $T$ 的正倍数就同时保证模至少为 $A_f(t)/2$。在此盘上从中心实值延拓对数，模至多 $C'''_T|t|^4$。用 Cauchy 即得，$t=0$ 再由连续性。

以上物理自旋的界可取自由热力学极限，先固定 $R$，自旋所依的有限集合不动。没有使用复温解析性。
