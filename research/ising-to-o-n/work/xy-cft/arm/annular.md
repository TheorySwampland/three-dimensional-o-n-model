# 中间正场只付对数长度的指数屏蔽

**原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$。假设[非零全格距磁极限](../normalization.md)和[标准柱曲率界](../../os/vector/twist.md#把三维环带压到一个标准柱体)。沿用[中间正场](../smoothing/graded.md)的 $a_s^2=G_\infty(0,se_1)$，$G_\infty$ 为单分量核。置
$$
 H_s=\frac1{s^3a_s},\qquad L_s=\log(2+s),\qquad
 w=H_s\mathbf1_{Q_{6R}\setminus Q_{2R}},\qquad R\ge s\ge1.
$$
$Q_b=[-b,b]^3\cap\mathbb Z^3$。图至少包含 $Q_{8R}$ 内全部格边，外面允许删边。两组任意非负场 $u,v$ 分别支于 $Q_R,Q_{8R-1}^c$，$l=u+v$，$K$ 是第一轴场中的第二色二点。则有
$$
       \boxed{\quad T=u^{\mathsf T}K_{l+w}v
               \le C\exp\!\left(-c\frac{R}{s L_s}\right).\quad}      \tag{1}
$$
允许 $u,v$ 硬钉扎。由[正背景下的压强比较 (2)](../risk/background.md)，同一上界适用于两硬端的正场混合压强。因而对任意 $\delta>0$，[单轴正场换端 (2)](../erasure/positive.md#余图)中的剂量函数可用
$$
                            (\log(2+R))^{3-\Delta+\delta}.
                                                                    \tag{2}
$$
若使用[齐次场的横向指数质量](../smoothing/mass.md)，有
$$
                     \frac{c}{\log(2+s)}\le s\,m_T(H_s)\le C.       \tag{3}
$$
此处只给出格距依赖的剂量。

## 两端号插入保留一次矩

先在有限场下计算。取两枚额外的公平符号 $A,B$，在普通图上以
$$
                       X_w + A Y_u+B Y_v
$$
作场项，连同两号共同归一。给定横振幅 $r_i=|Y_i|$ 后，横色是包含 $A,B$ 的零场 Ising。在其 FK 表上记
$$
       E=\{A\leftrightarrow B\},\qquad \tau=\Pr(E)=\langle AB\rangle .
$$
另将两号同钉为正，记所得律为 $\Pr_\perp$。依旧保留两枚标签，问是否有实际路径接通它们，固定号之间的先验合并不算在内。由簇号平均，
$$
                    \Pr_\perp(E)=2\tau/(1+\tau).
$$
在同钉表上按实色配对计从 $u$ 到 $v$ 的路径数 $N$，并置
$$
            S=\sum_i w_i r_i\mathbf1_{\{i\leftrightarrow A
                                           \text{ 或 }i\leftrightarrow B\}} .
$$
由[正交端路径 (1)、(2)](../smoothing/orthogonal.md#测度比较)及固定比例的曲率分片，
$$
       E_\perp N\ge T,\qquad E_\perp N^2\le C T,\qquad
              E_\perp S\le C .
$$
其中 $l$ 对 $w$ 和 $u$ 对 $v$ 均有固定比例间隙，曲率有共同上界。将每枚有正横色重数的边都打开，再按原规则补开。于是 $N>0$ 推出 $E$，用 Cauchy 得
$$
           T\le C\tau,\qquad \tau\,\mathbb E[S\mid E]\le C .        \tag{4}
$$
后一式用在 $E$ 上两种簇表的条件律相同。这样保留了一次矩，无须估计 $N S$。

在 $E$ 条件下，由[两枚端号的开路](../channel/potential.md#接回原簇)可联合取一条 $A$ 到 $B$ 的实际横向开路 $\gamma$ 与余振幅 $p$。这是对 $A B$ 的插入，由簇号平均恰给上述条件。给定这条路及余振幅后，普通余图可先撤掉两枚端号及其所接边，所得较小的横振幅与开边表仍可接回原簇。具体比较见[端号接合 (6)](vicinity.md#两枚端号的实际概率)。不在端号处限制重访，取沿路第一次遇到 $B$ 以前最后一次从 $A$ 出发的那段，去掉端号后有一条穿过中间场的格边路径。

## 每处接通的费用

在该段上取 $3R\le|b|_\infty\le5R$，$d=\lfloor\epsilon s\rfloor$，$\epsilon>0$ 固定充分小。对大 $s$ 和任意 $z\in Q_d(b)$，
$$
 \mathbb E[r_z\mathbf1_{\{z\leftrightarrow A\}}\mid E,\gamma,p]
                                    \ge c a_s/L_s .                 \tag{5}
$$
这里使用[正场环内的接合证明](../smoothing/graded.md#路径经过的每一处都有接入质量)，只替换从纵场权到接触的那一步。为清楚起见，记路径在普通图上的支撑为 $P$。以 $z$ 为心的 $Q_{C_1d}$ 位于中间场内，$C_1$ 大而固定。若 $z\notin P$，在此盒挖去 $P$，孔和外沿分别全固定在正 $X$ 轴，产生纵场 $u',v'$，总场 $h'=u'+v'+w|_\Omega$，$\Omega$ 为余域。由路径在 $Q_{2d}(z)$ 中的连续坐标投影、[线场下界](../channel/filament.md#内端有线段时的-ward-下界)和 Ward，
$$
          K_{h'}(z,u')\ge c a_d-C a_{\lfloor C_1d\rfloor}
                  -C H_s (C_1 d)^3 a_{\lfloor C_1d\rfloor}^2
                      \ge c' a_s .
$$
先选 $C_1$，再取 $\epsilon$。在此图只用 $u'$ 计权，逐点至多 $6\beta_\chi$，由[次序估计 (1)](ordered.md#结论)得到 $\mathbb E[r_z\mathbf1_{\{C_z\cap\operatorname{supp}u'\ne\varnothing\}}]\ge c a_s/L_s$。最后放回路径振幅并补开末边，照[孔边的局部比较](../smoothing/touch.md#给定一条已抽路径后的接通)，只付固定因子。$z\in P$ 时用该处的单点下界。这就证明 (5)，没有对 $P$ 的点数要求。

选择 $\gtrsim R/s$ 个这样的 $b$，令各 $Q_d(b)$ 两两不交。按 $w$ 在 (5) 求和，得到 $\mathbb E[S\mid E]\ge c R/(s L_s)$。有界 $s$ 时每层只取一个路径点，用单点下界即可。代回 (4)，有
$$
                         \tau\le C s L_s/R .                        \tag{6}
$$

## 放在一串小盒中

取 $b_*=\lceil C_* s L_s\rceil$。在任意有完整中间场的平移 $Q_{8b_*}$ 内，只留小盒自身的中间场，把 $Q_{b_*}$ 和 $\partial Q_{8b_*}$ 各合为一枚自由横色号，振幅均升到一。此时两号的连接率至多 $C/C_*$，由 (6) 对两端号耦合趋于无穷即得。此处先固定格盒再送硬端，给定号时各端的共同强场使指定自旋集中到该号，内外两组发散的单点归一因子都与端号无关。

由[给定带外后的穿越比较 (2)](../smoothing/mass.md#给定外表后仍有小穿越概率)，在原两端号模型中，给定这个小盒外的横振幅和外外开闭，小盒内沿内边从 $Q_{b_*}$ 到外沿的连接率也至多 $C/C_*$。实际远处还有 $A,B$ 两个横色号，它们同普通外图一样只能在小盒的外沿上诱导接线。该比较只将两层**分别**合并。

当 $R\ge 100 b_*$ 时，$E$ 蕴含中段内有一串格块穿越。在 $b_*\mathbb Z^3$ 的最近中心格块中，取穿过半径 $3R$ 到 $5R$ 的一段，再去环。所得互异中心数 $k\ge c R/b_*$，都在完整中间场内至少 $8b_*$ 步，每个中心的 $Q_{b_*}$ 都被经过，路径还须离开其 $Q_{8b_*}$。可按中心的三个坐标指数模 $18$ 选出至少 $k/18^3$ 座互不相邻的小盒。逐个条件化给这串中心的概率上界 $(C/C_*)^{k/18^3}$。首块有至多 $C(R/b_*)^3$ 种选择，其后每步至多 $27$ 种，取 $C_*$ 充分大即可求和，吸收首块多项式因子后得 $\tau\le C\exp(-cR/b_*)$。小 $R/b_*$ 用 $\tau\le1$。合用 (4) 即为 (1)。

同一穿越比较用于齐次场，按[从有限盒到指数](../smoothing/mass.md#从有限盒到指数)给 (3) 的下界，上界在该文已证。给定所需的混合压强门槛，在 (1) 取 $s=\lfloor c_*R/\log(2+R)\rfloor$，$c_*$ 充分小常数，便能达到门槛。由 $a_s$ 正则变化，
$$
                   H_s/H_R\le C_{\delta,c_*}
                           (\log(2+R))^{3-\Delta+\delta} .
$$
这证明 (2)。若能把 (5) 中的 $L_s$ 换成常数，则同样的论证给固定剂量检验。
