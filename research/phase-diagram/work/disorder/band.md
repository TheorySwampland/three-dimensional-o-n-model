# 圆周磁化的对数水平带

研究推导，待复核。给两个参数逐项有序的易轴 XY 图。比较某一点在两图的磁化。当图的总改动至多是原磁化对数的常数倍时，新磁化仍至多为原磁化的某个正幂。证明用磁化在两图间的**比值**分层，分层随参数和全部位置的磁化一起变化。

## 结论

有限简单图上取单位圆自旋，$X_i=\cos\theta_i$。原图的指数为
$$
           \sum_{ij}K_{ij}\cos(\theta_i-\theta_j)
                 +\sum_i(u_iX_i^2+h_iX_i).
$$
第二图将参数 $p=(K,u,h)$ 换成 $p+\Delta$，$\Delta\ge0$。普通边的支撑相同，已有边 $K_{ij}>0$。$u_i\ge0$，各点场 $h_i>0$。所有参数有同一个上界，允许普通边强和场强任意接近零。以下用系数下标 $e$ 同时枚举普通键、自环和场，将场视为通到鬼点 $\partial$ 的边。置
$$
 B_e=\begin{cases}
       1+|\log p_e| & e\text{ 为普通键},\\
       1+\log(1+\Delta_e/p_e)&e\text{ 为场},\\
       1 & e\text{ 为自环},
     \end{cases}\qquad
 S=\sum_e\Delta_e B_e .
$$
对 $0\le t\le2$，记 $m_i(t)$ 为 $p+t\Delta$ 时的单点均值 $\langle X_i\rangle$，$m_\partial(t)=1$。再记
$$
  U_e=\begin{cases}
      \Delta_e/(p_e+\Delta_e)& e\text{ 为普通键或场},\\
      \Delta_e & e\text{ 为自环}.
      \end{cases}
  \qquad
  S_*=\sum_e U_e B_e^2.
$$
对任意指定点 $o$，写 $L=-\log m_o(0)$。则对每个 $C_0<\infty$ 存在 $c>0$、$L_0<\infty$，只再依赖参数上界，使
$$
       \boxed{\qquad L\ge L_0,\quad S_*\le C_0 L
                        \quad\Longrightarrow\quad
                     m_o(1)\le m_o(0)^c .\qquad}                     \tag{1}
$$
这里要求的是带相对改动的 $S_*$。只用绝对改动的 $S$ 不进入最后假设，$S\le C S_*$。本页不声称常数 $c$ 关于 $C_0$ 有幂次下界。

## 读一条带标记的路

记原图和某个增强图分别为 $P,H$，$H=P+t\Delta$，$1\le t\le2$。用 $m_i^P,m_i^H$ 及 $G_{ij}^P,G_{ij}^H$ 记相应的单点磁化和未截断单轴二点。由余弦 Ginibre 及给定 $|X|$ 后的符号 Ising，
$$
       0\le G_{ij}m_j\le\langle X_i X_j^2\rangle\le m_i,\qquad
       m_i\ge c h_i,\qquad G_{ij}\ge c K_{ij}\quad(i\sim j).        \tag{2}
$$
末两条只保留单点场、单条边。$\cos\theta_i\cos\theta_j$ 及 $X_i^2$ 都是非负系数余弦和。

