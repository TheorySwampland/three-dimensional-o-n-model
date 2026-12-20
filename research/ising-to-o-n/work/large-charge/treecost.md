# 按标记数平均最小生成树代价，改进临界 XY 的相遇矩

三维零场最近邻 XY 取 $\beta=\beta_\chi$，先在有限自由盒上展开，固定全部窗与格点尺度取热力学极限，最后让尺度增长。记 $z_x=e^{i\theta_x}$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad X_R=\sum_{Q_R}G,\quad Y_R=\sum_{Q_R}K,\quad
 a_r=X_r/|Q_r|,\qquad b_r^2=Y_r/|Q_r|.
$$
读数取全空间自由态，距离取最大范数。设 $M=\sum f_i z_i$，$f\ge0$ 支撑于 $Q_R$，$\langle|M|^2\rangle=1$，$\|f\|_\infty\le C_0/(R^3\sqrt{a_R})$。置
$$
 P=\sum_{x\in Q_R}\langle M^2\bar z_x^2\rangle^2,\qquad
 d=1-\tfrac12\langle |M|^4\rangle .
$$
按[相遇矩](encounter.md)在有限自由盒按该盒方差重新定标。独立取物理源为 $a-b,c-e$ 的两份有向流，外端分别按定标后的 $f$ 加权求和。在红减蓝方向逐点均匀配对，包括四个带标签外端。$L_i(x)$ 为两条开迹各自在 $x$ 的配对次数，端点和重复访问均计，令
$$
 N_D=\sum_{x\in D\cap Q_R} L_1(x)L_2(x),\qquad N=N_{Q_R}.
$$
这是直接给出四阶亏损的差方向实验，与[两条独立普通链](wirebubble.md)不同。

## 结论

存在只依赖模型与 $C_0$ 的常数 $A,C$，使得对所有 $R$，
$$
 \boxed{\quad
 \limsup_{\Lambda\uparrow\mathbb Z^3}\mathbb E_\Lambda N^2
 \le C e^{C\sqrt{\log(2R)}}P Y_R,\qquad
 d\ge C^{-1}e^{-C\sqrt{\log(2R)}}P/Y_R .\quad}                         \tag{1}
$$
保留向内尺度的版本为
$$
 V_R=\max_{1\le r\le R}e^{A\sqrt{\log(2R/r)}}Y_r,\qquad
 \boxed{\quad
 \limsup_\Lambda\mathbb E_\Lambda N^2\le C V_R\sqrt{P Y_R},
 \qquad d\ge c\frac{Y_R}{V_R}(P/Y_R)^{3/2} .\quad}                     \tag{2}
$$
因此若有无穷多个 $R$ 满足 $V_R\le C_1Y_R$，则存在非高斯磁场标度子列，Wightman 重构的四点不满足 Wick 分解。常值窗下还无条件有
$$
 d_R\ge c e^{-C\sqrt{\log(2R)}}\left(\frac{|Q_R| K(Re_1)}{Y_R}\right)^2 . \tag{3}
$$
这在[全尺度相遇界](countbound.md)及[向内判据](inward.md)中都去掉了根号内的双对数。方法是允许一次递推跨越 $O(t^2)$ 个二进尺度。先抽出顺序相容的访问，再在约 $t$ 种不同标记数中选择。合适的标记子集即使内部距离差别很大，实际近邻权相对于树上逐边求和，每点也只多付 $e^{Ct}$。

## 取子集的几何引理

设 $D$ 是边长 $S$ 的格点立方体（每轴 $S$ 点），$S$ 为二的幂，$l$ 也是二的幂，$1\le l<S$。设整数 $t\ge1$ 且 $\log_2(S/l)\le4t^2$。给定 $n=2^{2t+1}$ 个互距至少 $l$ 的点。存在子集 $A_0$，其大小
$$
 m\in\mathcal M_t=\{2^u+1:t\le u\le 2t,\ u\in\mathbb Z\},
$$
使得若 $d_i$ 是子集内各点的最近邻距离，$T$ 是子集的一棵最小生成树，边长记为 $s_e$，则
$$
 \boxed{\qquad
 \prod_{i=1}^m d_i^{-3}\le e^{Cmt} S^{-3}\prod_{e\in T}s_e^{-3} .
 \qquad}                                                            \tag{4}
$$

