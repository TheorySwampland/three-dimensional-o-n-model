# 原格配对可留在任一矩形剖分的边上

**条件推导，待复核。** 取三维零场自由 XY 的 $\beta_\chi$，沿固定格距超滤 $\mathscr U$ 假定[带权压强](../action/direct.md#几何与参数)有界。保留[原格超积](raw.md)中的全部能量。下文允许两个区域不能由单个矩形隔开。

## 一份向量的两种支撑

仍记原格上一致有界的算子列的作用为 $[X]$，支在区域 $I$ 的这些作用生成 $\mathfrak M_I$。置
$$
       \mathcal E(G)=\overline{\mathfrak M_G\Omega}^{\mathbb C},
       \qquad q_I=P_{\mathcal E(I^c)} .
$$
这里 $q_I$ 正是 $\Omega$ 在 $\mathfrak M_I$ 中的[支撑投影](../modular/contig.md#原格支撑投影)。对 $I$ 上任意收缩列 $X$，取
$$
              v=q_I[X]\Omega .
$$
则 $v\in\mathcal E(I^c)$，也属于 $\mathcal E(I)$。后者还可用 $I$ 上的收缩列作用真空在范数下逼近，这是将 Kaplansky 稠密性用于 $q_I[X]\in\mathfrak M_I$。对 $I^c$ 上任意读数列 $Y$，
$$
                  \langle [Y]\Omega,[X]\Omega\rangle
                                 =\langle [Y]\Omega,v\rangle.          \tag{1}
$$
下面说明符合正距条件时还可在 $I$ 内打许多孔。

令 $I,Z$ 有界且不交，$\omega$ 为逐格的真空。假设
$$
                      \lim_{\mathscr U} I_\omega(I:Z)<\infty .         \tag{2}
$$
$H_1,\ldots,H_n$ 为 $I$ 内两两正距且与 $Z$ 正距的固定有界坐标矩形，$H=\bigcup_i H_i$。则
$$
             \boxed{\qquad v\in\mathcal E((H\cup Z)^c).\qquad}        \tag{3}
$$
不限制 $Z$ 的形状，也不要求每片 $H_i$ 离开 $I$ 的边界。允许 $n$ 为任意固定有限数。

## 正向支配与反向支配分开使用

对一列 $H Z$ 上的正收缩 $T$，假设 $\lim_{\mathscr U}\omega(T)=0$。用[矩形的双向一致绝对连续](../modular/contig.md#结论)，逐次剥离矩形得到
$$
       \lim_{\mathscr U}
          \left(\bigotimes_{i=1}^n\omega_{H_i}\otimes\omega_Z\right)(T)=0,
         \qquad
       \lim_{\mathscr U}(\omega_H\otimes\omega_Z)(T)=0 .               \tag{4}
$$
第一步时每个待剥离矩形都同其余部分的并有正距，且其余部分有界。第二步反向合并各矩形。两个方向在张量一份不变的任意态后均成立，因为可先在这份态上切片。这里的反向支配只对每次一片矩形使用，未对整个 $I$ 假设这一步。

任取 $\epsilon>0$，由 (2) 取 $K<\infty$，使 $\omega_{I Z}$ 在迹范数误差上极限至多 $\epsilon$ 内，被 $K\omega_I\otimes\omega_Z$ 所支配。具体地用[正部迹估计](raw.md#乘积表示中的正规性)，得到对任意正收缩 $U$，
$$
               \omega_{I Z}(U)
                    \le K(\omega_I\otimes\omega_Z)(U)+\epsilon
$$
在属于超滤的格距集合上成立。现在另取 $\eta>0$，选 $I$ 上的收缩列 $A$ 和 $I^c$ 上的一致有界列 $C$，分别使 $[A]\Omega,[C]\Omega$ 离 $v$ 的范数误差小于 $\eta$。于是
$$
 \begin{aligned}
   \langle v,[T]v\rangle
       &\le 2\eta+\epsilon+
            K\lim_{\mathscr U}
               (\omega_I\otimes\omega_Z)(A^* T A),\\
    \lim_{\mathscr U}(\omega_I\otimes\omega_Z)(A^* T A)
       &\le 2\eta(2+\eta)+
          \|C\|_\infty^2 \lim_{\mathscr U}(\omega_H\otimes\omega_Z)(T).
 \end{aligned}
$$
确实，第二行在 $Z$ 上先取 $\omega_Z$ 切片，得到 $H$ 上的正收缩。把 $[A]\Omega$ 用 $[C]\Omega$ 代替，只付所写的向量误差，且 $C$ 与这份切片严格交换。由 (4) 最后一项为零。固定 $\epsilon,K$ 先送 $\eta$ 到零，再送 $\epsilon$ 到零，便有 $\langle v,[T]v\rangle=0$。按[原格支撑投影判别](../modular/contig.md#原格支撑投影)得到 (3)。

## 收到任意细的边界带

令 $I$ 为有限张轴向矩形的无重叠剖分，$\Gamma$ 为各矩形边的并，包含外边界。取一张固定有界开盒 $V$，$\overline I\subset V$，并设对所有充分小的固定 $u>0$ 有
$$
                \lim_{\mathscr U} I_\omega(I:V\setminus I^u)<\infty ,
$$
其中 $G^u$ 记 $G$ 的开 $u$ 邻域。阶梯形状可用[一格一格的比较](arc.md#一格能增加多少互信息)。将 $H_i$ 取为剖分各矩形四边内缩 $u$ 后的矩形，$Z=V\setminus I^u$。由 (3)，同一向量 $v$ 同时满足
$$
           v\in\bigcap_{u>0}\mathcal E(\Gamma^u\cup V^c).             \tag{5}
$$
在格点取整时可先用 $u/2$。此结论可再交于一切固定的矩形剖分。若上述条件对所有固定大盒成立，亦可同时交于所有这些 $V$。

令 $p$ 为[真空生成的物理空间](../modular/reset.md#真空生成的部分)的投影。对每一固定 $V$ 有 $p\le q_V$，这里用[远处的有界制备](../equality/physical.md#保持同一循环空间的局部制备)。故 (5) 的右侧也包含 $p$ 的像。又 $p\le q_I$，于是 $pv=p[X]\Omega$。原格配对中超出物理乘积的项，恰为
$$
  \langle [Y]\Omega,[X]\Omega\rangle-
           \langle p[Y]\Omega,p[X]\Omega\rangle
         =\langle [Y]\Omega,(1-p)v\rangle,                           \tag{6}
$$
其中 $(1-p)v$ 仍满足 (5)。对任意不接触的两侧都可分别作此限制。具体地，若 $Y$ 支在 $J\subset I^c$，则 (6) 右端还能将 $[Y]\Omega$ 换成 $q_J[Y]\Omega$，因为 $v\in\mathcal E(I)\subset\mathcal E(J^c)$。

(5) 控制的是复闭包。即使 $X$ 是收缩，靠越来越细的 $\Gamma^u$ 逼近 $v$ 时也没有同时得到算子范数的一致上界。故[薄环的互信息小量](thin.md)尚不能直接使 (6) 为零。
