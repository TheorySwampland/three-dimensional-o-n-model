# 纵场路的预删和局部硬端

**原格推导，待复核。** 在有限铁磁 XY 图上，$q_i\in[0,1]$ 是平方振幅，$X_i+\mathrm iY_i=\sqrt{q_i}e^{\mathrm i\theta_i}$，键、纵场 $h\ge0$ 及读数均带实际振幅。写 $Z_q(h)$ 为配分函数，$D_q(h)=Z_q(h)/Z_q(0)$。用[真实横向路](../arm/vacuum.md#记号与抽路)的单分量单位
$$
       \mu^q_{xy,h}(1)=K_h^q(x,y)=\langle Y_xY_y\rangle_{q,h},
       \qquad K_h^q(x,h)=m_h^q(x).
$$
端点允许任意非负权。$G^q=2K_0^q$。略去上标时取初图。以下先给[带场随机削弱](../arm/damping.md#有场的随机削弱)保留删除记录的版本，再把命中一盒的代价改成一荷硬端的代价。

## 在真实场中预删

在[条件真空圈](../winding/soup.md#保留和删去的条件律)以外加入纵场腿之间的开路。每一条开路按两个端点 $i,j$ 有序计入，步列 $i=x_0,\ldots,x_n=j$ 的裸测度为
$$
              \frac{h_i h_j}{4}
                  \prod_{k=1}^n \frac{J_{x_{k-1}x_k}}2
                  \prod_{k=0}^n dt_k ,
                  \qquad t_k>0 .
$$
包括同点零步项，$J$ 未吸入振幅。确实[绝对时间密度 (3)](../../os/vector/suffix.md#时间密度)对一条实色路给 $1/2$，两枚场腿不计先后再给 $1/2$。展开场后若共有 $n'$ 条路径，另有共同的 $1/n'!$。由[先抽场路](../pole/unmarked.md#先抽场路)，给出这些开路后的余表上取零场条件真空即可。故两类裸测度都乘同一个 $e^{-m\cdot T}$ 后，可先取两个独立 Poisson 表再条件于合计时间 $q$，其中 $m$ 足够大以保证非零步圈及开路强度有限。总时间的密度正比于 $e^{-m\cdot q} Z_q(h)$，由场路展开与零场的时间密度卷积即得。零步圈给每点独立的参数一 Gamma 余量，可在指定正 $q$ 上作此条件化。初值为零的点先去掉。

取有限非负时间剂量 $v$，每一条圈或开路独立以 $1-e^{-v\cdot T}$ 的概率删除。记删去的对象表为 $\mathcal D$，其总时间为 $D$，$q'=q-D$。给出 $\mathcal D$，其余对象在 $q'$ 上仍服从**同场**条件律。对任一非负函数 $\Psi(\mathcal D)$ 及指定配偶的横向路读数 $F$ 有
$$
 \boxed{\quad
    E_{q,h}\!\left[\Psi(\mathcal D)\int F\,d\mu^{q'}_{xy,h}\right]
     =\int F e^{-v\cdot T} E_{q-T,h}\Psi(\mathcal D)\,d\mu^q_{xy,h}.
       \quad}                                                       \tag{1}
$$
$F$ 只读指定路的步列和各次停留。可同时指定有限多对，此时 $T$ 为这些指定路的合计时间。

事实上，独立标记后保留表的指数参数为 $m+v$，所以给出 $\mathcal D$ 和初始总时间就得到所说的条件律。删去表的积分权除各自的裸测度、删除概率和排列阶乘外，恰为
$$
              e^{-v\cdot(q-D)}\frac{Z_{q-D}(h)}{Z_q(h)} .
$$
指数 $m$ 只给合计时间上的公共因子。插入指定配偶的路后，配分比的分子换成 $Z_{q-D-T}(h)$，超出预算取零。分开指数 $e^{-v\cdot T}e^{-v\cdot(q-T-D)}$，得到 (1)。若只需 $\Psi=1$ 的式子，可直接用前引带场随机削弱。

回到三维最近邻自由 XY 于 $\beta_\chi$，假设[标准柱曲率界 H](../../os/vector/twist.md)。允许任意删弱原格边及振幅。$B=Q_l(c)$，$Q_l$ 为最大模半径 $l$ 的盒。若 $v$ 支在 $Q_{C_0l}(c)$ 外且 $h$ 支在 $Q_{8l}(c)$ 外，$C_0$ 取充分大固定数，令 $\mathcal U_B$ 为删去表未碰 $B$，则
$$
  \boxed{\quad c_*\int F e^{-v\cdot T}d\mu^q_{xy,h}
       \le E_{q,h}\!\left[\mathbf1_{\mathcal U_B}\int F\,d\mu^{q'}_{xy,h}\right]
       \le\int F e^{-v\cdot T}d\mu^q_{xy,h}.
       \quad}                                                       \tag{2}
$$
确实在 $q-T$ 上先要求所有场腿间的开路均避开 $B$。[场路保护 (1)](../wire/field.md#完整格块的保护)及 H 给一致正常数。在扣去全部场路的余表上，按[真空圈保护 (1)](../fractal/protect.md#单色连通上界)，没有圈同时碰 $B$ 和 $v$ 的支撑的概率至少 $1/2$。两个要求已保证 $\mathcal U_B$。此处只在证明概率下界时先给全部场腿，(2) 左侧对应的预删图保留原纵场。常数不依赖两种剂量大小。

## 一荷硬端的费用

再假设[非零全格距磁极限 W](../normalization.md)。取
$$
 g_r=a_r^2=G_\infty(0,r e_1),\qquad
 M_1(r)=1\vee\sup_{G,x}
                      \frac{a_r m_{Q_r}(x)}{G(x,F_r)},\qquad
                    M_{\le R}=\max_{1\le r\le 1\vee\lfloor R\rfloor}M_1(r).
$$
$G$ 在 $Q_{4r}$ 完整，外部允许任意原格删弱，$x\notin Q_{3r}$，$F_r$ 为 $Q_{3r}$ 均匀概率，$m_{Q_r}$ 读取该盒全钉正。只取分母非零的图，分母为零时分子也为零。此处与[原一荷界 (2)](../wire/hard.md#结论)完全同域，固定半径常数有限。下文使用平移后的同一记号。

设 $J=Q_r(c)$，$B=Q_{8r}(c)$ 内完整，$x\notin Q_{3r}(c)$，$h$ 支在 $Q_{64r}(c)$ 外，$v$ 支在 $Q_{8C_0r}(c)$ 外。命中 $J$ 包括首尾。则
$$
 \boxed{\quad
   \int\mathbf1_{\{\gamma\cap J\ne\varnothing\}} e^{-v\cdot T}\,d\mu_{xh,h}
     \le C\,\frac{M_1(r)}{a_r}
                       \int e^{-v\cdot T}\,d\mu_{x F_r,h}.
       \quad}                                                       \tag{3}
$$
关键是右侧仍为原场的真实横路。耦合已因读完别的路而削弱时，只需 $B$ 未动且场支仍分离。以下先令 $v=0$。

在 $J$ 上增加 $u=\lambda\mathbf1_J$，$\lambda>0$。由[逐路的增场因子](../screening/layer.md#在一层内逐窗加场)，$\mu_{xh,h+u}\le\mu_{xh,h}$。对命中 $J$ 的每条路，至少一处的实际振幅严格减少，故增场因子在 $\lambda\to\infty$ 时趋零。这里可在固定有限图用 $\lambda^{-1}\log Z_p(h+u)\to\sum_{i\in J}\sqrt{p_i}$，$p$ 为任一平方振幅表。由 Ward 与磁化单调性，
$$
 \begin{aligned}
    K_h(x,h)-K_{h+u}(x,h)
      &=m_h(x)-m_{h+u}(x)+K_{h+u}(x,u)\\
      &\le K_{h+u}(x,u).
 \end{aligned}                                                     \tag{4}
$$
因此命中量至多为末项的下极限。以下只对接新增场的这一项作比较。

## 先给一条接新增场的横路

记初表仍为 $q$，给真实横路 $x\to u$ 后余表为 $p=q-T$。由[两组同向场的混合压强 (1)](../../lee/phase/angle.md#定理)及两组端的分离，
$$
        D_p(u)\ \le\ \frac{Z_p(h+u)}{Z_p(h)}\ \le\ C D_p(u)
$$
对所有 $p\le q$ 成立。确实混合曲率可由 Rayleigh 比较及 H 对所有这些表统一上盖。因此
$$
      K_{h+u}(x,u)\le C\int
                   \frac{D_p(u)}{D_q(u)}\,d\mu^q_{xu,h} .          \tag{5}
$$
给出该路后，在 $p$ 上以 $h$ 抽全部场腿间的路，事件 $\mathcal E_B$ 表示它们全避开 $B$。记这些场路的总时间为 $D'$。这时 $P_{p,h}(\mathcal E_B)\ge c>0$，且在事件上
$$
                  D_p(u)\le C D_{p-D'}(u).                         \tag{6}
$$

为证 (6)，取 $J$ 与 $B$ 之间的分隔面 $S=\partial Q_{6r}(c)$。在 $p$ 图中把 $S$ 外所有边删去，保留 $S$ 上及其内部的边，所得内图记为 $U$。两表在内图完全相同。由 Ginibre，$D_{p-D'}(u)\ge D_U(u)$。给定 $S$ 上各角后，内核为同一个内核。由[任意角与全对齐比较](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，$D_p(u)$ 至多为 $U$ 中 $S$ 全钉正后的同一指数均值。相对 $D_U(u)$ 的比值是 $U$ 中两组同向场的混合压强取指数并把 $S$ 的场送到硬端，仍由 H 统一上盖。若某处振幅为零可先在边与读数中吸入振幅，然后把角作为单位角固定。此证允许已读横路穿过 $B$，不假设 $p$ 在 $B$ 完整。

在 (5) 中按 (6) 及 $D_{q-D'}(u)\le D_q(u)$，可把比值用
$$
 C E_{p,h}\!\left[\mathbf1_{\mathcal E_B}
                   \frac{D_{p-D'}(u)}{D_{q-D'}(u)}\right]
$$
上盖。将抽路次序对换，先抽 $h$ 的全部场路，置 $q_*=q-D'$。按[先抽场路 (1)–(2)](../pole/unmarked.md#先抽场路)及真实横路配分比，
$$
 \begin{aligned}
 K_{h+u}(x,u)
   &\le C E_{q,h}\!\left[\mathbf1_{\mathcal E_B}
           \int \frac{D_{q_*-T}(u)}{D_{q_*}(u)}
                                           d\mu^{q_*}_{xu,0}\right]\\
   &= C E_{q,h}\!\left[\mathbf1_{\mathcal E_B}m^{q_*}_u(x)\right] \\
   &\le C\,\frac{M_1(r)}{a_r}
                E_{q,h}\!\left[\mathbf1_{\mathcal E_B}G^{q_*}(x,F_r)\right]
    \le 2C\,\frac{M_1(r)}{a_r}K_h(x,F_r).
 \end{aligned}
$$
换序在带有两组路径的联合正积分中作，因而比值可读两组时间。事件上 $B$ 完整，才可将新增场增到 $J$ 硬端并用 $M_1(r)$。最后放开保护恢复原场。(4) 送极限即得 $v=0$ 的 (3)。

对一般 $v$，以 (2) 先保护 $B$，在每张保留图上用已证的 (3)，最后放开保护后按 (1) 送回 $x\to F_r$ 路。这个证明从未要求 $K_h^q$ 对每份削弱图单调。
