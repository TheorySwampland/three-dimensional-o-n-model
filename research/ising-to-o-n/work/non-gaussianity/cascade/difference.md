# 只在原图检验一个固定差分

**研究推导，待复核。** [两坐标次序](corner.md)的预测条件可以完全移到零场，且只问一个已固定的格点读数在两个半空间的并集上的二阶投影。不用磁极限或假设该预测有任意高阶控制。

## 检验

取[前页](corner.md#结论)的三维模型、$N=3,4$、$\beta_*$，用原图零场测度 $\mu$。固定一个非零无迹实对称矩阵 $T$。令
$$
 \begin{gathered}
     q_i=s_i^{\mathsf T}T s_i,\qquad
     L=-\Delta_{\rm lat},\qquad
     \mathcal C_d=\sigma(s_i:\ i_1\le-d\ \text{或}\ i_2\le-d),\\
     b_r^2=\langle z_0^2\bar z_{r e_1}^2\rangle,\qquad
     B_d=\left(d^{-3}\sum_{i\in Q_d}
                       \langle z_0^2\bar z_i^2\rangle\right)^{1/2}.
 \end{gathered}
$$
若
$$
  \boxed{\qquad
       \left\|\mathbb E_\mu[(L^4 q)_0\mid\mathcal C_d]\right\|_2
                                  \ \lesssim\ d^{-8}B_d
                      \qquad(d\ge 4),
         \qquad}                                                     \tag{1}
$$
则每一列 $1<\rho\le 1+10^{-3}$ 的二荷纪录都满足单色正磁窗的归一化四阶亏损有正下界。磁窗取[开关试验](switch.md#两个相反方向的开关)适用的任一固定非零非负光滑紧支窗或实心盒。特别，若 $R^3 b_R$ 的上增长指数是二，(1) 将排除 W。反过来，如果 W 在这种情形成立，(1) 左侧除以 $d^{-8}B_d$ 必沿一列 $d\to\infty$ 无界。各个固定 $d$ 的分母严格正，故此处只能在无穷远失败。

只用一种 $T$ 足够。按整体颜色旋转，其共轭轨道张成全部无迹实对称矩阵，预测所用的域对整体旋转不变。具体将 $T$ 对角化，取交换两个不等特征值后的差，即得两个轴平方之差；再作四十五度旋转给非对角项。下文可取开关第一块对应的矩阵。

## 消去格点 Laplace 的低阶项

记 $h=h_z,\ l=l_z$，当 $l\ge1$ 时 $h\ge 100 l$。令 $P_l$ 为从原点起的简单游走首次离开最大范数半径 $a$ 的立方体的出点律，对 $a=l,\ldots,2l-1$ 平均，仍以 $P_l$ 表卷积。由[割缝处的正格点平滑](../plateau/edgeplane.md#正的格点平滑)，
$$
       \|P_l\|_\infty\lesssim l^{-3},\qquad
       I-P_l=L G_l,\qquad \|G_l\|_1\lesssim l^2 .
$$
$G_l$ 是平均的杀死 Green 核，支撑在 $Q_{2l}$。取
$$
          A_{j,l}=((4P_l-6P_l^2+4P_l^3-P_l^4)q)_j,\qquad
             q_j-A_{j,l}=(G_l^4 L^4 q)_j .                          \tag{2}
$$
乘方均为算子复合。系数的支撑半径为 $8l$，模至多 $C l^{-3}$，适合[角域条件](corner.md#结论)。以 $P^{\rm ext}$ 表给定 $j$ 平移后的 $\mathcal C_h$ 的条件期望。对任意 $1\le r\le l$，$Q_{8r}+j$ 中每点的相同方向、距离 $\lfloor h/2\rfloor$ 的域都含所给资料。因此 (1)、(2) 及平移给出
$$
 \begin{aligned}
   \|P^{\rm ext}(q_j-A_{j,r})\|_2
       &\lesssim B_{\lfloor h/2\rfloor}(r/h)^8
        \lesssim M_h(r/h)^8,\\
   M_h&= b(R/h)^\rho .
 \end{aligned}                                                       \tag{3}
$$
末步只用原点到各点的二荷核不超过相应轴值、纪录条件及 $2\rho<3$。也取 $A_{j,0}=q_j$。

## 从二阶收回开关先验

不能只从 (3) 及自旋的有界性插值，这样会损失 $R$ 的幂。把 $l$ 向下逐次整除二，直至零，令
$D_r=A_{j,\lfloor r/2\rfloor}-A_{j,r}$。由 (3)，$\|P^{\rm ext}D_r\|_2\lesssim M_h(r/h)^8$。同时由[二荷小盒高矩](../../large-charge/tensorhardy.md#结论)，
$$
          \|P^{\rm ext}D_r\|_4\le\|D_r\|_4
                           \lesssim M_h (h/r)^\rho .
$$
在 $r=1$ 时用 $b R^\rho\gtrsim1$ 即可。以 $9/10$ 权重取二阶，$1/10$ 取四阶，得到 $40/19$ 阶范数，幂为 $7.2-\rho/10>7.09$。按 $r$ 求和，
$$
       \|P^{\rm ext}(q_j-A_{j,l})\|_{40/19}
                            \lesssim M_h (l/h)^{7.09}.               \tag{4}
$$
开关先验下，磁窗在这两半空间的并集之内，因 $c_0$ 可预选小于空带比例。给定这些真自旋和开关以后，内侧的条件律仍是原图条件律。开关的自旋边缘相对于原测度的密度有一致二十阶矩，由普通磁窗高斯上界。用条件 Jensen 和 Hölder 把 (4) 右侧作为[前页 (2)](corner.md#结论)的单项二阶范数上界。最后
$$
     M_h(l/h)^{7.09}
          \lesssim b z^{-(1+\kappa)\rho+7.09(\theta-\kappa)}
          \lesssim b z^{-9/20}
$$
由 $\kappa=1/200,\theta=1/10$。这证明充分性。上增长指数为二时任选所需 $\rho$，$R^\rho b_R$ 沿二进半径无界，记录时刻用单调性补全整数距离即可。

## 与单个半空间的差别

只给其中一侧时，(1) 正是[联合转移谱锥的格差估计](../../continuity/prediction.md#跨空带的微分)作用于单点二荷。具体取整面反射，起点与镜像各有四次格点 Laplace。每个 Laplace 的谱乘子在低能量处为 $O(E^2)$，高能量处由正比间隙的转移吸收，故反射平方至多 $C d^{-16}b_{\lfloor d/2\rfloor}^2$。按[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)，$b_{\lfloor d/2\rfloor}\lesssim B_d$。分别给两侧所得的两个投影范数尚不能控制它们生成的整个域。这里没有证明 (1)。