对任意候选集 $A_0$，把距离不超过 $v$ 的点相连。令 $c_2(v)$ 为含至少两点的连通分支数。最小生成树中长度不超过 $v$ 的边连出同样的分支，否则可用一条短边替换树上较长的边。故
$$
 \sum_i\log(S/d_i)-\sum_{e\in T}\log(S/s_e)
 =\int_l^S c_2(v)\frac{dv}{v}.                                      \tag{5}
$$
确实，左边积分中的第一项数非孤立点，第二项数已加入的树边，每个非平凡分支差一。

对每个 $m$ 从 $n$ 个点等概率无放回取 $m$ 个。固定 $v$，用每轴 $\lfloor v\rfloor$ 点的格子分割全空间。每个非平凡分支选一条边及其一个端点，端点所在格 $B$ 互不相同。含 $B$ 及邻格的固定倍放大 $B^+$ 至少含两个选中点。记其中原始点数为 $n_B$，有 $\sum_B n_B\le C n$。由抽到的点对数期望，
$$
 \mathbb E c_2(v)\le \sum_B\min(1,C m^2 n_B^2/n^2).
$$
对 $0\le a\le1$，按 $m\le1/a$ 与其余两段几何求和，
$\sum_{m\in\mathcal M_t}m^{-1}\min(1,Cm^2a^2)\le C'a$。所以
$$
 \sum_{m\in\mathcal M_t}\frac1m\mathbb E\int_l^S c_2(v)\frac{dv}v
 \le C\log(S/l)\le C't^2 .
$$
选取其中一项及一次抽样使积分不超过 $Cmt$，由 (5) 得 (4)。几何引理不使用开迹的次序，故在已经排好顺序的任意点列上取子列仍能使用。

## 一次跨越多个尺度

下面 $S_0$ 是不小于 $2R+1$ 的最小二的幂。将 $Q_R$ 放在一个边长 $S_0$ 的立方体中。考虑某层边长 $S$ 的盒 $D$，子盒边长 $l$，满足
$$
 \log_2(S_0/S)\le t^2,\qquad 1\le\log_2(S/l)\le4t^2 .
$$
记 $r=\min(R,S)$，$l'=\max(1,\lfloor l/3\rfloor)$。下文只用 $l\le S_0/2$，从而 $1\le l'\le r$。

对每个 $m\in\mathcal M_t$，记 $T_m(D)$ 为以下选择总数。

* 在 $D\cap Q_R$ 内取有序的 $m$ 个共同访问点，各点选两条路各一次访问，第一条路按指定顺序，第二条路同序或逆序。
* 各点相距至少 $l$，与四个外端各距至少 $l'$。
* 满足 (4)，其中常数固定为几何引理的常数。

有两个界，对任意 $W\ge1$，
$$
 \begin{aligned}
 N_D^2&\le e^{Ct}\sum_{D'\text{ 子盒}}N_{D'}^2+W N_D+
       \sum_{m\in\mathcal M_t}e^{Cmt}W^{2-m}T_m(D),                    \tag{6}\\
 \sum_D \mathbb E_\Lambda T_m(D)&\le e^{Cmt}Y_r^m.                   \tag{7}
 \end{aligned}
$$
(7) 对同层所有盒求和，常数不依赖 $m,t$，适用于充分大自由盒。

先证 (6)。$N_D\le W$ 时已有中项。否则按 $N_D$ 对访问等概率、有放回地取 $h=n^2+4$ 次。若某两次距离小于 $l$ 的概率超过一半，则
$N_D^2\le C h^2\sum_{D'}N_{D'}^2$，因为每个子盒至多有 $27$ 个含自身的邻盒。否则至少一半样本互距不小于 $l$。每个外端至多排除一个点，剩余至少 $n^2$ 个。按第一条路排序，用第二条路的访问顺序取长度 $n$ 的单调子列，再用几何引理。对给定 $m$，在原抽样中指定有序槽位至多 $h^m$ 种，故
$$
 1/2\le \sum_{m\in\mathcal M_t} h^m T_m(D)N_D^{-m}.
$$
乘 $2N_D^2$，用 $m\ge3$、$N_D>W$ 与 $h\le e^{Ct}$，即得 (6)。

