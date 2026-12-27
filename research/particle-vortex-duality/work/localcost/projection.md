# 球面第一角模与两点词的平移投影

**条件推导，待复核。** 比较两个不同次序的读数。一项先把整个压强取极限再取二阶响应，另一项在零源下先投到由磁点位置导数张成的子空间，再取大荷极限。对两条横向，这两个次序给完全相同的第一角模系数。

## 公式

按[圆柱图](sound.md#圆柱坐标)取 $\tau,\omega$。第一角模的实规范基为
$$
            Y_{1j}(\omega)=\sqrt{3/(4\pi)}\,\omega_j,\quad j=0,1,2.
$$
$\gamma=3c_*|h|$，$\sigma^2=\alpha/d^2$。取原图中严格正时间、紧支光滑的复一形式 $F$，在柱坐标即支于 $\tau<0$，允许延伸到 $\tau=-\infty$。由[真实平移投影 (1)](variance.md#结论)及[反射响应 (2)](sound.md#反射配对)，有
$$
 \boxed{\qquad
         b_j(d,F)
             =\frac{2\gamma h}{d}\sqrt{\frac{4\pi}{3}}\,L_{1j}(F),
           \qquad
         \frac{\overline{b_j(d,F)}\,b_j(d,G)}{\sigma^2}
                        =\gamma\,\overline{L_{1j}(F)} L_{1j}(G).
       \qquad}                                                     \tag{1}
$$
特别 $\Omega_1=1$ 恰是这三条方向的柱时间指数。

取[真实反射空间中的中心化向量](variance.md#反射内积中微分一端) $\zeta_F,\eta_j$。对任意 $J\subset\{1,2\}$，在两种模型均有
$$
   \lim \langle \zeta_F,\operatorname{proj}_{\{\eta_j:j\in J\}}\zeta_G\rangle
                  =\gamma\sum_{j\in J}\overline{L_{1j}(F)}L_{1j}(G).
                                                                    \tag{2}
$$
对 XY 也可在 $J$ 中加入 $0$。对 GG 的纵向，由[积分下界 (3)](variance.md#结论)及其证明，只能先用积分意义的系数。式 (2) 没有把整个零源未投影的反射协方差等同于 (1) 的和。

## 从两端势求导

在原欧氏坐标 $x$ 用负端位置 $c$ 作变量，固定正端 $a$ 和实际窗。$Z=h\,d_x p$，$p=\log(|x-a|/|x-c|)$。沿第 $j$ 个方向有
$$
        \partial_{c_j}p
          =\frac{x_j-c_j}{|x-c|^2}
          =\frac{e^\tau\omega_j+\mathbf1_{\{j=0\}}}{d}.
$$
此处先求导再在当前固定柱图读数，不对坐标系同时求导。由 $v=D\Psi(Z)$ 及角窗支撑与负端分离，得
$$
      b_j(d,F)=\frac{\gamma h}{d}
        \int e^\tau
             [2\,\omega_j F_\tau+
                      \langle d_\omega\omega_j,F_\perp\rangle]\,d\tau d\omega .
$$
$F_\perp$ 是球面分量。因为 $\lambda_1=2$，角积分分别读出两份 $2\sqrt{4\pi/3}$ 倍的 $f_{1j},u_{1j}$。又
$$
          \int e^\tau(f_{1j}+u_{1j})\,d\tau
                       =\int e^\tau (f_{1j}-u_{1j}')\,d\tau
                       =L_{1j}(F).
$$
端点项由窗在负柱端指数衰减及在零截面附近为零消失。最后由 $\gamma h=b/(4\pi)$ 和 $a_*=2/(3\sqrt{3c_*})$ 检查
$$
                   \frac{4\gamma^2 h^2}{\alpha}\frac{4\pi}{3}
                                                          =\gamma .
$$
故 (1) 成立，(2) 直接按[导数向量的正交分解](variance.md#投影与三向下界)得到。

## 一条模态的两种实际检验

取 $j=1$ 或 $2$，$F=f(\tau)Y_{1j}d\tau$，$G=g(\tau)Y_{1j}d\tau$，$f,g$ 实光滑紧支于负半轴。它们回到欧氏图时支在严格正时区。由 (1)–(2) 和[实协方差的平均](moderate.md#直接读两份原流协方差)，
$$
 \begin{aligned}
    \lim\langle\zeta_F,\operatorname{proj}_{\eta_j}\zeta_G\rangle
     &= \lim_{\delta\downarrow0}\lim_{\rm exp}
          \frac1{2\delta}\int_{-\delta}^{\delta}
               s\,\operatorname{Cov}_{u\Theta F}
                              (Y(\Theta F),Y(G))\,du\\
     &=\gamma\left(\int e^\tau f(\tau)d\tau\right)
                      \left(\int e^\tau g(\tau)d\tau\right).
 \end{aligned}
$$
第一行左侧只用零偏置的真实点词平移导数和一流读数。中项用两流真实读数及趋零的实剂量区间。两边的取序并不相同，等式来自显式系数恒等。对高于一的角模，第二种检验仍由[频率公式](sound.md#反射配对)给出，第一种位置导数投影则严格为零。
