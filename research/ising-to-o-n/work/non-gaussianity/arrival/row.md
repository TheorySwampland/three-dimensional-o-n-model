# 新增的交量不能集中在一个削弱块上

**研究推导，待复核。** 沿用[耗尽占用](exposure.md#三维占用)的三维最近邻球面、偶周期磁化率端点、固定有限 $N\ge3$、W 及纯牛顿可积纪录。取该页单轴普通截点实验或双轴传递标记实验并归一，只看 $X$ 轴。$\mathcal T$ 为 $X$ 段的定标占用，$\Phi_X$ 为当时实际磁场。在单轴实验可留一枚另一轴的对角回返。记[三份开边表](attachment.md#三份开边表)为 $F,O,\omega$，依次是削弱 FK、实际同号开边、原始同块偏置 FK。证明用 $F\subseteq \omega$ 的边缘，$O$ 只用块划分介于其间。

## 结论

给每个 $F$ 块 $A$ 以真实完整绝对值计算[普通磁测度](../plateau/permutation.md#普通磁端取样) $u_A$。$\eta_{l,z}$ 为给定非负光滑紧支近似单位，中心 $z$、半径 $l$。$H$ 取 $\omega$ 或 $O$，写 $A\sim_H B$ 表两块在 $H$ 中同块。对非负光滑紧支 $h$，令
$$
 \begin{aligned}
     J_{AB}^H(l,h)
         &=\tfrac12\mathbf1_{\{A\ne B,\ A\sim_H B\}}
             \int h(z)\,u_A(\eta_{l,z})u_B(\eta_{l,z})\,dz,\\
     J_A^H &=\sum_B J_{AB}^H,\qquad J^H=\sum_A J_A^H.
 \end{aligned}
$$
下文先送偶周期热力学极限和格距极限，再送 $l\downarrow0$，$l$ 可只取二进数。则有
$$
 \boxed{\quad
       J^\omega(l,h)\longrightarrow\mathcal T(h),\qquad
       \lim_{l\downarrow0}\limsup_R
          \mathbb E\sum_A J_A^H(l,h)^2=0 .
       \quad}                                                       \tag{1}
$$
第一式在任意相应共同极限中依概率成立，全部总量在迭代极限中有任意固定阶的一致矩界。因此任取固定 $k$，在 $(J^H)^k$ 的展开中只保留涉及 $2k$ 个互异 $F$ 块的项，余项的一阶均值趋零。事实上每次两项共用一个块至多给 $4\sum_A(J_A^H)^2$，其余因子用总量矩界即可。

## 局部平方和

用[同号平方和](physical.md#平滑读数)的记号，$J^\omega=W_l(\omega;h)-W_l(F;h)$。给定削弱资料及 $F$，真磁场由独立块号生成。给定原偏置表 $\omega$ 时则重新独立抽块号，得到磁场 $\Psi$。这里均可保留第三轴 $Z$ 的真实坐标、步列及削弱量。重抽号可在其它资料最后抽取，关于 $Z$、各轴绝对值和重抽磁场的边缘有[统一的密度矩](physical.md#标记处另取上界)。因此
$$
      P(\Psi)=D_X-D_Z+P_Z,\qquad
      P(\Phi_X)=D_X-D_Z+P_Z-\mathcal T.                              \tag{2}
$$
第二式是[步列可读的占用 (3)](exposure.md#三维占用)。两行右侧都可以在抽相应块号以前用格点资料逼近。具体以 $P_b(Z_R)$ 代 $P_Z$，以实际 $\mathcal T_R$ 代 $\mathcal T$，固定 $b$ 后作条件 Jensen，取格距极限再让 $b\downarrow0$。所有所需固定阶矩有界，$\mathcal T_R$ 的矩可用[密度 (1)](exposure.md#路径权)和真实时间高矩。对第一行只需给定共同资料时令 $\Psi$ 的块号独立，不要求实际 $\Phi_X$ 的块号在给出 $\omega$ 后仍独立。

由 (2) 和平滑平方的高斯误差得到 (1) 第一式和总量矩界。还需要一份小盒界。取固定紧区的一族边长 $r$ 的网格胞，取光滑非负单位分解 $\psi_{r,Q}$，每份支撑于相应胞的固定倍放大，$0\le\psi_{r,Q}\le1$。对每份 $h\psi_{r,Q}$，在格距共同极限中有
$$
  \left\|J^\omega(l,h\psi_{r,Q})-\mathcal T(h\psi_{r,Q})\right\|_p
                 \le C_{p,h}r^2\sqrt{l/r},\qquad 0<l\le r .
                                                                    \tag{3}
$$
确实 (2) 中的平滑平方误差在空间缩放后正是[普通平方逼近](root.md#各秩同时的交量)的 $O(\sqrt{l/r})$，窗的规范给 $r^2$。重抽场可用 Hölder，条件平均只减误差。这些界可在同一子列的可数读数上使用。

## 在布朗轨迹的管内

取 $r=l^{3/4}$，$\epsilon=1/100$。以下先在包含所有固定 $l$ 及所需有限读数的格距共同极限中论证。对给定 $l$，只需再保留有限个网格胞的 $J$ 读数、磁块质量的平方和及最大平滑块质量。因有固定阶矩界，这些联合子列总能取到，非负不等式也保持。

在覆盖 $\operatorname{supp}h$ 的上述格胞中，只留那些 $\psi_{r,Q}$ 的支撑与 $\operatorname{supp}\mathcal T$ 相交的项。以 $h_1$ 表它们乘 $h$ 后的和，$h_0=h-h_1$。所留项数几乎处处是 $O(r^{-2-\epsilon})$，由有限时长的布朗轨迹在任意小于 $1/2$ 的指数下 Hölder 连续得到。对所有 $O(r^{-3})$ 个胞取 (3) 的最大值，用 $p$ 足够大，其二阶范数至多 $C r^{2-\epsilon}\sqrt{l/r}$。而 $\mathcal T(h_1)=\mathcal T(h)$。因此
$$
                 J^\omega(l,h_0)\longrightarrow0
                                  \quad\text{依概率}.                \tag{4}
$$
这里仅在**保留的胞**上累加误差，得到 $O_{\Pr}(r^{-2\epsilon}\sqrt{l/r})=o_{\Pr}(1)$。对其余胞只用总量收敛和正性。

取光滑 $0\le\chi\le1$，在 $h_1$ 支撑的 $C_\eta l$ 邻域等于一，支在所留格胞的固定倍放大并内。$C_\eta$ 至少为母窗支撑半径。对每个 $l$，$\chi$ 可从有限张预定窗中按 $\mathcal T$ 的支撑选出。几乎处处
$$
                         |\operatorname{supp}\chi|
                                         \lesssim r^{1-\epsilon}.
$$
记 $H_l$ 为大块 $\omega$ 在固定紧盒中平滑磁质量 $u_C(\eta_{l,z})$ 的最大值，对中心 $z$ 也取上确界。则
$$
      \sum_A J_A^\omega(l,h_1)^2
           \le C_h H_l^2\sum_A u_A(\chi)^2,\qquad
                 H_l=O_{\Pr}(l^{-1/2-\epsilon}).                    \tag{5}
$$
第一式是有限图不等式，按有限张确定窗取限。第二式只须用 $O(l^{-3})$ 个格点中心的稍大非负包络窗；其块质量平方和由重抽号后的磁平方按条件 Jensen 控制。各固定 $p$ 阶下对应单块最大质量范数为 $O_p(l^{-1/2})$，再对网格取并即可。

最后，给定 $\mathcal T$，(5) 中 $\sum_Au_A(\chi)^2$ 的均值为
$$
               G(\chi,\chi)\le C|\operatorname{supp}\chi|^{5/3}.
                                                                    \tag{6}
$$
先对每张确定窗，在格点乘 $\mathcal T_R$ 的任意有界连续测试。由独立削弱块号，平方和可换成实际磁平方。格距极限中实际磁场与 $\mathcal T$ 独立，故得条件均值；对有限张窗可以依 $\mathcal T$ 选择。上界可直接把核在任一中心的积分按半径 $|\operatorname{supp}\chi|^{1/3}$ 分开得到。

由 (5)、(6) 及条件 Markov 不等式，管内的行平方和为
$$
             O_{\Pr}(l^{-1-2\epsilon}r^{5(1-\epsilon)/3})
                                    =o_{\Pr}(1).
$$
管外用 (4) 的总量平方。总量高矩保证行平方和一致可积，因此得到 (1) 第二式。$O$ 表的每一行由 $\omega$ 表的同一行上控，不须给它的符号另加独立性。
