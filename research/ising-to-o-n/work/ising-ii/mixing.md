# XY 自由态从一臂概率到固定区域的混合

## 命题与范围

考虑最近邻铁磁 XY 模型。下文证明如下有限图不等式及其无限体积推论。记 $\mu$ 为 $\mathbb Z^d$ 上平移、$O(2)$ 不变的自由盒极限，$0<\beta<\infty$，$Q_n=[-n,n]^d\cap\mathbb Z^d$。若

$$
\liminf_n\frac{1}{|Q_n|^2}\sum_{x,y\in Q_n}\mathbb E_\mu(s_x\cdot s_y)=0, \tag{1}
$$

则每个固定有限集 $A$ 满足

$$
\lim_{R\to\infty}\left\|\mu_{A,Q_R^c}-\mu_A\otimes\mu_{Q_R^c}\right\|_{\mathrm{TV}}=0 . \tag{2}
$$

这里 $\|\nu\|_{\mathrm{TV}}=\sup_{|h|\le1}|\nu(h)|$。因而自由态尾平凡，所有子集上的限制也尾平凡。$\beta=0$ 时结论显然。三维在自由磁化率发散阈值 $\beta_\chi$ 的 (1) 可接[红外估计](../infrared/scale.md)，只需 $\chi_n=o(n^3)$。结论不要求外加场下磁化阈值与 $\beta_\chi$ 相同，也不比较任意边界条件所得的 Gibbs 态。这里没有得到随内区增大的统一尺度估计，也没有控制任意中间钉扎后的混合。

## 有限图估计

令 $V$ 为有限图顶点集，边权 $J_e\ge 0$ 包含逆温，$D=\max_x\sum_{e\ni x}J_e$。采用零外场自由边界。对任意单位向量 $v$，给定自旋后，对每条边 $ij$ 独立以

$$
1-\exp\{-2J_{ij}[(s_i\cdot v)(s_j\cdot v)]_+\}
$$

为概率开边。所得退火连通概率 $p(i,Y)$ 表示 $i$ 与集合 $Y$ 中至少一个顶点相连。由 $O(2)$ 不变性，这个数不依赖 $v$。写 $P(X,Y)=\sum_{i\in X}p(i,Y)$。

**命题 1。** 取 $X\subset S\subset H\subset V$，$Y\subset V\setminus H$。实函数 $|f(s_X)|,|g(s_Y)|\le1$。在固定各点象限时，$f$ 关于第 $i$ 个点的角有 Lipschitz 常数 $L_i$，在 $S\setminus X$ 上取 $L_i=0$。则

$$
\begin{aligned}
|\operatorname{Cov}(f,g)|
&\le 8 P(X,Y)+8 P(X,S^c)+8P(H,Y)\\
&\qquad +\pi\sum_{i\in S}(L_i+4D)p(i,H^c). \tag{3}
\end{aligned}
$$

整个右侧不显含 $Y$ 的体积。对渐近应用，$S,H$ 依次选定后才将 $Y$ 推向无穷。

### 两次使用单调回归