采用[单图前段](obstacle.md#单份路径的权)及[圆周单图](plane.md#磁化率)的实坐标配对。单个 $X_o$ 通到场腿，沿路普通边全取 $X$，自环两端可区分。把每种键按原有和新增两类着色。在源路上，一次指定走过某条新增边 $ij$ 并指定方向，取出相应副本后系数为 $t\Delta_{ij}$。自环只多一个方向选择因子二。场腿同样给 $t\Delta_i$，视为最后一步，终点的余磁化取一。

下面反复使用一种上界。从这条路上依次标记一两步，去掉标记的普通边或自环，路径断成若干段。首段和中段以单轴二点估计，末段通到场腿，以单轴磁化估计。若某一段要求全程只用 $P$ 中的项，包括可能的最后一枚场腿，就可以用 $P$ 图的二点或均值；不限制的一段用 $H$ 图。如果实际增强只用了 $t\Delta$ 的一部分，这个上界仍成立。

具体地，每段保留两端时间，逐段积分；若接下去仍有段，则已有时间留下的剩余半径逐点在 $[0,1]$，用它乘相应作用的每个自旋，后段外腿也各多相应的半径因子。对一段本身，按步列和时间展开以后的真空因子是余半径的配分与初始配分之比。该比值随初始任一参数增加而不增，因为对数导数是削弱图乘额外半径后的余弦均值减原均值。若本段不用新增项，就能先把这些项在真空比中删去。再取遍这一段，二点中只保留两腿直连的部分，至多为完整未截断二点；单腿到场的和恰为磁化。最后由 Ginibre 去掉开始本段时的半径削弱。上估时从最后一段往前使用这些统一界，故不要求段间独立。相邻两标记之间的零步段也有同一界。

由同一标记规则还得到
$$
              0\le\Delta_e\partial_{p_e}\log m_o(H)\le C U_e.       \tag{3}
$$
这里 $\partial_{p_e}$ 指对当前图该参数的微分。先略去微分路径真空比所得的非正项，剩下单标记质量。对普通有向边 $ij$ 它至多为 $\Delta_e G_{oi}^H m_j^H$，除以 $m_o^H$ 用 (2) 至多为 $\Delta_e m_j^H/m_i^H\le C\Delta_e/(p_e+\Delta_e)$。场的情形用 $m_\partial^H=1$，自环则不需键强下界。标记的绝对收敛由有限图上的时间阶乘给出，也可直接在有编号的非负幂级数中计数。

## 删去一个水平带的代价

固定 $t$，令
$$
      f_i=\log(m_i^H/m_i^P),\qquad f_\partial=0,\qquad d=f_o .
$$
均非负，且普通边由 (2) 有 $|f_i-f_j|\le C B_e$。场边 $e=i\partial$ 上 $f_i$ 未必有此上界，但
$$
 \Delta_e+\Delta_e\partial_{p_e}\log m_o(H)
       \le C\frac{\Delta_e}{m_i^H}
       \le C U_e\min(1,e^{B_e-f_i}).
$$
第一步用单标记式和 $m_i^H\le1$，第二步分别用 $m_i^H\ge c(p_e+\Delta_e)$ 及 $m_i^H=e^{f_i}m_i^P\ge c e^{f_i}p_e$。

令 $w\ge1$，$w<d/3$，选 $d/3\le y\le 2d/3$。把一条边两端的 $f$ 值连成闭区间，自环给出单点。凡该区间接触 $[y-w,y+w]$ 的边都撤去增强，记这些边为 $I_y$，所得图为 $H_y$。余下的新增边分为两组 $A_y,B_y$，前一组两端均在 $y+w$ 以上，后一组均在 $y-w$ 以下。因而 $A_y$ 不含场腿。

把普通边和自环按两个方向都计，场边只计向鬼点的方向。在 $H_y$ 中按从 $o$ 出发的路分组，得到
$$
 \begin{aligned}
 \frac{m_o(H_y)}{m_o^H}
   \le {}& e^{-d}
    +C\sum_{ij\in A_y} U_{ij} e^{-f_j}
    +C\sum_{kl\in B_y} U_{kl} e^{f_k-d}\\
     &+\sum_{ij\in A_y,\ kl\in B_y}
                C U_{ij}U_{kl} e^{f_k-f_j}.                         \tag{4}
 \end{aligned}
$$
全路不用增强即第一项。只用过 $A_y$ 中的增强时，标记最后一枚，贡献至多 $t\Delta_{ij}G_{oi}^H m_j^P$。此处用 (2) 的正确换根方向需要支付从 $i$ 到 $j$ 的代价。若 $ij$ 为普通边，
$$
       G_{oi}^H m_j^P/m_o^H\le m_j^P/m_i^H
                         \le C e^{-f_j}/(p_{ij}+\Delta_{ij}).
$$
自环无需这一步。第一枚新增边属于 $B_y$ 时，用 $G_{ok}^P m_l^H/m_o^H\le m_l^H e^{-d}/m_k^P$，同样支付从 $k$ 到 $l$ 的代价。其余情形取沿路相邻的两枚新增边，先 $A_y$ 后 $B_y$，这两枚之间不许用增强。三段上界为 $G_{oi}^H G_{jk}^P m_l^H$。除以 $m_o^H$，用 $G_{oi}^H\le m_o^H/m_i^H$ 和 $G_{jk}^P\le m_j^P/m_k^P$，再支付上述两条有向边的代价。这证明了 (4)。

对 $y$ 按 Lebesgue 测度积分。记
$$
  A(y)=\sum_{ij\in A_y} U_{ij}e^{y-f_j},\qquad
  B(y)=\sum_{kl\in B_y} U_{kl}e^{f_k-y}.
$$
各边积分至多 $e^{-w}$，故
$$
   \int_{d/3}^{2d/3}(A(y)+B(y))\,dy\le C e^{-w} S_* .
$$
另记
$$
  L_y=\sum_{e\in I_y}\Delta_e,\qquad
  D_y=\sum_{e\in I_y}\Delta_e\partial_{p_e}\log m_o(H).
$$
普通边或自环被计入的区间长度至多 $C B_e+2w$，场边则至多 $f_i+2w$。因此
$$
 \begin{aligned}
 \int L_y\,dy&\le Cw S_*,\\
 \int D_y\,dy&\le Cw\sqrt{S_*\,\partial_t\log m_o(t)} .               \tag{5}
 \end{aligned}
$$
第二步是对每条边的导数用 Cauchy，再用 (3) 控制带区间长度平方的一份和。场边使用上文的强界，因为 $(f_i+2w)^2\min(1,e^{B_e-f_i})\le C w^2 B_e^2$。

若 $S_*\le C_1 d$，先只依赖 $C_1$ 取 $w$ 足够大，再让 $d$ 足够大。在至少一半长度的 $y$ 上，$A(y)+B(y)$ 小于任意预先给定的正常数，且 $L_y\le C' w C_1$。因而 (4) 给 $m_o(H_y)\le m_o^H/2$。

从 $H_y$ 添回所撤的增强。已知 $\partial_{p_e} m_o$ 乘配分平方后，对普通键、场及自环强度均有非负系数。确实两份角度作半和半差，插入是两差的积，每一项积分为实数平方；作用项均为非负系数余弦和，见[两角展开](../anisotropy/replica.md#逐点展开)。所以沿添回的线段，导数至多为 $H$ 处导数乘 $e^{2t L_y}$，此因子只来自配分变化。积分得
$$
          1/2\le 1-m_o(H_y)/m_o^H\le t e^{2t L_y}D_y .
$$
故 $\int D_y\,dy\ge c(C_1)d$。由 (5)，在 $S_*\le C_1d$ 且 $d$ 充分大时必有
$$
                         \partial_t\log m_o(t)\ge c'(C_1)d.
$$
若 $m_o(1)<e^{-L/2}$ 已够用，否则在 $1\le t\le2$ 上均有 $d\ge L/2$，用 $C_1=2C_0$。积分并用 $m_o(2)\le1$，即得 (1)。
