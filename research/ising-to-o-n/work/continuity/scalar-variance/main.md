# 三维正磁化 Ising 的截断二点与长波方差

取 $\mathbb Z^3$ 上零场最近邻 Ising，$\beta>0$，每条无向边权为 $\exp(\beta\sigma_x\sigma_y)$，$\nu^+$ 是全正边界盒的无限体积极限。记 $|x|=|x|_\infty$。

**定理。** 若 $m=\nu^+\sigma_0>0$，则有 $c,C>0$，只依赖 $\beta,m$，使
$$
 0\le \operatorname{Cov}_{\nu^+}(\sigma_x,\sigma_y)
          \le C \exp\big(-c |x-y|^{1/8}\big).                      \tag{1}
$$
全负边界态有同一协方差。结合平移遍历态的正负边界分类，对于任意均值非零的平移遍历 Gibbs 态 $\nu$，任意实 Schwartz 函数 $f$，所有实 $R\ge1$，
$$
 \operatorname{Var}_\nu\left(R^{-5/2}
                    \sum_{x\in\mathbb Z^3} f(x/R)\sigma_x\right)
 \le C' R^{-2}\sup_{u\in\mathbb R^3}(1+|u|)^8 |f(u)|^2.            \tag{2}
$$

证明 (1) 不需要分类、临界点位置或先验衰减率。[自旋估计](signal.md)和[路径估计](path.md)给出所用两个引理的独立证明。关键是把同一对随机流按两种次序读取。先把所有有限簇独立着色，利用正磁化给出大范围内必须多次接近鬼簇的估计。再只固定两流的逐边奇偶性，此时已有确定的长路径，而每条未开边仍有独立的开通机会。

## 有限图的两个恒等式

用有限格盒 $\Lambda$，把盒外的正边界合并为鬼点 $g$。格盒内每条边强度 $J_e=\beta$，从边界点到 $g$ 的边强度为 $\beta$ 乘其盒外邻点数。记正边界自旋律为 $\mu_\Lambda$。在包含 $g$ 的全图上可先将鬼自旋也取均匀符号，保持所有耦合，再把各普通自旋乘鬼自旋，得到 $\mu_\Lambda$。对 $A\subset\Lambda$，写 $A^\sharp=A$ 若其大小为偶数，否则再加入 $g$。记 $\sigma_A=\prod_{v\in A}\sigma_v$，
$$
 Z(B)=\sum_{\partial n=B}\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 G_A=\mu_\Lambda(\sigma_A)=Z(A^\sharp)/Z(\varnothing).
$$
这里 $n_e$ 取非负整数，$\partial n$ 是关联边重数之和为奇数的点集。后一式逐边展开指数、逐点求符号平均即得。对单点和两点简写 $G_x,G_{xy}$。

固定不同的 $x,y\in\Lambda$。取独立随机流 $n_1,n_2$，各自权如 $Z$ 的求和项，源集分别为 $\{x,y\},\varnothing$，记联合律为 $\mathbb P_\Lambda$。把 $n_1+n_2>0$ 的边看作开边，记鬼簇为 $K$。对任意 $A\subset\Lambda$，记 $E_A$ 为每个非鬼簇均与 $A$ 交于偶数个点的事件。则
$$
        \mathbb P_\Lambda(E_A)=
            \frac{G_{\{x,y\}\triangle A}G_A}{G_{xy}}.               \tag{3}
$$
证明时固定总重数 $n=n_1+n_2$，将每条边的 $n_e$ 份分别标号。分配给第二流的副本集若规定其边界为 $B$，可行的充要条件是每个连通分量内 $B$ 点为偶数。充分性由分量内两两配对并沿路取对称差。所有可行 $B$ 的分配数相等，因为与任一固定可行副本集取对称差，给出同空边界分配间的双射。标号分配数乘 $\prod_e J_e^{n_e}/n_e!$ 恰还原两流权。由于 $\partial n=\{x,y\}$，把第二流边界从空改为 $A^\sharp$ 后第一流的边界变成 $(\{x,y\}\triangle A)^\sharp$。鬼簇上的偶数条件由其余分量和总偶数推出。对 $n$ 求和得到 (3)。

第一流的奇数边上必有 $x$ 到 $y$ 的路径，因为这张子图的奇度点恰为 $x,y$。在 (3) 取 $A=\{x\}$，则 $E_A$ 恰为 $x\in K$。于是
$$
       G_{xy}-G_xG_y=G_{xy}\,\mathbb P_\Lambda(x\notin K).        \tag{4}
$$

再给每个非鬼簇独立赋一个等概率符号，鬼簇赋正，写 $\eta_v$ 为所得点符号。给定两流，$\eta_A$ 的条件期望恰为 $\mathbf1_{E_A}$。由 (3)，对任意符号构形函数 $F$，
$$
 \mathbb E_\Lambda F(\eta)=
   \frac{(\mu_\Lambda\otimes\mu_\Lambda)
       \big[\sigma_x\sigma_y F((\sigma_v\tau_v)_{v\in\Lambda})\big]}
        {G_{xy}} .                                                  \tag{5}
$$
等式在符号单项式上已证，展开各单构形指示即得一般情形。这里 $\sigma,\tau$ 是独立样本，分子中的因子 $\sigma_x\sigma_y$ 可取负号。对 $F\ge0$，只做上界时可将该因子去掉。

## 固定窗口的避开概率