写 $s_i=(\sigma_i\cos\psi_i,\tau_i\sin\psi_i)$，$0\le\psi_i\le\pi/2$。固定 $\psi$ 后，$\sigma,\tau$ 是两组独立的零场铁磁 Ising 自旋，耦合分别为 $J_{ij}\cos\psi_i\cos\psi_j$ 与 $J_{ij}\sin\psi_i\sin\psi_j$。$\psi$ 的密度正比于两组 Ising 配分函数的乘积。该分解与幅度的 FKG 不等式可参看 [Benassi、Lees、Ueltschi，§3](https://wrap.warwick.ac.uk/id/eprint/90147/7/WRAP-Correlation-inequalities-classical-quantum-XY-models-17.pdf#page=7)。具体说，对于两个不同坐标，$\log Z$ 的混合偏导等于哈密顿指数混合偏导的期望，加上两组一阶偏导的协方差。前项为非负边系数乘二点函数，后项由同号系数与 Ising 第二 Griffiths 不等式非负。对余弦那组，两组一阶偏导的系数同时非正。故两组 $Z$ 的对数均为超模函数，$\psi$ 的密度满足格条件。

设概率密度或质量函数在有限个有序坐标的积上严格正且满足 FKG 格条件。对递增 $a(z_I)$，$h=\mathbb E[a\mid z_J]$ 在不交坐标组 $J$ 上递增。的确，调高 $z_J$ 后其余坐标的条件密度比递增，由条件 FKG 即得。令 $b(z_I)=\sum_{i\in I}\ell_i z_i$，$\ell_i\ge0$。若 $a$ 的增量在 $[0,b(y)-b(x)]$ 内（$x\le y$），则 $E=\{h\ge\mathbb E a\}$ 递增，因而

$$
\mathbb E|h-\mathbb E a|=2\operatorname{Cov}(a,1_E)
\le 2\sum_i\ell_i\operatorname{Cov}(z_i,1_E).
$$

若只知 $|a(y)-a(x)|\le b(y)-b(x)$，则将 $a$ 写作 $(b+a)/2-(b-a)/2$，得到

$$
\mathbb E\left|\mathbb E[a\mid z_J]-\mathbb E a\right|
\le 4\sum_i\ell_i\sup_{E\in\sigma(z_J)}|\operatorname{Cov}(z_i,1_E)|. \tag{4}
$$

首次在固定 $\psi$ 的两色符号上用 (4)，$I$ 取 $X$ 的两组符号，$J$ 取 $Y$ 的两组符号，每个 $\ell_i=1$。用 Edwards–Sokal 构造，固定一色 FK 边与另一色全部数据后，本色每个簇的符号为独立公平均匀符号。若包含 $i$ 的簇未触及 $Y$，翻转该簇不改变 $1_E$，故单个符号的协方差至多为该色条件连接概率。对 $\psi$ 平均得

$$
\mathbb E\left|\operatorname{Cov}(f,g\mid\psi)\right|\le 8P(X,Y). \tag{5}
$$

第二次将对 $\psi$ 用 (4)。此时仍有一色簇的界，但须换坐标轴。取 $v=(1,-1)/\sqrt2$，沿 $v$ 的符号翻转相当于交换原来的两个分量。于是 $\psi_i-\pi/4$ 变号。若该簇未触及 $H^c$，$E\in\sigma(\psi_{H^c})$ 不变。对旋转后的分解按簇翻转，得到

$$
|\operatorname{Cov}(\psi_i,1_E)|\le (\pi/4)p(i,H^c). \tag{6}
$$

### 从条件符号均值到局部幅度函数

对任一组耦合固定的铁磁 Ising 自由图，删除 $U$ 及其邻接边，可将删点前后的 FK 边单调耦合，使它们在原图中不连到 $U$ 的全部簇上一致。具体地，把被删边视作强制闭边。从 $U$ 开始广度优先揭示原图中接触已到达顶点的边，两个过程按同一顺序用同一均匀数抽取各自的条件状态。给定已揭示的边，较多的开边诱导较粗的连线边界。单边条件开边概率在端点已连接时为 $p_e$，未连接时为 $p_e/(p_e+2(1-p_e))$，故由有限 FKG 比较，未揭示部分的边缘开边概率也按此顺序。探索终止后两个过程与未到达部分的分界边均闭，内部剩余部分均为同一个自由 FK 律，可取相同实现。自适应顺序不改变边缘律，可按未揭示边数归纳，每一步给定联合历史后用各自已揭示状态的条件核。对相同的未到达簇用相同的公平均匀符号即可。

令 $F=\mathbb E[f\mid\psi]$，$G=\mathbb E[g\mid\psi]$。在两组条件符号模型中都将图限于 $S$，所得 $f$ 的均值记 $F_0(\psi_S)$。同样将图限于 $H^c$ 得 $G_0(\psi_{H^c})$。删点耦合给出

$$
\mathbb E|F-F_0|\le4P(X,S^c),\qquad
\mathbb E|G-G_0|\le4P(H,Y).
$$

后一式用到连接对称性和对较小一侧 $H$ 取并界。由 $|F|,|G|,|F_0|,|G_0|\le1$，两协方差之差至多为上述两项之和的两倍。$F_0$ 关于 $\psi_i$ 的 Lipschitz 常数不超过 $L_i+4D$，因为条件指数两色合计的一阶导数的绝对值至多为 $2D$，对条件概率求导时再减去均值。于是 (4)、(6) 给出 $|\operatorname{Cov}(F_0,G_0)|$ 不超过 (3) 最后一项。结合 (5) 和全协方差公式得到 (3)。

## 从块平均到一臂消失

在无限自由态用同一投影开边规则。开边概率是自旋的连续函数，故任意有限的联合边与自旋数据沿自由盒收敛。退火边律平移不变，有有限能量性质。具体说，固定边 $e=ij$ 的投影幅度 $a_i=|s_i\cdot v|,a_j=|s_j\cdot v|$ 后，在任意自由盒中，对排除 $e$ 的其余边的任意事件 $B$ 有

$$
\mathbb E[1_B\tanh(\beta a_i a_j)]
\le\mathbb P(B, e\text{ 开})\le(1-e^{-2\beta})\mathbb P(B).
$$

这是上一节单边条件式的平均。该式先对有限柱事件取极限，再以单调类推广。旋转不变性给出 $a_i a_j>0$ 几乎处处。故边的条件开闭概率均严格为正。由 [Burton–Keane 唯一性定理](https://www.statslab.cam.ac.uk/~grg1000/papers/USkeane.pdf#page=1)，几乎处处至多一个无限簇，此处不预设遍历性。

有限盒中 $\mathbb E[(s_x\cdot v)(s_y\cdot v)]=\mathbb E[a_xa_y1_{x\leftrightarrow y}]$。把右侧限制为在一个固定有限盒内连接，先令体积趋无穷再扩大连接盒，得到

$$
\tfrac12\mathbb E_\mu(s_x\cdot s_y)\ge
\mathbb E[a_xa_y1_{x\leftrightarrow y}]\ge
\mathbb E[a_xa_y1_{x\leftrightarrow\infty}1_{y\leftrightarrow\infty}].
$$

在 $Q_n^2$ 上平均和 Jensen 不等式给出右侧平均至少为 $(\mathbb E[a_01_{0\leftrightarrow\infty}])^2$。由 (1)，不存在无限簇。因此对每个固定 $x$，$p(x,Q_R^c)\to0$。

## 通过有限能量得到总变差

固定 $A$，令 $X$ 为其外邻点。固定 $s_A=t$ 时，给定补集的 DLR 密度 $r(t\mid s_X)$ 只含与 $A$ 相交的边，相对于归一化 Haar 乘积 $m_A$ 满足

$$
M_A^{-1}\le r(t\mid s_X)\le M_A,\qquad M_A=\exp\Big(2\sum_{e\cap A\ne\varnothing}J_e\Big).
$$

$f_t=r(t\mid s_X)/M_A$ 可取 $L_i=2D$。对于 $X\subset S\subset H\subset Q_R$ 和有限的 $Y\subset Q_R^c$，(3) 右侧可将 $P(X,Y), P(H,Y)$ 换成 $P(X,Q_R^c),P(H,Q_R^c)$。所有右端事件现在只涉及有限距离的首次出界。先对连续 $g$ 在大自由盒中取极限，所得上界对可测 $|g|\le1$ 仍成立，因连续函数在有限维边缘的 $L^1$ 中稠密。再由条件鞅逼近，允许整个 $Q_R^c$ 上的有界可测函数。给定 $|h(t,s_{Q_R^c})|\le1$，对每个 $t$ 取 $g=h(t,\cdot)$，将所得界乘 $M_A$ 后按 $m_A(dt)$ 积分，即得 (2) 的同一上界。先固定 $S$ 令 $P(X,S^c)$ 小，再扩大 $H$ 令固定求和 $\sum_{i\in S}p(i,H^c)$ 小，最后增大 $R$ 即证 (2)。

## 回到 Ising 和一般维数

* Ising 只需 (5) 的单色版本，直接以 $4\sum_{i\in X}p(i,Y)$ 控制固定块和任意外部观测的协方差。在任意维最近邻平移不变自由极限中，块平均趋零同样通过 Burton–Keane 推出一臂消失。故在只求平面纯性时，Ising II 的任意钉扎外比值估计有更弱的替代。
* 一般 $O(N)$ 的单分量投影 FK、无限簇排除及固定所有幅度后符号的 (5) 都成立。特别是任意尾事件对每个固定全局反射几乎处处不变。理由是给定其余坐标、投影绝对值和 FK 边后，所有有限簇的符号是独立公平均匀符号（逐个固定有限簇翻转，取自由盒极限）。所有簇有限时，尾事件对有限簇的符号改动不变，故按独立尾律为条件常量，整个符号翻转也不改变它。这给出尾条件下单点分布均匀。$N>2$ 时幅度位于单纯形，证明 (4) 所用的全体坐标乘积序不再直接适用，故尚未由此推出完整的 (2)。
