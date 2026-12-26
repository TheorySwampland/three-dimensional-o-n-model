# 单张真实角的后验正弦可以分数打包

**有限图推导，待复核。** 取[高斯边观测](posterior.md#两种实验)的单角实验，使用[去掉公共角后的条件正交分解](../comparison/phase.md#只对虚部作正交分解)。不同子图只改变观测集，始终用同一份全图真实先验。

## 无需角曲率上界的估计

有限自由铁磁 XY 图，边集 $E$。令 $\delta$ 为真实零场角，$a_e=\sqrt{J_e/2}$，实际观测为
$$
     W_e=a_e[1+z_e(\delta)]+\xi_e,\qquad e\in E ,
$$
$\xi_e$ 独立标准复高斯。取任一整数荷表 $X$。对每个 $D\subset E$ 记
$$
     m_D=E[\chi_X(\delta)\mid W_D],\qquad m=m_E,\qquad
     S_E(D)=E(\operatorname{Im}m_D)^2 .
$$
则对一切 $w_D\ge0$ 有
$$
 \boxed{\quad
         \sum_{D\ni e} w_D\le1\ (e\in E)
          \quad\Longrightarrow\quad
         \sum_D w_D S_E(D)\le 4 C_E(X).
         \quad}                                                     \tag{1}
$$
右边 $C_E$ 为全图真实复荷矩。更精确地，下面证明其上界可以改成 $4E h^2$。这里没有对 $D$ 中的图作任何稠密性要求。

任选 $\delta$ 的实代表，置 $u=\chi_X(\delta/2)$，从而 $u^2=\chi_X(\delta)$。记
$$
       h=\operatorname{Im}(\bar u m),\qquad
       h_D=(\operatorname{Re} u)\operatorname{Im}m_D .
$$
给定 $\delta$ 后，$h$ 在噪声上均值为零。确实在每条边将观测乘以 $\overline{z_e(\delta/2)}$，均值变成实数 $2a_e\cos(\nabla_e\delta/2)$，分布在共同共轭下不变。全观测后验的密度正比于 $\exp H_W(\theta)$。改变量 $\theta\mapsto\theta+\delta/2$，后验均值随相应的边观测转动正好乘回 $u$，去掉它后取虚部在共轭下为奇。故对噪声的乘积空间作正交分解得到
$$
             \sum_D w_D E\left[E[h\mid\delta,\xi_D]^2\right]
                           \le E h^2 .                               \tag{2}
$$
只须把各个噪声坐标的平均投影与正交补相乘。给定 $\xi_D$ 后仅支在 $D$ 内的项保留，空项为零，每个非空支撑由其中任一边计费至多一次。

另一方面，给定全部 $W$ 时 $E[u^2\mid W]=m$，故
$$
 \begin{aligned}
  E[h(\operatorname{Re}u)\mid W]
       &=\tfrac12\operatorname{Im}[(1+\bar m)m]
         =\tfrac12\operatorname{Im}m ,\\
               E[h h_D]&=\tfrac12 S_E(D).
 \end{aligned}                                                       \tag{3}
$$
最后一步是 $m_D=E[m\mid W_D]$。$h_D$ 只用 $\delta,\xi_D$ 且 $E h_D^2\le S_E(D)$，所以 (2)–(3) 及 Cauchy 给 $\sum_D w_D S_E(D)\le4 E h^2$。此处无须 $h_D$ 条件中心化。最后 $E h^2\le E |m|^2=C_E(X)$ 由[转去一份角的公式](posterior.md#三个磁矩)直接得到，因为 $|m_X|^2$ 在顶点角规范转动下不变。证得 (1)。

## 每份子图自身的实验

若 $X$ 是两端之差，$C_D(X)\ge c>0$ 且两端相对角曲率上界为 $C_0$，则
$$
                      S_D(D)\ge c'(c,C_0)>0 .                      \tag{4}
$$
确实在该图的双角观测中记 $g=m_X(W)$、$g_k=m_{kX}(W)$。转去 $\beta$ 并再给定 $W$ 得
$$
     S_D(D)=E_\rho\big(\operatorname{Im}(\overline{\chi_X(\beta)}g)\big)^2
        =\tfrac12 E_\rho[|g|^2-\operatorname{Re}(g^2\bar g_2)]
        \ge\tfrac12 E_\rho[|g|^2(1-|g_2|)].
$$
由[全部端荷求和](../comparison/phase.md#由全部端荷求和)对圆周概率律中角的两倍应用该文的同一估计，
$$
      E_\rho\frac1{1-|g_2|}
                  \le C\left[1+\sum_{k\ge1} k C_D(2kX)\right]
                  \le C(1+C_0).
$$
其中 $E_\rho |g_{2k}|^2=C_D(2kX)$。再用 $E_\rho|g|^2=C_D(X)$ 和 Cauchy，得 (4)。

若 W、H 下固定剂量正场检验 U 失效，用[稀疏诱导环 (1)](dilute.md)的各环图作 $D$，完整环作 $E$。按逐边入图概率上界 $\rho_*$，取 $w_D=\Pr(\mathscr D=D)/\rho_*$。则必有同一列 $D\subset E$ 满足
$$
      S_D(D)\ge c'>0,\qquad S_E(D)\longrightarrow0.                  \tag{5}
$$
第一项对每个 $D$ 成立，第二项按 (1) 先对 $\mathscr D$ 平均，右侧至多为 $4\rho_*\to0$。这种情形尚未排除。第二项测的是在原图先验下从 $D$ 上的观测预测真实两端相对角的正弦。与[双角预测](../comparison/phase.md#仍需控制的条件方差)要求的条件均值不同。