对有限非空 $U\subset\Lambda$，在 $K\cap U=\varnothing$ 时，条件于两流，$\sum_{v\in U}\eta_v$ 的律关于零对称。由 (5)，
$$
 G_{xy}\,\mathbb P_\Lambda(K\cap U=\varnothing)
 \le 2(\mu_\Lambda\otimes\mu_\Lambda)
                   \left(\sum_{v\in U}\sigma_v\tau_v\le0\right).
$$
固定 $x,y,U$ 送格盒趋于全格，结合[自旋估计 (2)](signal.md)，得到
$$
 \limsup_{\Lambda\uparrow\mathbb Z^3}
 G_{xy}\,\mathbb P_\Lambda(K\cap U=\varnothing)
 \le 2\exp\left(-c_0\beta m^4
                \frac{|U|^2}{{\cal E}(\mathbf1_U)}\right),
 \qquad {\cal E}(\mathbf1_U)=\sum_{v,w\in U}(1+|v-w|)^{-1}.          \tag{6}
$$
保留左侧的 $G_{xy}$ 可省去任何两点下界。这里只对自旋的有限维分布取极限，未使用无限体积流的存在或无限簇唯一性。

## 同时控制所有候选路径

选整数 $r\ge1$，稍后只依赖 $\beta,m$ 固定。记 $R=|x-y|$，先设 $R\ge2r$。用[路径引理一](path.md)的 $k$ 和盒族，令 $\mathcal B$ 为存在一族、其中至少一半盒不触及 $K$ 的事件。对于该族内任意至少 $k/2$ 个盒的并集 $U$，
$$
 |U|\ge k(2r+1)^3/2,\qquad
 {\cal E}(\mathbf1_U)\le C_1r^2 |U| .
$$
因此 (6) 的右侧至多 $2e^{-c_2\beta m^4 rk}$。固定 $R$ 时盒族及其子族只有有限多个，对它们用并集界得
$$
 \limsup_\Lambda G_{xy}\,\mathbb P_\Lambda(\mathcal B)
                    \le 2(2C_0)^k e^{-c_2\beta m^4 rk}.              \tag{7}
$$
选 $r$ 使 $c_2\beta m^4 r\ge1+\log(2C_0)$，此后 (7) 至多 $2e^{-k}$。

在 $\mathcal B^c$ 上，任何从 $x$ 走到距 $x$ 为 $R$、未离开 $Q(x,R)$ 的最近邻路径 $P$ 都满足
$$
 \big|\{v\in K:\operatorname{dist}_1(v,P)\le 6r\}\big|
           \ge k/2\ge b_r R^{1/4},\qquad b_r=\tfrac12(32r)^{-1/4}.
                                                                    \tag{8}
$$
确实，对应族的每盒与路径相交，超过半数盒另含鬼簇点，半径 $r$ 的盒的格距直径至多 $6r$，且不同盒互不相交。

## 在固定奇边后接通

取 $D=6r$，只用包含 $Q(x,R+D+1)$ 的充分大格盒。条件于两流各自的逐边奇偶性。源集限制此时已完全确定，所有边的重数按流、按边独立，分别服从参数 $J_e$ 的 Poisson 权在对应奇偶类上的归一化。若有一份奇数，该边必开。若两份皆偶，该边关闭的条件概率是 $(\cosh J_e)^{-2}$。故这恰是[路径引理二](path.md)的独立边模型，可取 $p=1-(\cosh\beta)^{-2}>0$。

在第一流奇边中按固定规则取一条 $x$ 至 $y$ 的简单路径，截到首次触及 $|v-x|=R$，所得路径为 $P$。鬼点只在格盒边界处有邻点，所以即使全路径经过鬼点，截取的部分仍在普通格点中。该路径在上述条件下是确定的，每条边均常开。因而 $x\notin K$ 时 $P\cap K=\varnothing$。再若 $\mathcal B^c$ 成立，则 (8) 也成立。由路径引理二，条件于任意允许的奇偶性，
$$
  \mathbb P_\Lambda(x\notin K,\ \mathcal B^c\mid\text{两流的奇偶性})
                         \le C e^{-c R^{1/8}} .                     \tag{9}
$$
应用引理时仅用 (8) 放大事件，没有条件于 $\mathcal B^c$。因此独立开边的条件没有被破坏。

最后平均 (9)，用 $G_{xy}\le1$，再结合 (4)、(7)，送 $\Lambda\uparrow\mathbb Z^3$，
$$
 0\le\operatorname{Cov}_{\nu^+}(\sigma_x,\sigma_y)
             \le 2e^{-k}+C e^{-c R^{1/8}} .
$$
由 $k>(R/(32r))^{1/4}$ 得 (1)。小距离及同点只要增大常数。

## 实尺度的方差

正负边界由整体反号互换，故两者的截断二点相同。使用平移遍历态分类，将均值非零的 $\nu$ 取为这两态之一。记 $a_z=\operatorname{Cov}_\nu(\sigma_0,\sigma_z)$，则 (1) 给 $\sum_z |a_z|<\infty$。Schwartz 衰减保证在每个实 $R>0$ 下格点和绝对收敛。对每个 $z$ 用 Cauchy 不等式，
$$
 \operatorname{Var}_\nu\left(R^{-5/2}\sum_x f(x/R)\sigma_x\right)
             \le R^{-5}\sum_z |a_z|\sum_x |f(x/R)|^2 .
$$
当 $R\ge1$ 时，按 $jR\le |x|<(j+1)R$ 分组，每组至多 $C(j+1)^3R^3$ 点。对 $j\ge0$ 求和即得 (2)，从而该方差沿全部正实尺度趋于零。
