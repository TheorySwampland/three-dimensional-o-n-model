# 完整模交叉读数两侧的空间余量

**研究推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$，任一磁聚点的[完整物理网](../armmotion/boost.md)。使用[模投影 (7)](graphlog.md#两个正交投影的共同部分)、[两槽的交叉谱 (2)](../selection/score.md#一份交叉读数)和[真实楔反射](../cofinal/mirror.md)。下面的估计与[强导数](strong.md)互补，不要求两槽中任何一槽有有限能量。

## 平直两侧

记 $M_a=\mathcal R(\{z<a\})$，$\Delta_a$ 为真空模算子，$K_N=-\log\Delta_N$。给定 $h>0$，设有标准代数
$$
                  M_{-h}\subset N_1\subset N_2\subset M_h .
$$
令 $\xi=X\Omega,\ \eta=Y\Omega$，$X\in N_1,\ Y\in N_2'$ 均为收缩。不要求自伴。两份模生成元的交叉矩阵元按[交叉谱](../selection/score.md#一份交叉读数)读取。若
$$
          X\in M_{-h-d_X},\qquad Y\in M_{h+d_Y}',
                          \qquad d_X,d_Y>0 ,
$$
则
$$
 \boxed{\qquad
      |\langle \eta,(K_{N_2}-K_{N_1})\xi\rangle|
                  \le \frac{C h}{\sqrt{d_Xd_Y}}\,m_X m_Y ,
        \qquad}                                                     \tag{1}
$$
其中
$$
     m_X=\|\Delta_{-h-d_X/2}^{1/4}\xi\|^{1/2},
                       \qquad m_Y=\|\Delta_{h+d_Y/2}^{-1/4}\eta\|^{1/2}
$$
均至多一。若只有 $Y$ 一侧有余量，则
$$
       |\langle \eta,(K_{N_2}-K_{N_1})\xi\rangle|
                            \le C\sqrt{h/d_Y}\,m_Y .                 \tag{2}
$$
只给 $X$ 余量时同理。两代数没有次序但同夹在两平直端内时，可在双方各有余量的 (1) 先经 $M_{-h}$ 中转。若 $X$ 仅在两份给定代数内，$Y$ 有余量，(2) 经 $M_h$ 中转。

## 模带中的真实位移

写 $R_s(N)=s/(s+\Delta_N)$，$s>0$。为证 (1)，在 $X$ 一端令 $\Delta_*=\Delta_{-h-d_X/2}$，$T(a)$ 为空间 $z$ 平移。对于 $0<\rho<1/2$ 和 $a\ge0$，
$$
      \Delta_*^\rho T(-a)\xi
        =e^{-a\sin(2\pi\rho) H}\,
                   T(-a\cos(2\pi\rho))\Delta_*^\rho\xi .           \tag{3}
$$
事实上 $\xi\in\operatorname{Dom}\Delta_*^{1/2}$，且 $T(-a)$ 将该楔送进自身。用[推进的实际方向](../pulserow/profile.md#仿射剖面和半侧模群)，$\Delta_*^{-ir/(2\pi)}$ 将 $(q,v)$ 的位移改为 $(e^r q,e^{-r}v)$。对位移 $(-a,-a)$ 续到 $r=2\pi i\rho$，时间分量为 $ia\sin(2\pi\rho)$，空间分量为 $-a\cos(2\pi\rho)$。右边在此条带中作为作用于 $\Delta_*^{-ir/(2\pi)}\xi$ 的有界延拓，左边也由两份 Tomita 域延拓。用实边唯一性得 (3)。在 $Y$ 端改用反楔、$T(+a)$ 及负模幂即可。

对 $X$ 的两端预解振幅，换回同一楔，
$$
  (1-R_s(M_{-h-d_X/2+a}))[\xi]
     =\left\langle\Delta_*^\rho T(-a)\xi,\,
       \frac{\Delta_*^{1-2\rho}}{s+\Delta_*}
                            \Delta_*^\rho T(-a)\xi\right\rangle .
$$
中间有界算子的范数至多 $s^{-2\rho}$。由 (3) 和空间平移谱锥，$a\ge d_X/2$ 时外向量的导数至多 $C_\rho d_X^{-1}\|\Delta_*^\rho\xi\|$。取 $\rho=1/8,3/8$，分别在 $0,1/4$ 及 $1/4,1/2$ 间用谱插值。$X$ 为收缩，故 $\|\Delta_*^\rho\xi\|\le m_X$。积分长度 $2h$，用预解式单调性，得
$$
 \begin{aligned}
     0\le(R_s(N_2)-R_s(N_1))[\xi]
                         &\le C (h/d_X)m_X^2
                                      \min(s^{-1/4},s^{-3/4}),\\
     0\le(R_s(N_2)-R_s(N_1))[\eta]
                         &\le C (h/d_Y)m_Y^2
                                      \min(s^{1/4},s^{3/4}).
 \end{aligned}                                                       \tag{4}
$$
第二式也可通过对易子与 $s\mapsto1/s$ 取得。若 $X$ 侧没有余量，直接用 $(1-R_s(N_1))[\xi]\le\min(1,1/s)$；若 $Y$ 侧没有余量，则改用 $R_s(N_2)[\eta]\le\min(1,s)$。

取 (4) 的乘积平方根在 $ds/s$ 上积分即得 (1)。确实对各代数，交叉谱在正负两端均有 $1/2$ 次指数矩，由 $X\in N_i,\ Y\in N_i'$ 的 Tomita 图给出，故积分以 $s/(s+1)$ 为公共参考恰是两份 $K$ 的差。只用一端的直接界时乘积平方根仍可积，给 (2)。

## 紧支小片的额外小量

在严格内侧一只固定紧支撑中取收缩 $X_n$，假设 $X_n$ 弱算子趋零。则对与该支撑留有固定正距的水平线，
$$
                      \|\Delta_*^{1/4}X_n\Omega\|\longrightarrow0 . \tag{5}
$$
水平线可在所说的紧参数范围内变化。事实上记 $J_*$ 为该楔模共轭，左边平方恰为
$$
            \langle X_n\Omega,J_* X_n^*\Omega\rangle
                        =\omega(X_n^* J_* X_n^* J_*).
$$
反射端在固定紧外部，可先取一条水平线参数收敛的子列，将两端分别装入两只正离矩形。其[乘积表示](../cofinal/experiment.md)中真空态正规，在有界球上可用有限个正常乘积泛函之和一致逼近，见[规范分裂](../cofinal/split.md)。每个乘积泛函第一槽趋零，故 (5) 成立。外侧作同样处理。特别，对同一条件下的几何楔，
$$
                  \sup_{\|Y\|\le1,\ Y\in M_*'}
                 |\langle Y\Omega,K_{M_*}X_n\Omega\rangle|
                             \longrightarrow0 .                    \tag{6}
$$
先在 $K_{M_*}$ 有界谱上用 (5)，两端尾部由共同的交叉指数矩控制。对形变后的非几何模生成元，应先在共同一侧可读的两槽上用 (1) 或 (2) 换回平直端；没有由 (5) 直接主张非几何的模共轭仍将每只小盒搬到空间镜像。
