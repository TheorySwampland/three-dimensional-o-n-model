# 带场的精确合并式与小窗

**研究推导，待复核。** 在[整体合并](merge.md)中保留真实同号磁矩。零场普通桥的相应恒等式见[开边增量](../row/join.md#有限图)。以下是两端都是纵场标签、真实余图仍有纵场的情形。

## 两种实际配偶

在任意有限铁磁单位圆图上写 $h=u+v\ge0$，$u,v$ 各自非负，$M(f,g)=\langle z_f z_g\rangle_h$，$z=X+\mathrm iY$。对任意非负权 $f,g$，用[余簇、原簇和差量](merge.md#余簇和原簇之差)，记 $H_C=\sum_{i\in C}h_i |Y_i|$。以 $\mu_{hh,h}$ 表两端都取全场的有序横向路测度。则
$$
 \boxed{\quad
  \int D_{fg}\,d\mu_{hh,h}
       +2 E\sum_{C\ne C'}H_CF_C H_{C'}G_{C'}
                       =2M(f,g).
 \quad}                                                            \tag{1}
$$
不带条件记号的 $E$ 指未插入的原横向 FK 表。第一项也含同一余簇内由绝对值增大造成的增量。

事实上，$\langle Y_h^2Y_fY_g\rangle_h$ 按公平簇号展开为
$$
        E[S_{hh}S_{fg}]+2 E\sum_{C\ne C'}H_CF_C H_{C'}G_{C'} .
$$
若按实颜色的标号配偶展开，两枚 $h$ 腿互配的项恰为
$\int K_{p,h}(f,g)\,d\mu_{hh,h}$。其余两种配偶的权各是 $M(f,g)$。因为两根同号显式腿不能直接配对，只能各接到一根独立编号的第一色场腿，配对的两条路改成横色，恰为上述两种配偶之一。场腿的选择数与指数分母相消。也可在 $\langle X_f X_g-Y_fY_g\rangle_h$ 中直接消去互配项。各式允许位置重合。由原表按 $S_{hh}$ 改权，前式第一项即 $\int E_*S_{fg}\,d\mu_{hh,h}$，相减即为 (1)。

$D_{fg}$ 非负，逆读实际路径保留余振幅，两类异端项均有同一积分。因此取 $\mu=\mu_{uv,h}$ 就有
$$
           \int D_{fg}\,d\mu\le M(f,g)\le m_fm_g .                   \tag{2}
$$
设 $P(f,g)=\langle s_f\cdot s_g\rangle_h$ 为带场点积，$P^p,M^p$ 在末余图计算并计入振幅。由 Ginibre，$P-P^p$ 及 $M-M^p$ 非负。[显式腿接场的费用](../wire/marker.md#逐个标签的费用) (1)、(2) 对有序全场的积分各给 $2M(f,g)$。同样对两个异端方向求和，有
$$
      \int [D_{fg}+(P-P^p)(f,g)+(M-M^p)(f,g)]\,d\mu
                              \le 3M(f,g).                        \tag{3}
$$
这并未使用带场横向二点的逐路单调性。

## 给定已读两端

允许从两头按已有记录选择方向继续读。开始可先给出两个实际端头，只有已付的停留和走过的边才加入记录 $\mathcal F_n$，不预读下一次停留。两段已读支撑和当前活动端的并为 $S_n$，余振幅为 $p_n$，记 $K_n=K_{p_n,h}$。可将结束后的状态冻结。先给定 $\mathcal F_n$，另取余振幅图中的真空横向 FK 表，仍保留纵场 $h$。将 $S_n$ 全接起，按[较小补开](contact.md#只保留递增的补开)的规则补边，此次用 $p_n$。写 $\widehat S^n_{fg}$、$\widehat M_f^n$ 为这份辅助图上的同簇量和根簇量，用
$\sqrt{1-p_n(i)^2+p_n(i)^2 q_i^2}$ 计权，记其期望为 $E_n^0$。有
$$
 \begin{aligned}
 K_n(f,g)&\le E_n^0\widehat S^n_{fg}
      \le \mathbb E[S_{fg}\mid\mathcal F_n]\\
 &\le K_n(f,g)+
      \mathbb E[D_{fg}+(M-M^p)(f,g)/2\mid\mathcal F_n],\\
 E_n^0\widehat M_f^n\, E_n^0\widehat M_g^n
       &\le\mathbb E[M_f M_g\mid\mathcal F_n] .                      \tag{4}
 \end{aligned}
$$
这里 $\mathbb E$ 先按 $\mu/\mu(1)$ 读完整贯穿再作原表补开，假定 $\mu(1)>0$。

说明[两头读桥](../row/prefix.md#有限图的条件比较)在正场下的改动。由[横路的实际抽法](../arm/vacuum.md#记号与抽路)，已读段抽掉以后，余图的纵场副本保留，纵场、普通边及读数均带当前振幅。给定两段后，余下实际桥的两个活动端为 $a,b$，补开以前的横向 FK 余表相对真空按
$$
       \frac{p_n(a)q_a\,p_n(b)q_b
                      \mathbf1_{\{a\leftrightarrow b\}}}{K_n(a,b)}
$$
改权。这一步是按横向标号的奇偶约束求和，纵色场腿不参加横色奇偶。两个活动端已在同一簇，已读路径边均开，故此时接起 $S_n$ 是允许的。改权递增。已读停留的平方份额只加回横色，额外独立补开机会至少包括上面较小图所需的各位。由横振幅、开边和独立位的正关联即得前两项比较和末式，末式还在辅助表中先用了正关联。结束时直接用完整路径补开即可。最后
$$
 K_{p,h}-K_n=\tfrac12(P^p-P^{p_n}+M^{p_n}-M^p)
                         \le\tfrac12(M-M^p)
$$
逐点成立，因 $p\le p_n\le1$。按完整路径再取条件期望即得 (4) 余下的上界。

## 任意两个小窗

取[无界纪录](merge.md#任意逐壳选择)的全部条件，包括单侧齐次场输入。置 $J=T^{1/3}$，$s=\lfloor c_*\lfloor R/J\rfloor\rfloor$，取 $c_*$ 固定充分小。仍在放大横截面半径 $r\ge R$ 的自由柱上。设 $1\le t\le s$，$10\le L\le R/(100t)$ 为整数。一对边长 $t$ 的格网小盒 $f,g$ 均取均匀概率，柱外权丢弃。要求首盒接触预定中面，后盒与它的距离在 $[Lt-4t,Lt+4t]$，在这一范围内允许所有候选。记所成的确定窗对表为 $\mathcal B$。固定
$$
       0<\delta<\Delta,\qquad 0<\alpha<D_2-2\Delta .
$$
在 $\mu/\mu(1)$ 下，除去概率至多
$$
    \boxed{\quad
        \frac{C_{\alpha,\delta}}{\lambda J}
        (s/t)^{2-2\delta}L^2
                       \min\{1,(Lt/s)^\alpha\}
             \quad}                                                 \tag{5}
$$
的例外，对所有时刻、所有 $(f,g)\in\mathcal B$ 同时有
$$
        E_n^0\widehat M_f^n\, E_n^0\widehat M_g^n
                       \le C_\delta a_t^2 (L^{-2\delta}+\lambda)
                           \qquad(\lambda>0).                        \tag{6}
$$
策略预先给出，时刻和窗对可在看完整条路后选。

确实在 $Lt$ 至多为 $s$ 的一个小固定倍时，[内区同号裂腿](packing.md#适用区域)给
$$
        M(f,g)\le C a_s^2(Lt/s)^\alpha .
$$
其它距离直接用 $m_fm_g\lesssim a_s^2$。格网窗对数至多 $C(r/t)^2 L^2$。置
$$
       Z=\sum_{(f,g)\in\mathcal B}D_{fg}.
$$
用 (2) 除以 $\mu(1)\gtrsim (r/R)^2J^3$，再用 $a_s/a_t\lesssim_\delta(t/s)^\delta$，得 $\mathbb E Z/(\lambda a_t^2)$ 不超过 (5)。对非负鞅 $\mathbb E[Z\mid\mathcal F_n]$ 用极大不等式。每对 $(f,g)$ 的 $K_{p,h}(f,g)$ 无条件地以全格零场核上盖，至多为 $C_\delta a_t^2 L^{-2\delta}$。于是由 (4) 末式及整路给定后的 $E_* M_fM_g\le K_{p,h}(f,g)+D_{fg}$，同时得到 (6)。若把 $Z$ 改为 (3) 左侧被积量的同类和，仍有 (5)，且 (4) 中带原、余图之差的误差项也同时至多 $C\lambda a_t^2$。

特别对 $0\le\zeta<1/(2-D_2)$，在所有 $sJ^{-\zeta}\le t\le s$ 的二进格长及 $t=s$ 上，可取 $L=\lfloor J^\rho\rfloor$、$\lambda=J^{-\rho}$，某一固定 $\rho>0$，使 (5) 求和仍按 $J$ 的负幂消失。因为
$$
     (s/t)^{2-2\delta}\min\{1,(Lt/s)^\alpha\}
                 \le L^\alpha J^{\zeta(2-2\delta-\alpha)} ,
$$
先让 $\delta,\alpha$ 足够接近上端，再取小的 $\rho$。这里用候选层数为 $O(1+\log J)$。不需假设 $s$ 对 $J$ 有任何幂上界。
