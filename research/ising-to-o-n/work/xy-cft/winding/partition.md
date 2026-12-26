# 同一根闭迹过程对任意诱导子图的变分损失

**研究推导，待复核。** 任取有限无自环零场 XY 图，度数和铁磁边强有固定上界。给定 $V\ge0$，在全图上运行[根闭迹删除](../drift/soft.md)，初始平方半径全一。对所有诱导子图 $D$，在同一份全图的随机平方半径 $q(t)$ 上读磁响应，得到可在分区前选定的逐点损失表。常数不取决于图和 $D$。

## 微分上界

仍以 $p=\sqrt q$ 表示当前半径，给每端及每步的两端各乘相应半径。记
$$
 \begin{gathered}
  F_D^q(f,h)=\langle Z_f\bar Z_h\rangle_{q,D},\quad
  U_{u,D}^q(f,h)=\langle z_u^2\bar Z_f\bar Z_h\rangle_{q,D},\quad
  z_i=p_i e^{\mathrm i\theta_i},\quad Z_f=\sum f_i z_i,\\
  K_{uv}=\langle e^{2\mathrm i(\theta_u-\theta_v)}\rangle_{\mathbf1},
  \qquad
  K^q_{uv}=\langle e^{2\mathrm i(\theta_u-\theta_v)}\rangle_q .
 \end{gathered}
$$
无 $D$ 下标时读全图，子图在其外取零。$H_u(f,h)=U_u^{\mathbf1}(f,h)$。对 $f,h\ge0$ 有
$$
 \boxed{\quad
   0\le -\frac d{dt}\mathbb E F_D^{q(t)}(f,h)
       \le C\sum_{u\in D}(KV)_u \mathbb E U_u^{q(t)}(f,h).
       \quad}                                                      \tag{1}
$$
右端的磁矩可改成 $U_{u,D}^{q(t)}$。这里的 $K$ 是物理二荷二点，未换成普通二点的平方。

固定当前 $q>0$，把它当作新的基准图，边强 $p_iJ_{ij}p_j$，窗为 $p f,p h$。对任意 $0\le T\le q$，[单点导数 (2)](../../non-gaussianity/intersection/response.md#单点导数)作用在相对平方半径上给
$$
   0\le F_D^q-F_D^{q-T}
      \le C\sum_{u\in D}\frac{T_u}{q_u^2} U_{u,D}^q .               \tag{2}
$$
一个 $1/q_u$ 来自相对消耗，另一个来自 $U$ 中两枚根标签。各点逐个下降，用单调性把每项的其它半径放回原值。全图以根 $v$ 删除时，设 $\Pi^q_{vv}$ 包含两端半径。由[单次实际时间切口 (3)](../../non-gaussianity/interior/damping.md#二点和一访)有
$$
       \int T_u\,d\Pi^q_{vv}=\tfrac12 q_u q_v K^q_{uv}.
$$
当 $u\ne v$，有
$$
                        K^q_{uv}\le C q_u q_v K_{uv}.               \tag{3}
$$
确实先把其它半径放回一，按有向流展开。分子每项在 $u,v$ 各至少两个入射端，故至少各付一份平方半径。只改变这两点，分母比值有一致常数下界。于是 $\int T_u/q_u^2\,d\Pi^q_{vv}\le C K_{uv}$，$v=u$ 时恰为 $1/2$。代入生成元即得 (1)。有限时从全一出发半径几乎处处严格正，生成元有界。降到零的坐标也可由连续性处理。

## 两种确定费用取小

令 $S=\{v:V_v>0\}$，$\Pi_{fh}$ 是初始全图的普通桥，路径访问集 $M$，逐点实际时间 $T$。定义
$$
 \begin{aligned}
  W_u(t)&=\int T_u\,\frac{1-e^{-t V\cdot T}}{V\cdot T}\,d\Pi_{fh},
       &r_u(t)&=\int(1-e^{-t V\cdot T})\,d\Pi_{uu},\\
  \rho_u(t)&=\min\{(KV)_u W_u(t),\ r_u(t) H_u(f,h)\}.
 \end{aligned}
$$
在 $V\cdot T=0$ 处比值为 $t$。对全部 $D$ 同时有
$$
 \boxed{\quad
   G^D(f,h)\le \int e^{-t V\cdot T}\,d\Pi_{fh}
                         + C\sum_{u\in D}\rho_u(t) .
       \quad}                                                      \tag{4}
$$
在 $V_u>0$ 处还可用 $W_u(t)\le V_u^{-1}\int (V_uT_u)/(V\cdot T)\,d\Pi_{fh}$，分母为零时被积量取零。特别 $\sum V_u W_u(t)\le G(f,h)$。

证明将每个跳的费用按 (2) 分解，逐点同时保留两种上界。按 (1) 的证明及[根闭迹恒等式](../../non-gaussianity/interior/damping.md#二点和一访)积分，第一种费用至多 $C(KV)_u W_u(t)$。第二种从同一跳的单点导数出发，直接以全一半径为基准，给该点付 $C T_u H_u(f,h)$。为了在每点取小，可在每跳固定坐标次序依次扣除 $T_u$，对同一个单点实际差分别用两种导数界。累计 $T_u$ 的期望为 $\mathbb E(1-q_u(t))=r_u(t)$。最后 $\mathbb E F_D^{q(t)}\le\mathbb E F^{q(t)}$ 给 (4)。

送 $t\to\infty$ 时 (4) 第一项是避开 $S$ 的普通桥质量。$r_u(\infty)$ 恰为根闭迹触 $S$ 的概率。在三维临界自由 XY 的全格自由盒极限上，由[根闭迹的六面上界 (2)](../drift/domain.md#留域上下界)，$u$ 距 $S$ 至少 $l\ge2$ 时，
$$
                      r_u(\infty)\lesssim b_{l-1},
       \qquad b_l=\langle z_0^2\bar z_{le_1}^2\rangle^{1/2}.
$$
这里可直接在含 $D$ 的对称自由盒中施行 (4)，再送盒无穷。

## 一道割面

取 $S$ 为一张分隔两窗支撑的整格平面，$V=\mathbf1_S$。则首项在无限时间消失，且由[二荷的相对幂降](../drift/cone.md)和红外界
$$
       \sup_u(KV)_u\lesssim1,\qquad
       \sum_{u\in S} \rho_u(\infty)\lesssim G(f,h).
$$
这是不乘访问次数的割面总费用。对于在割面外的层，$W_u(\infty)$ 仍有 $T_u/T_S$ 的短驻留问题，另一项可用 $b_{l-1}H_u(f,h)$。在[有权分区](../kelvin/weighted.md)中可以直接选这些确定的 $\rho_u$，但仅凭上述两个界还未把所有层的总费用压到该文 (3) 的尺度。与[浅层停止](../axis/hole.md)的区别是 (1) 还适用于任意势、任意形状及两枚同侧端。
