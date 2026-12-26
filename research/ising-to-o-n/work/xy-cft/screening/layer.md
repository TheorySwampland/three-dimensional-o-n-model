# 从普通桥的命中常数到固定剂量正场

**条件推导，待复核。** 取三维最近邻铁磁 XY 在零场自由态的磁化率端点 $\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md#把三维环带压到一个标准柱体)。采用复点积单位
$$
 z_i=\exp(\mathrm i\theta_i),\qquad
 a_s^2=\langle z_0\bar z_{s e_1}\rangle_\infty,\qquad
 b_s^2=\langle z_0^2\bar z_{s e_1}^2\rangle_\infty,\qquad
 \Gamma_s=s^3 b_s,\qquad H_s=(s^3 a_s)^{-1}.
$$
$Q_s(c)$ 是中心 $c$、半径 $s$ 的闭格立方体，省略中心表示原点。$a_s,b_s$ 的正规变化指数为 $-\Delta,-D_2$，$1/2<\Delta<3/4$，$2\Delta<D_2<3/2$。

## 条件和结论

固定整数 $L\ge20$。按[普通桥命中常数 (1)](../wire/hard.md)，令 $\Lambda_L(r)\ge1$ 是下式所需的最小常数，时间对**同一张图上的同一条路**计量，
$$
  \mu_{xy,0}\{\gamma\cap Q_r(c)\ne\varnothing\}
  \le \Lambda_L(r)\,\Gamma_r^{-1}
                          \int T_{Q_{10r}(c)}\,d\mu_{xy,0}.           \tag{1}
$$
这里用任意有限自由原格子图，在 $Q_{Lr}(c)$ 内顶点、振幅及所有内部格边完整，外部允许任意删弱格边和顶点振幅。$x,y$ 在 $Q_{Lr}(c)$ 外，允许重合。$\mu_{xy,0}$ 取零场单分量路，质量是复点积的一半，两边的因子二相消。无须 $x,y$ 有任何正响应下界。下式的正向证明只用**单个半径** $r$ 的 (1)。

具体取有限自由环
$$
    \mathcal L_R=Q_{8R}\setminus Q_{\lfloor R/8\rfloor},\qquad
    I_R=Q_R\cap\mathcal L_R,\qquad B_R=\partial Q_{8R}.
$$
$u,v$ 是分别支于 $I_R,B_R$ 的任意非负纵场，$K_h(u,v)=\langle Y_uY_v\rangle_h$，其中 $X=\cos\theta$，$Y=\sin\theta$，场项为 $X_h$。存在固定 $C_0,c,C>0$，使 $r$ 充分大且 $R\ge C_0 r$ 时，
$$
 \boxed{\quad
   w=H_r\mathbf1_{Q_{6R}\setminus Q_{2R}},\qquad
   K_{u+v+w}(u,v)
       \le C \exp\!\left(-\frac{cR}{r\Lambda_L(r)}\right).
        \quad}                                                     \tag{2}
$$
允许取两端的硬钉极限。也允许把内外补回，$u$ 支于 $Q_R$，$v$ 支于 $Q_{8R-1}^c$，在 $Q_{6R}\setminus Q_{2R}$ 保持完整，其余只作原格删弱。

由此在 W、H 下有等价关系
$$
 \boxed{\qquad
    \sup_{r\ge1}\Lambda_L(r)<\infty
       \quad\Longleftrightarrow\quad
       \text{固定剂量正场环检验 U}.
       \qquad}                                                     \tag{3}
$$
U 指[正场混合压强 (1)](../winding/replace.md)。特别，左侧一旦成立就能用[逐层降低精度](../tilt/iterate.md)和[带底表的多段分隔](../transmission/ramp.md)。这里不证明 (1) 的常数一致有界。

## 只在受保护的零场图用命中比较

