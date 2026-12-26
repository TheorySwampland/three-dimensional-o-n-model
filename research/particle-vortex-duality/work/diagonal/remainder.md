# 宽包络试探向量的剩余方差

**研究推导，待复核。** 在[平面波试探](../convex/trial.md)的同一尺度上，把标量条件积分的试探上界改为等式加定量误差。这里一直使用**另行冻结盒外标量**后的角 Hessian，并非把原积分的上界直接反转。

## 结论和次序

$a=d5^{-h},\ g=e\sqrt a,\ m=\sqrt{2B}g,\ t_h=2Be^2/a,\ n_0=5^h$。先给充分大的固定紧段 $B\in[B_*,5B_*]$，选共同的窗口常数 $K'$，最后送 $h\to\infty$。取任意 $N>h,\ s=5^{N-h}$，各层先送充分大容许周期到无穷。下文 $o_B$ 对上述固定紧段及全部 $N>h$ 一致。

按[额外冻结](../gauge/defect.md#额外冻结标量)取固定物理盒 $I\Subset D\Subset\Omega$，$D$ 为整块并。支撑与余量取[试探解的几何](../convex/trial.md#固定物理盒的条件积分)，$V=n_0^3$。$E$ 是所用区域连同余量无孔及附加离散失败的事件，只读离散表。对每份终点键、离散表、共同孔相位及保留数据，再给定 $D$ 外终点标量，只积分 $D$ 内圆盘及原惩罚。记所得负对数为 $\Psi_D$，纯角守卫另计。令 $H_s$ 为纯 Maxwell 粗键 Hessian。对复方向取实虚部相加，置
$$
        k_D(w)= E_{\rm 全}\,\mathbf1_E\,
             \partial_{\bar w}\partial_w\Psi_D
                         -g^{-2}\mathbb P(E)(w,H_s w) .
$$
角导数对实际角，不除以 $g$。$E_{\rm 全}$ 按原正分解取全平均。

取固定实光滑包络 $\psi$，$\varphi_x=\psi((x-z)/n_0)$，$N_\psi=\sum_x\varphi_x^2$。角方向取
$$
              w_{x,i}=b_i \varphi_x e^{ip\cdot x},
                   \qquad |b|\le1,\quad |p|\le K m
$$
其中 $b$ 实，$K$ 任意固定。则
$$
     \boxed{\quad
         k_D(w)=N_\psi\mathcal P_n(p,b)
                    +O_{\psi,K}(g^2 V/m)+o_B(mV).
         \quad}                                                    \tag{1}
$$
$\mathcal P_n$ 为[经典自由 Hessian (1)](../convex/wave.md#自由角核与线性方程)，平面波使用三维 $p$。就近取周期频率的误差在第一次热力学极限消失。对每个固定 $q$，$p=mq$ 时
$$
        m^{-1}\mathcal P_n(p,b)
                \longrightarrow |P_T(q)b|^2\Pi_1(|q|^2),            \tag{2}
$$
在 $q=0$ 取零。允许 $N>h$ 任意变化，无须先使 $s\to\infty$。

## 有限细化比的输入

说明已有估计在这里的用法。以下均在相同的固定物理盒上。

* [真实微分估计](../gauge/smooth.md#结论)、[小角下的强凸性](../convex/action.md#尺度与结论)与[守卫的概率矩](../guard/half.md#结论)已对每个 $N>h$ 成立。无孔事件内再要求[试探 (2)–(5)](../convex/trial.md#条件协方差比较的适用性)的小实角条件，记为 $E'$，只读角和离散表。删去 $E\setminus E'$ 时各导数只损失固定多项式，因为盒有 $O(g^{-6})$ 个站，按该处同样的高次尾付费。以下 $\langle\cdot\rangle$ 包含 $E'$ 的全平均。
* [试探矩阵界](../convex/wave.md#解的一致界)对 $|p|\le K m$ 成立，其频率解 $F_p$ 的分母为 $\lambda(k)+\lambda(k+p)$，分子大小至多 $C(|k|+|p|)$，两端乘 $H^{1/2}$ 都有界。这些估计只用指数核界和 $H\asymp D_0^*D_0+m^2$，$D_0$ 为普通梯度。角槽和标量槽的导数估计与频率方向无关。
* 在[自由迹的积分 (6)](../convex/wave.md#质量尺度的精确极限)中，平移和常量规范公式在每个固定 $s$ 成立。主频的 $|k|^2$ 系数对全部 $s$ 恰为一，四阶余项和负质量修正的 $O(a^2)$ 界对 $s$ 一致。因而小频展开和 $|k|\ge 2|p|$ 的可积尾估计也在 $h\to\infty,\ N>h$ 时一致。该证明将 $p e_j$ 改为 $p$，对任意 $b$ 取极限，积分正是[自由极化 (4)](polarization.md#自由标量的格步计算)的矩阵式；也可先用格上规范消掉 $e^{ip_i}-1$ 的方向。得到 (2)。


## 平方配方的差

以下按[试探 (2)–(9)](../convex/trial.md#试探向量)的记号，$Y=Z_D$，$\pi_y$ 为所取条件律，$S$ 是其作用。把 $H_D$ 写作 $H_0$，$G=H_0^{-1}$。已知
$$
 \begin{gathered}
    M=S''=H_0+L_A+T+U\ge c H_0,\qquad
    -C_Bg^2 H_0\le T\le C_Bg^2 H_0,\qquad
                            \langle U^2\rangle\preceq C g^4 I,\\
    J=\partial_w S,\qquad
    \partial_Y J=(Q_w+B_A)Y+\varepsilon,\qquad
                     \|\varepsilon\|\le C_Bg^2\ell^C\sqrt V .
 \end{gathered}                                                       \tag{3}
$$
$T$ 为固定的零数据误差扣行和，$L_A,B_A$ 为实角 $A$ 的线性项。常数 $C$ 无 $B$ 下标时对充分大的 $B$ 共同。取 $F=\mathbf1_D\varphi F_p\mathbf1_D$，按该页乘上圆盘内部的平滑切口后记 $v$ 为 $FY$ 的截断。令 $\mathfrak t$ 是[切向梯度方程 (4)](../convex/inverse.md#边界上的梯度方程)的形式，$\mathscr T$ 为对应向量算子。精确地
$$
     \operatorname{Var}_{\pi_y} J
       =2\Re E_{\pi_y}(v,\partial_Y J)-\mathfrak t(v,v)
          +(\partial_Y J-\mathscr T v,\,
                      \mathscr T^{-1}(\partial_Y J-\mathscr T v))_{\pi_y}.
                                                                    \tag{4}
$$
最后一项至多 $C E_{\pi_y}\|G^{1/2}(\partial_Y J-\mathscr T v)\|^2$。前两项与直接二阶项的组合，按[条件协方差的迹配对及恢复平面波](../convex/trial.md#恢复平面波的自由迹)，在 (1) 误差内已经等于 $N_\psi\mathcal P_n(p,b)$。那里的不等号另有一次全方差分解，本页两边都只读 $\pi_y$，故不经过这一步。下面只估最后的平方。切口及其一、二阶导数造成的误差可取小于 $g$ 任意固定次幂，使用每站圆盘边缘的高次尾及 $\|G\|\le C m^{-2}$，全盒体积与各导数损失均为固定幂。故在以下平方中可用
$$
          \mathscr T v=F\,\partial_Y S+M FY .
$$
这是在支撑严格离开边界的截断向量上先计算，再按真实全平均去切口。

## 矩阵误差

设
$$
        R=\partial_Y S-(H_0+L_A)Y .
$$
把 $\mathscr T v-\partial_Y J$ 写为
$$
    (F H_0+H_0 F-Q_w)Y
      +(F L_A+L_A F-B_A)Y+(T+U)F Y+F R-\varepsilon .               \tag{5}
$$
逐项估计左乘 $G^{1/2}$ 后的平方全平均。$\varepsilon$ 项至多 $C_B g^4\ell^C V/m^2=o_B(mV)$。前两项中 $Y$ 的协方差由强凸性至多 $C G$，其内区条件均值由[内点估计 (5)](../convex/trial.md#条件协方差比较的适用性)可忽略。所有矩阵在所用内区以外的输入有 $e^{-c m n_0}$ 尾，故可将外带均值粗估。

第一项的系数在误差小于任意幂下为
$$
                    [H_0,\varphi]F_p+\varphi Q_p-Q_w .
$$
压缩至 $D$ 的矩阵中，先按内区截断 $F_p$ 两个位置再使用此式，$\varphi$ 和其邻域到边界有 $3n_0$ 余量。第二份矩阵的范数至多 $C/n_0$，由包络差和指数核。夹在两份 $G^{1/2}$ 中的 Hilbert–Schmidt 范数平方至多 $C V/(m n_0^2)$，用 $\operatorname{Tr}G^2\le C V/m$。交换子可以写成
$D_0^* R_1+R_2 D_0+R_3$，
$\|R_1\|+\|R_2\|\le C/n_0,\ \|R_3\|\le C/n_0^2$。沿位移拆出一次差即可，零阶余项用对称核的一阶矩为零。对第一项用 $\|G^{1/2}D_0^*\|\le C$ 及 $F_p,G^{1/2}$ 的局部四次 Schatten 范数均至多 $C(V/m)^{1/4}$，对第二项用 $\|D_0 F_p\|\le C$，对第三项用 $\|F_p\|\le C/m$。所得平方仍至多 $C V/(m n_0^2)=o_B(mV)$。这里全空间试探解的行列都先限制在 $O(V)$ 的内盒，邻域截断时多一条 $O(1/n_0)$ 的普通差。


第二项用[四次迹界 (4)](../convex/trial.md#条件协方差比较的适用性)，即
$$
     \left\langle \|G^{1/2}L_A G^{1/2}\|_4^4+
                           \|G^{1/2}B_A\|_4^4\right\rangle
                                    \le C g^4 V/m .
$$
下标四为 Schatten 范数。由 $\|F H_0^{1/2}\|+\|H_0^{1/2} F\|\le C$，左右夹 $G^{1/2}$ 后每份只需再乘 $G^{1/2}$ 的四次范数，平方全平均至多 $C g^2 V/m$。第一份算子范数亦可把 $F^*$ 的输出在 $\varphi$ 支撑外留 $n_0$ 的截断，移至全空间由平面波解得到，遗漏尾为指数小。

第三项的 $T$ 部分按相对型界和 $\langle\|Y\|^2\rangle\le C V$，平方至多 $C_B g^4 V$。$U$ 部分先在左边付 $C/m^2$，再用[逐站估计 (3)、(7)](../convex/trial.md#试探向量)，得
$$
              \langle\|U F Y\|^2\rangle\le C g^4 V/m .
$$
具体地，除去块惩罚触发的超多项式小事件，$U$ 的每行具有指数尾，按四次矩的四次根计至多 $C g^2$。这是局部核中两份 $gZ$ 或 $A$ 的项用逐站八阶矩，另有真实导数误差和 $O_B(g^3\ell^C)$ 的项。所需八阶矩由[标量高矩](../guard/half.md#结论)和[角的反射盒实势](../gauge/massive.md#规范与矩界)中同一逐行次高斯估计给出。块惩罚项可用点上界。$FY$ 每站的四次矩至多 $C/m^2$，Cauchy 后求和即得。故该项至多 $C g^4 V/m^3\le C g^2 V/m$。

## 剩余梯度

不得直接以 $\|G^{1/2}F\|=O(m^{-2})$ 乘 $\|R\|$。在 $\pi_y$ 中，
$$
        \operatorname{Cov}_{\pi_y} R
                 \preceq C E_{\pi_y}[(T+U)G(T+U)] ,
$$
由 $\partial_Y R=T+U$ 和强凸方差界，适用于每个确定线性组合。$G,F$ 在所选共同规范中是确定矩阵。将协方差按全平均积分，用 (3) 得
$$
      \left\langle\operatorname{Cov}_{\pi_y}R\right\rangle
                  \preceq C_B g^4 I + C g^4 m^{-2} I .
$$
在内区，$E_{\pi_y}R$ 只余 $-(H_0+L_A)E_{\pi_y}Y$ 及圆盘壁误差。后一项按圆盘内切口作常向量分部积分，差的二阶全平均小于任意固定幂。前项仍由内点均值和指数尾忽略。外区用 $F$ 的输入尾。于是
$$
     \left\langle\|G^{1/2} F R\|^2\right\rangle
       \le (C_B g^4+C g^4/m^2)\,\|G^{1/2}F\|_{\rm HS}^2
                                          +o_B(mV)
       \le C g^4 V/m^3+o_B(mV)
$$
由 $G^{1/2},F$ 的四次范数相乘。至此 (4) 的剩余方差全部在 (1) 的误差内。这个下界依赖固定物理盒内的真实条件律，没有把角边缘核当成自由高斯核。