证明 (7)。使用[多标记切路](countbound.md#标记数的依赖)的同一反向计数，保留每点的隔离半径。具体地，固定点列，沿差方向在每处拆掉所选的两对接合，重定向各段使四个外端全正，奇数位添加四个负端，偶数位添加四个正端。因 $m$ 为奇数，逆序也可。保持和方向不变，所得物理源为
$a+c+B,-b-e-B$，其中 $B=2\sum_{i\ {\rm even}}x_i-2\sum_{i\ {\rm odd}}x_i$。输入对输出的配对倍率在原有 $u$ 对处为 $(u+1)(u+2)$，每点记录新增标签及段的原方向就能还原选择。恢复数及这些倍率的乘积在放宽连接条件后合计至多 $(Cm)^{Cm}$ 倍的输出源质量。该上界用所引证明的删边重数指数矩和 Hölder，只涉及输出源的总荷数，与距离无关。

固定四端。对第 $i$ 个标记置
$$
 \rho_i=\min\{d_i,r,\operatorname{dist}(x_i,\{a,b,c,e\})\}.
$$
两份输出中各两个普通端同号，故[逐点隔离估计 (1)](isolation.md)允许对普通端取 $l'$，忽略两普通端的互距。标记取 $\rho_i$。由 Ginibre 增边单调性先以半径固定的全空间自由矩控制有限盒输出。两份输出之积至多
$$
 (Cm)^{Cm} a_{l'}^2\prod_i b_{\rho_i}^2
 \le (Cm)^{Cm}a_{l'}^2 Y_r^m \prod_i \rho_i^{-3}.
$$
其中“半径固定”是指 $R$ 及全部格点在比较时已定。$S/r\le 6$。对每个外端 $v$，满足 $|x_i-v|_\infty< d_i/2$ 的点至多一个，否则两点距离将小于两者最近邻距离的最大者。故除至多四个例外外，$\rho_i\ge d_i/6$，例外也有 $\rho_i\ge l'$。于是
$$
 \prod_i \rho_i^{-3}\le C^m(S/l')^{12}\prod_i d_i^{-3}.
$$
外端求和权至多 $(\sum f_i)^4\le C a_R^{-2}$，包括充分大盒的重新定标只改变常数。$a_{l'}/a_R\le C(R/l')^3$，因为 $X_{l'}\le X_R$。所有固定次幂的 $S_0/l'$ 均可吸收进 $e^{Ct^2}$。

对满足 (4) 的点列，按标号树求和。树的选择至多 $m^m$ 种。固定一棵树后根的位置至多 $S^3$ 种，恰抵消 (4) 的 $S^{-3}$。逐个叶子求和，每条边至多付
$$
 \sum_{l\le |u|_\infty\le S}|u|_\infty^{-3}\le C(1+\log(S/l))\le C't^2 .
$$
同层盒数至多 $e^{Ct^2}$，且 $2^t\le m\le 2^{2t}+1$。这些费用连同 $(Cm)^{Cm}$ 合计至多 $e^{Cmt}$，证得 (7)。

## 单次应用与全尺度界

[一次切路和外端公式](countbound.md#标记数的依赖)给出
$$
 \sum_D\mathbb E_\Lambda N_D\le C P,\qquad
 \sum_{x\in Q_R}\mathbb E_\Lambda N_{\{x\}}^2\le C P,\qquad
 P\ge |Q_R|^{-3},\qquad P\le C Y_R.                                  \tag{8}
$$
前式对任一层成立。末式用[平移平均的一访界](../switch/visit/macro.md)，即 $\langle M^2\bar z_x^2\rangle\le C b_R$。此外同号连接事件 $E$ 满足
$\Pr_\Lambda(E)=d_\Lambda$，
$\mathbb E_\Lambda[1_E N]\ge P_\Lambda/2$，其中 $P_\Lambda,d_\Lambda$ 按盒内矩及盒内定标计算并趋于 $P,d$。这是拆开同一个访问点并反向四个端中的两个所得的[单点等式 (3)](jointgate.md)。

令 $J=\log_2 S_0$，在根盒一次取 $t=\lceil\sqrt J\rceil$，$l=1$，$W=e^{Bt}Y_R$。由 (6)–(8)，最后一组项期望至多
$$
 Y_R^2\sum_{m\in\mathcal M_t}\exp(Cmt-Bt(m-2))\le P Y_R
$$
只要 $B$ 足够大。确实 $m-2\ge m/3$，$\log(Y_R/P)\le C t^2$ 且 $m\ge2^t$。首两项合计至多 $C e^{C't} P Y_R$。故有 (1) 第一式。用
$P_\Lambda^2/4\le d_\Lambda\mathbb E_\Lambda N^2$ 再取盒极限得第二式。

## 多次应用与向内界

按相对根盒的二进深度分层，深度序列为
$$
 0,\ 1,\ 4,\ 16,\ 64,\ \dots
$$
第一次达到或超过 $J$ 时改取 $J$ 并终止。第 $j$ 层深度 $u_j$，参数 $t_j=\max(1,\sqrt{u_j})$（只在非末层用，故为整数），边长 $S_j=S_0 2^{-u_j}$，$r_j=\min(R,S_j)$。相邻层满足 (6) 的条件。记 $F_j=\sum_D\mathbb E_\Lambda N_D^2$，取 $Z=C_*Y_R\ge P$。由 (6)–(8)，
$$
 F_j\le e^{Ct_j}F_{j+1}+C W_j P
       +\sum_{m\in\mathcal M_{t_j}} e^{Cmt_j}Y_{r_j}^m W_j^{2-m},
 \qquad W_j=e^{Bt_j}Y_{r_j}\sqrt{Z/P}.
$$
递推到本层的累积系数至多 $e^{C_1 t_j}$，因为非末层的 $t_j$ 除最初两项外逐次加倍。固定足够大的 $B$ 后，末组乘累积系数至多
$C e^{-t_j}Y_{r_j}^2\sqrt{P/Z}$，用到 $m-2\ge\max(1,m/3)$。对各层求和至多 $C Y_R\sqrt{P Y_R}$。

又有 $\sqrt{\log(2R/r_j)}\ge c t_j$，因为 $S_0\le6R$。取 $A$ 足够大使中项乘累积系数至多 $C e^{-t_j} V_R\sqrt{P Y_R}$。末层由 (8) 贡献至多 $C e^{C_2\sqrt J}P$，也被 $C V_R\sqrt{P Y_R}$ 控制，因为 $V_R\ge e^{A\sqrt{\log(2R)}}Y_1$。求和并使用同一 Cauchy–Schwarz 即证 (2)。

## 传到磁场

取常值窗，令 $\xi=\sqrt{P/Y_R}$ 和 $\rho=|Q_R|K(Re_1)/Y_R$。由[六点反向交换与振幅截断 (6)](countbound.md#六点估计的截断)及该式后的尾估计，
$$
 \rho\le C\big(d+(\log(2R))^C \xi\big).
$$
具体地，在中心 $\pm\lfloor R/4\rfloor e_1$、半径 $\lfloor R/40\rfloor$ 的两小盒上以 $b_R$ 定标荷二平均。跨盒 $K(x-y)\ge K(Re_1)$ 产生 $\rho$，振幅 FKG 使截到 $[-T,T]$ 的两个平均之积与 $(\Re M)^2$ 的协方差至多 $C T\xi$。取 $T=(C\log(2R))^C$ 后由[荷二尾界](isolation.md)截断误差至多 $C R^{-17}$，由 (8) 可并入 $\xi$。由 (1) 及 $d\le1$，右端至多 $C e^{C\sqrt{\log(2R)}}\sqrt d$，得 (3)。

若沿一列 $V_R\le C_1Y_R$，选充分小的固定 $\delta>0$，使 $C_1 e^{-A\sqrt{\log(2/\delta)}}\le1/2$。则 $Y_{\lfloor\delta R\rfloor}\le Y_R/2$，由外壳求和及轴向比较知 $K(\lfloor\delta R\rfloor e_1)\ge b_R^2/2$。将小盒中心和半径都按 $\delta$ 缩小，使用[向内判据末段的定常截断](inward.md#得到正常数亏损)，得
$$
 1\le C_\delta(d+\xi+T\xi+T^{-1/2})\qquad(T\ge1).
$$
这里尾项只需[两盒乘积二阶矩 (12)](pointmirror.md)，故与 $R$ 无关。固定充分大的 $T$ 即有 $d+\xi\ge c_\delta$。由 (2)，$d\ge c C_1^{-1}\xi^3$，从而 $d$ 有一致正下界。由[荷二增长判据末节](chargecriterion.md)，正窗放大至光滑测试时实部负四阶累积量的下界保留，应用[场构造](../os/field.md)和[四阶重构判据](../os/gaussian.md)即得所述非高斯子列。

临界性用于逐点隔离估计中的滑动红外界及这里的场极限输入。上面的树估计与有限图反向本身不依赖临界性。新判据仍要求沿一列半径同时控制全部内尺度，单有 $Y_R$ 比对数增长快尚不够。没有证明该条件在实际临界模型中成立，也尚无固定端扭转刚度的一致上界。