令一处目标为 $J=Q_r(c)$，测试窗为 $Q=Q_{10r}(c)$，边长 $l=20r+1$，$f=|Q|^{-1}\mathbf1_Q$。取固定大整数 $A\ge L$，使 $B=Q_{Ar}(c)$ 也包含[横向路的完整邻域](../wire/field.md#直接读正场中的一访)。当前非负纵场为 $h$，先不限制它在远处的大小。$\mu_h$ 表当前原图上从横向端权 $u$ 到 $v$ 的真实路，质量 $K_h(u,v)$，两端都在 $B$ 外。要求 $Q_{8Ar}(c)$ 完整且其中 $0\le h_i\le H_r$。

[场路保护 (3)、(4)](../wire/field.md#完整格块的保护)给出只依赖固定几何和 W、H 的 $\delta>0$。以 $p$ 表先抽完场腿之间的路后留下的振幅，$\mathcal E_B$ 表这些路全部避开 $B$。对只读步列和绝对停留时间的非负函数 $F$，
$$
     \delta\int F\,d\mu_h
        \le E_h\!\left[\mathbf1_{\mathcal E_B}
                        \int F\,d\mu^p_{uv,0}\right]
        \le \int F\,d\mu_h .                                       \tag{4}
$$
为见常数与其余已加的场无关，可将 $Q_{5Ar}(c)$ 中的场作为近场。每个近场点周围有半径 $r$ 的局部小场区。由[全正一臂](../../os/vector/twist.md#同样的柱体给出完整体积的一臂估计)和[纵向响应上界](../../lee/response.md#正场与分离源)，该点的磁化至多
$$
     C a_r + C H_r r^3 a_r^2 \le C' a_r.
$$
第一项由外面全正且撤掉局部场得到，第二项用撤场后的全格二点行和。近场的期望总腿数因此有常数上界。其余场对 $B$ 的角曲率由[两标签 Rayleigh 比较](../../lee/phase/rayleigh.md#标签相位与重定向)补全格及 H 控制。故所引保护公式中 $\delta$ 可先固定。

在 $\mathcal E_B$ 上，每一张余图在 $Q_{Lr}(c)$ 完整，其余至多是原格删弱。端点读数带上实际振幅，按权 $u,v$ 非负求和即可。所以对 (4) 的命中和时间分别取左、右两侧，夹入 (1)，得到
$$
   \mu_h\{\gamma\cap J\ne\varnothing\}
       \le C\Lambda_L(r)\,\mathcal H_Q(h),\qquad
   \mathcal H_Q(h)=\Gamma_l^{-1}\int T_Q\,d\mu_h .                  \tag{5}
$$
用到了 $\Gamma_l\asymp\Gamma_r$。这里已经回到有场原图。既未把 (1) 用在有场路上，也没有先把带场命中放大到原图的零场命中。

## 一枚窗的剂量

由[带场横向核下降 (2)](../wire/dose.md#结论)，对刚固定的 $\delta$ 存在 $\epsilon>0$，使得当 $m_f(h)=\langle X_f\rangle_h\le\epsilon a_l$ 时，
$$
     K_h(u,v)-K_{h+(t/a_l)f}(u,v)
                   \ge c_1 t^2\mathcal H_Q(h),\qquad 0<t\le1 .      \tag{6}
$$
这里用的时间与 (5) 完全相同。

下面固定更大的 $D\ge 16A$ 以及更小的 $0<\rho\le1$。若 $Q_{Dr}(c)$ 完整且其中 $h_i\le\rho H_r$，那么对 $i\in Q$，在 $i$ 周围取半径 $d=\lfloor Dr/2\rfloor$ 的盒。外沿全钉正后再加入局部场，与上节同一比较给出
$$
        m_i(h)\le C a_d+C\rho H_r d^3 a_d^2 .
$$
由正规变化，先取固定的 $D$ 足够大，再取 $r$ 充分大，首项至多 $\epsilon a_l/2$。第二项至多 $C_D\rho a_l$，最后定 $\rho$。在此选择过程中一直可用上节较宽条件给出的同一个 $\delta$，所以 (6) 的门槛不随 $D,\rho$ 重选。

## 在一层内逐窗加场

在半径 $3R$ 到 $5R$ 间取整数半径 $s_j$，间距 $40r$，共 $m\ge c_2 R/r$ 层。每层在 $r\mathbb Z^3$ 上取所有使 $J=Q_r(c)$ 碰到 $\partial Q_{s_j}$ 的中心。目标覆盖该层，放大后的 $Q$ 在全部层中有固定重数上界 $M$。增大 $C_0$ 后，全部 $Q_{Dr}(c)$ 都在 $Q_{6R}\setminus Q_{2R}$ 内。

从 $h=u+v$ 开始，逐层、每层内按任意确定次序逐窗加场 $(t/a_l)f$。固定 $0<t\le1$，使
$$
                   M t/(l^3 a_l)\le\rho H_r .
$$
这可对所有充分大的 $r$ 统一做到。每一步当前场都满足前两节的要求，$t$ 不依赖层数、每层窗数及两端强度。

记第 $j$ 层加完后的场为 $h_j$，$h_0=u+v$，$T_j=K_{h_j}(u,v)$。若在第 $j$ 层某一窗加场前的当前场为 $h$，则
$$
       \mu_h\{\gamma\cap J\ne\varnothing\}
            \ge \mu_{h_j}\{\gamma\cap J\ne\varnothing\}.
$$
确实，当 $h$ 增加任一非负场 $w'$ 时，按[真实横向路](../arm/vacuum.md#记号与抽路)，每条路乘以
$$
             \frac{Z_{p(\gamma)}(h+w')/Z_{p(\gamma)}(h)}
                  {Z(h+w')/Z(h)}\le1 ,
$$
由 Ginibre 对强度积分。这里 $p(\gamma)$ 是先抽指定横向路的余振幅。贯穿路的两个横向读数始终为同一对 $u,v$。

将 (5)、(6) 逐窗相加，左侧望远镜求和。右侧换到同一份层末路以后，每条贯穿至少命中一座 $J$。故
$$
   T_{j-1}-T_j
       \ge\frac{c_3}{\Lambda_L(r)}
               \sum_{J\text{ 在第 }j\text{ 层}}
                     \mu_{h_j}\{\gamma\cap J\ne\varnothing\}
       \ge\frac{c_3}{\Lambda_L(r)} T_j .                            \tag{7}
$$
$T_0\le C$ 由两标签曲率单调性与 H 得到。对 (7) 取乘积，利用 $\Lambda_L(r)\ge1$，再把已加的场逐点补足到 $w$，即得 (2)。只在最初的两标签曲率使用补边，未对三标签场下的横向核假定补边单调。

## 固定剂量和反向

以 $F_R(w)$ 表 U 中两端全正角的混合对数密度。由[正背景混合压强 (2)](../risk/background.md)，取 $u,v$ 分别为两端的等强有限场，先用 (2) 再送两端场强至无穷，得到
$$
                0\le F_R(w)\le C\exp[-cR/(r\Lambda_L(r))].
$$
若 $\Lambda_L\le M_0$，给定任意门槛，先取固定 $N>C_0$ 使 $C e^{-cN/M_0}$ 小于门槛，再令 $r=\lfloor R/N\rfloor$。$H_r/H_R\to N^{3-\Delta}$，故剂量上限为固定倍的 $H_R$。这就是 U 的量词。

反向由[双腿合并与实际时间 (2)](../fractal/diagonal.md#命中与时间)，用 U 的[两枚同号腿换端 (2)](../winding/replace.md#结论)取常数费用，先得到某个充分大的 $L_*$ 上 $\sup_r\Lambda_{L_*}(r)<\infty$。任给较小的 $L\ge20$，取 $r'=\lfloor\eta r\rfloor$，$\eta$ 固定充分小。用 $O_\eta(1)$ 座中心在 $Q_r(c)$ 的 $r'$ 盒覆盖 $Q_r(c)$，使其 $L_*$ 倍均在 $Q_{Lr}(c)$ 内，十倍均在 $Q_{10r}(c)$ 内。按小盒求和及 $\Gamma_r\asymp_\eta\Gamma_{r'}$ 得同一结论。有界半径用[单点时间](../kelvin/budget-hit.md#真实时间与条件)处理。故 (3) 对任意固定 $L\ge20$ 成立。

结合[正场检验给 H](../surface/warm.md)，在 W 下也可写为 $\mathrm U\iff (\mathrm H\ \text{且}\ \sup_r\Lambda_L(r)<\infty)$。由[逐层回推](../tilt/iterate.md#单盒恢复)得单盒 (P)，由[连续多段分隔 (1)](../transmission/ramp.md#结论)得固定个已知长方体及底表下任意预定负幂的平均误差。后者保留各段强度独立微调的条件。
