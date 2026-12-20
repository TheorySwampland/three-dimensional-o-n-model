# 只用二值边图的正磁化 Ising 方差证明

取三维最近邻零场 Ising，固定 $\beta>0$，每条无向边权为 $e^{\beta\sigma_i\sigma_j}$。写 $\nu^+$ 为正边界盒极限，$m=\nu^+\sigma_0$，$|z|=|z|_\infty$。若 $m>0$，则
$$
       0\le\operatorname{Cov}_{\nu^+}(\sigma_x,\sigma_y)
            \le C_{\beta,m}\exp(-c_{\beta,m}|x-y|^{1/4}).           \tag{1}
$$
对任意平移遍历 Gibbs 态 $\nu$，若 $\nu\sigma_0\ne0$，则对实 Schwartz 函数 $f$ 及所有实 $R\ge1$ 有
$$
   \operatorname{Var}_\nu\left(R^{-5/2}\sum_x f(x/R)\sigma_x\right)
       \le C_{\beta,m} R^{-2}
                     \sup_{u\in\mathbb R^3}(1+|u|)^8 |f(u)|^2.      \tag{2}
$$

以下仅用[两份自旋估计](signal.md)、[路径引理一](path.md#分散的盒)，在由 (1) 推出 (2) 时用[正负边界分类](../scalar-phase/README.md#定理)。这条证明可直接替代[整数流证明](main.md)，边状态空间有限，接入估计只需对待查盒数归纳。

## 二值边图与开边

在有限格盒 $\Lambda$ 的边界加一个鬼点 $g$。普通边强度 $J_e=\beta$，从边界点到 $g$ 的强度为 $\beta$ 乘其盒外邻点数。记 $\mu_\Lambda$ 为正边界律，$G_A=\mu_\Lambda\prod_{v\in A}\sigma_v$，$A\subset\Lambda$。写 $A^\sharp$ 为 $A$ 在基数奇数时添上 $g$，偶数时不变。令 $t_e=\tanh J_e$。对边集 $D$ 写 $\partial D$ 为奇度点的集合。则
$$
 H(B)=\sum_{D:\,\partial D=B}\ \prod_{e\in D}t_e,\qquad
 G_A=H(A^\sharp)/H(\varnothing).
$$
确实，将鬼点也取为自旋，再将所有普通自旋乘上鬼自旋，所得律恰为正边界律。展开各边 $e^{J_e\sigma_i\sigma_j}=\cosh J_e(1+t_e\sigma_i\sigma_j)$，对各自旋求平均即得。取不同的 $x,y\in\Lambda$，简记 $G_{xy}=G_{\{x,y\}}$。取一条简单路径可知 $G_{xy}>0$。

独立取两张边图 $D_1,D_2$，源集 $\partial D_1=\{x,y\}$、$\partial D_2=\varnothing$，权分别为上述 $H$ 中的乘积。再独立取每条边的 Bernoulli 变量，成功率 $t_e^2$。将 $D_1\cup D_2$ 和所有成功边的并集记为 $O$。在乘积概率中略去归一因子后，三张图在每条边的局部权恰为

| 是否属于 $O$ | $(D_1,D_2)$ 在该边的指标 | 权 |
|---|---|---|
| 否 | $00$ | $1-t_e^2$ |
| 是 | $00$ 或 $11$ | $t_e^2$ |
| 是 | $10$ 或 $01$ | $t_e$ |

令 $K$ 为图 $O$ 中的鬼点分量，$E_A$ 表示每个非鬼分量均与 $A$ 交于偶数个点。则
$$
 \Pr(E_A)=G_{\{x,y\}\triangle A}G_A/G_{xy}.                       \tag{3}
$$
固定 $O$。事件 $E_A$ 等价于存在 $B\subset O$ 满足 $\partial B=A^\sharp$。必要性由各分量度数和为偶数，充分性在各分量逐对连路并取对称差，鬼点分量的偶数条件由总数推出。在 $E_A$ 上任选一个这样的 $B$，同时将 $D_1,D_2$ 与 $B$ 取对称差。表中同一开边行内的两种状态互换，故权不变。这是源集改为 $(\{x,y\}\triangle A)^\sharp,A^\sharp$ 的双射。若 $E_A$ 不成立，改后源集无可行配置。对 $O$ 求和，除以 $H(\{x,y\})H(\varnothing)$，得 (3)。

取 $A=\{x\}$，得到
$$
       \operatorname{Cov}_{\mu_\Lambda}(\sigma_x,\sigma_y)
                           = G_{xy}\Pr(x\notin K).                  \tag{4}
$$
给每个非鬼分量独立赋等概率符号，给 $K$ 赋正，写 $\eta$ 为各点所得符号。条件于 $O$，$\eta_A$ 的期望为 $\mathbf1_{E_A}$。由 (3)，对任意符号函数 $F$，
$$
 G_{xy}\,\mathbb E F(\eta)
    =(\mu_\Lambda\otimes\mu_\Lambda)
       [\sigma_x\sigma_y F((\sigma_v\tau_v)_{v\in\Lambda})].
$$
这是因为等式在全部符号单项式上成立，而每个单构形指示都是这些单项式的线性组合。对固定非空有限集 $U\subset\Lambda$，若 $K$ 避开 $U$，则给定 $O$ 后 $\sum_U\eta_v$ 的律关于零对称。取 $F$ 为此和非正的指示，再在右边用 $\sigma_x\sigma_y\le1$，得
$$
 G_{xy}\Pr(K\cap U=\varnothing)
 \le 2(\mu_\Lambda\otimes\mu_\Lambda)
                         \left(\sum_{v\in U}\sigma_v\tau_v\le0\right).
                                                                    \tag{5}
$$

## 未触及的盒

取固定整数 $r\ge1$，令 $L=|x-y|\ge2r$。由[路径引理一](path.md#分散的盒)，有 $k>(L/(32r))^{1/4}$，至多 $C_0^k$ 族确定的盒，每族有 $k$ 个不交的半径 $r$ 盒。每条从 $x$ 首次走到距 $x$ 为 $L$ 的最近邻路径，至少有一族的每个盒均与它相交。任一族内至少 $k/2$ 个盒的并集 $U$ 满足
$$
 |U|\ge k(2r+1)^3/2,\qquad
 \sum_{v,w\in U}(1+|v-w|)^{-1}\le C_1 r^2 |U|.
$$
记 $\mathcal B$ 为存在一族有至少一半盒不触及 $K$。固定 $x,y,r$ 后只有有限多个 $U$。对各个 $U$ 在 (5) 右侧取正边界自旋极限，以[两份自旋估计 (2)](signal.md)控制，得
$$
 \limsup_{\Lambda\uparrow\mathbb Z^3}G_{xy}\Pr(\mathcal B)
                    \le 2(2C_0)^k e^{-c\beta m^4 r k}.             \tag{6}
$$
选定 $r$ 使右侧至多 $2e^{-k}$。这里所有常数 $C_0,C_1,c$ 都与 $r,L$ 无关。

## 从鬼点逐盒揭示

以下取格盒足够大，使上述所有小盒都在内部，且 $x$ 到格盒边界的距离大于 $L$。固定 $D_1,D_2$。在 $D_1$ 中有一条 $x$ 到 $y$ 的路径，因为奇度点只有这两个。按固定规则选一条，截到首次触及距 $x$ 为 $L$ 的点，得普通格点路径 $P$。按固定规则选出每盒均与 $P$ 相交的一族。此时 $P$ 上的边全开，Bernoulli 变量还未揭示。

先暴露所有并非某个所选小盒内部的边。把已知开边所构成的图中鬼点能到达的点集记为 $K_0$。若尚未揭示内部边的盒有触及 $K_0$ 的，按固定次序取其中一个，暴露它的全部内部边，重新计算鬼点能到达的集合，继续上述步骤。每步至少少一个待查盒。停止时，所查各盒恰是实际触及 $K$ 的盒。确实，已经触及的点始终属于 $K$。若停止时仍有某条实际开路径从鬼点走出已知可达集合，则它第一条走出边必须是某个未查盒的内部边。其起点已可达，该盒本应继续检查。

各盒内部边集两两不交，且每盒至多有 $3(2r+1)^3$ 条内部边。每次选盒只用已揭示信息，故在此前任一可能的历史下，所选盒内部的 Bernoulli 变量仍独立。全成功的条件概率至少
$$
                 q=(\tanh\beta)^{6(2r+1)^3}>0 .
$$
一旦全成功，这个已触及的盒连通，盒中有 $P$ 的点，故 $x\in K$。因此
$$
 \Pr(x\notin K,\ \mathcal B^c\mid D_1,D_2)
                       \le (1-q)^{\lceil k/2\rceil}.               \tag{7}
$$
具体地，令 $A_j$ 为算法实际查到至少 $j$ 个盒且前 $j$ 个均未全成功。对前 $j$ 步所有可能的历史求和，若该历史可继续则下一次未全成功的条件概率至多 $1-q$，不可继续则贡献为零。故 $\Pr(A_{j+1})\le(1-q)\Pr(A_j)$。在 (7) 左侧事件上，所选一族有过半盒触及 $K$，又无一步全成功，所以包含于 $A_{\lceil k/2\rceil}$。此论证不预先条件于 $\mathcal B^c$。

平均 (7)，以 $G_{xy}\le1$ 和 (4)、(6) 得
$$
 0\le\operatorname{Cov}_{\nu^+}(\sigma_x,\sigma_y)
                      \le 2e^{-k}+(1-q)^{\lceil k/2\rceil}.
$$
由 $k$ 的下界得 (1)，同点与 $L<2r$ 的情形放大常数即可。

## 实尺度的方差

由[平移遍历态分类](../scalar-phase/README.md#定理)，$\nu$ 是全正或全负边界态，$m=|\nu\sigma_0|>0$。两态的截断二点相同。令 $a_z=\operatorname{Cov}_\nu(\sigma_0,\sigma_z)$，由 (1) 有 $\sum_z|a_z|<\infty$。格点和对每个 $R>0$ 绝对收敛，按位移分组再用 Cauchy 不等式得
$$
 \operatorname{Var}_\nu\left(R^{-5/2}\sum_x f(x/R)\sigma_x\right)
        \le R^{-5}\sum_z |a_z|\sum_x |f(x/R)|^2.
$$
在 $jR\le |x|<(j+1)R$ 的点至多 $C(j+1)^3R^3$ 个，$R\ge1$。乘以 $(j+1)^{-8}$ 再求和即得 (2)。
