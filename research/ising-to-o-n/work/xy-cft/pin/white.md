# 两端各自完整的逐点白表

**原格定理，研究推导待复核。** 沿用[一只小盒的整张白表](mirror.md)的三维 $\beta_\chi$ 自由 XY、非零全格距磁极限 W、$r,R,D$ 和真面 $X$。两端 $A,B$ 同在正开半空间，分别距真面至少 $cr,cR$。$Y_A,Y_B$ 都读逐点独立的完整白表，
$$
       Y_A=(\sqrt{\lambda_x}s_x+N_x)_{x\in A},\qquad
       Y_B=(\sqrt{\mu_j}s_j+N'_j)_{j\in B},\qquad
        0\le\lambda_x\le T/X_r,\quad 0\le\mu_j\le T/X_R .
$$
系数确定，噪声在所有位置与报告之间独立。允许再给同侧固定有限组同规格的报告 $U$，每组只要求距真面有其自身半径的正比例。它们的位置可重合，也可以在两端之间。$T$ 及组数在取常数时固定。记
$$
  d_{X,U}=\|\mathcal L(Y_A,Y_B\mid X,U)
                -\mathcal L(Y_A\mid X,U)\otimes
                         \mathcal L(Y_B\mid X,U)\|_{\rm TV},
  \qquad b=\frac{a_D^2}{a_r a_R}.
$$
则
$$
 \boxed{\quad
           \|E[d_{X,U}\mid X]\|_2
                         \le C_T b\sqrt{1+\log_+(1/b)} .
       \quad}                                                       \tag{1}
$$
不含 $U$ 时即真面上的二阶范数。还允许**不取真面**，此时左侧是 $E d_U$，各盒不受半空间或离面条件限制。两版的右侧均至多为 $C_{T,\epsilon}(rR/D^2)^{\Delta-\epsilon}$。这里不需要柱曲率、正边界单臂或单盒恢复。控制的是全部回答的联合律，没有先对两个测试分别取最优。

## 在第二端沿精度扩大

写 $H=(\sqrt{\mu_j}s_j)_{j\in B}$。令 $Y_t=tH+W_t$，$0\le t\le1$，$W$ 为独立标准布朗运动。记 $P_t$ 为给定 $X,U,Y_t$ 的正半图后验，$P_t^+$ 为再给 $Y_A$ 的版本。置
$$
     w_t=E[|P_t^+ H-P_t H|\mid X,U,Y_t],\qquad
     k_t=\|\operatorname{Cov}_{P_t}(H,H)\|_{\rm op}^{1/2}.
$$
用[同一事件的鞅插值](vector.md#整张表的同一事件)。具体地，令 $\nu_s$ 为 $Y_A$ 在给定自旋后的私有核，联合事件指标 $f(y,z)$ 可由 $X,U$ 选择。取
$$
     F_t(y,z)=E[f(Y_1,z)\mid X,U,Y_t=y].
$$
按一维方向求导，卷积项及后验权项分别由 $C(1-t)^{-1/2}$ 及 $k_t$ 上盖。后一项是一个模一函数与 $H$ 的条件协方差向量，对任意单位方向用 Cauchy 即可。因此
$$
             \sup_z|\nabla_y F_t(Y_t,z)|\le C(1-t)^{-1/2}+k_t .
$$
鞅乘积 $\int F_t(Y_t,z) P_t(\nu_s)(dz)$ 的漂移为
$$
   \int \nabla_y F_t(Y_t,z)\cdot
                      P_t[(H-P_tH)\nu_s(dz)].
$$
这里向量测度的变差正是 $w_t$，由 $Y_A$ 的条件密度公式即得。故从时刻零的边缘积到时刻一的联合事件概率有
$$
       E[d_{X,U}\mid X]
          \le\int_0^1 E[((C/\sqrt{1-t})+k_t)w_t\mid X]\,dt .        \tag{2}
$$
先用有限分箱，最后放大到可数生成代数，如所引证明。这里从未在 $B$ 各格先分别取模相加。

## 第一个量的平方费用

把 $X,U,Y_t$ 看成[换中心 (3)](mirror.md#用两次后验共同换掉一个均值)的已有资料，其中 $Y_t$ 对应点强度 $t\mu_j$。对读数 $G=H$ 使用该式。由于每个坐标单独同它的镜像相接，给出的端点只有 $j,\vartheta j$。用[普通开迹](../../continuity/real-wick.md#被标记的一条路)得到
$$
      w_t^2\le 8 Z \sum_{j\in B}\mu_j K^\circ_{j,\vartheta j}(\pi).
$$
$Z,\pi$ 仍只用第一端的新增镜像边。以 $p$ 为 $U,Y_t$ 相对纯噪声的联合条件密度，在 $X$ 给定时对 $p w_t$ 用 Cauchy。按[首末新增边比较 (4)–(5)](mirror.md#第一和最后一条新增边)，
$$
      E(E[w_t\mid X])^2\le C_T
          \sum_{j\in B}\mu_j \mathcal B_A(\delta_j)\le C'_T b^2 .    \tag{3}
$$
最后使用 $\mathcal B_A(\delta_j)\le C a_D^4/a_r^2$ 和 $\sum\mu_j\le C/a_R^2$。因 $p$ 随平方一起进入积分，$B$ 端与 $U$ 的镜像边只在余图中出现。允许标记路走这些边将失去所需的远距因子。

## 均匀矩与对数

在给定 $X$ 后，用 $Q$ 表再给 $U,Y_t$ 或多给 $Y_A$ 的任一后验。从 $Q$ 中独立抽两份，记 $H,H'$ 为这两份的信号。对两个选择都有
$$
                 E\left[(Q\otimes Q)e^{|H\cdot H'|}\right]\le C_T .
                                                                    \tag{4}
$$
为直接核实，令 $\rho$ 为只给 $X$ 的正侧先验，$L_y$ 为全部其余已用报告的联合似然，$p=\rho L_y$。在 $\rho\otimes\rho$ 上，按真实报告平均后的双抽样密度为
$$
    q(s,s')=\int L_y(s)L_y(s')p^{-1}\,d\gamma(y)
             \le e^{O/2}\left(\int L_y(s)L_y(s')p^{-2}d\gamma(y)\right)^{1/2}.
$$
$O$ 是该组报告的同位重叠，根内因子按 $\rho\otimes\rho$ 积分为一。于是 (4) 的左侧至多为 $(E\exp(O+2|O_B|))^{1/2}$，其中 $O_B=H\cdot H'$。给定 $X$ 后的两份原样本拼成真正镜像图。各组的绝对重叠指数矩由[同场镜像 (7)](../channel/overlap.md#同场镜像)及平移反射比较一致有界。无真面时用两份独立图。这里未用报告密度的负矩。

在每份 $Q$ 上有
$$
    |QH|^2\le (Q\otimes Q)|H\cdot H'|,\qquad
    \|\operatorname{Cov}_Q(H,H)\|_{\rm op}
      \le \|Q(HH^{\mathsf T})\|_{\rm HS}
      =\left((Q\otimes Q)|H\cdot H'|^2\right)^{1/2}.
$$
故对 $p\ge4$，由 Jensen 和 (4)
$$
                   \|w_t\|_p+\|k_t\|_p\le C_T\sqrt p .             \tag{5}
$$
这里是实际联合概率下的范数，与表维数无关。对 $w_t$ 同时用了两份后验的均值。

取 $m\ge2$，对 $E[k_t w_t\mid X]$ 先在条件平均内、再对 $X$ 用 Hölder，得
$$
 \begin{aligned}
    \|E[k_t w_t\mid X]\|_2
      &\le\|E[w_t\mid X]\|_2^{1-1/m}
                    \|E[k_t^m w_t\mid X]\|_2^{1/m}\\
      &\le C_T\, b^{1-1/m}\sqrt m .
 \end{aligned}
$$
第二行用 (3) 及 $\|k_t^m w_t\|_2\le\|k_t\|_{4m}^m\|w_t\|_4$。取 $m=2+\log_+(1/b)$，由 (2) 的可积因子得到 (1)。对全格按[真面预测的传递](../screen/fold.md#无限整面的读法)对固定有限分箱作，再细化分箱。无真面时所有 A、B、U 的信号均可放在同一张图上，独立两份原样本承担相同的镜像计算。

## 配在一张小片表上

令 $r=\lfloor h L\rfloor$，$R\asymp D\asymp L$。取 $O(h^{-2})$ 个小片，允许每片各选真面及另一端，均符合上文的相对余量。若 $D_J=E[d_{X,U}\mid X]$ 为每片对应的条件费用，$A_J\ge0$ 任意且 $\limsup_{L\to\infty}E\sum_J A_J^2\le C h$，则
$$
       \limsup_{L\to\infty} E\sum_J A_J D_J
                \le C_T h^{\Delta-1/2}\sqrt{1+|\log h|}.            \tag{6}
$$
因为对每个固定 $h$，上文的 $b$ 在取极限后为 $O(h^\Delta)$。对片和样本一起用 Cauchy 即得。这里 (6) 的近端费用可使用任意真记录，但 $D_J$ 仍要先平均 $U$。本页未估计组数随 $1/h$ 增大的已有资料费用，也未从两端这些逐点白表恢复任意的真角标签。
