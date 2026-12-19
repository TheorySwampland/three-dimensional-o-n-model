# 球面模型中局部削弱所见的奇异质量

取三维最近邻铁磁单位球面，$2\le N<\infty$，固定 $\beta>0$，假设最大平移不变态磁化长度 $m_*=0$。记 $\pi$ 为[唯一平移不变 Gibbs 态](../continuity/sphere.md)，它是极端 Gibbs 态。令 $\eta$ 为任意零场有限铁磁图的局部极限，采用[球面回路](../continuity/return.md)的假设。沿用该文的
$$
 W(p)=\exp\left[\beta\sum_{ij}(p_i p_j-1)s_i\cdot s_j\right],\qquad
 Z_\lambda(p)=\lambda(W(p)),\qquad L(p)=Z_\eta(p)/Z_\pi(p),
$$
其中 $p\in(0,1]^{\mathbb Z^3}$，$\operatorname{supp}(1-p)$ 有限。总变差取事件概率差的上确界。

## 精确公式

对任意有限集合 $A$，
$$
 \boxed{\quad \inf_{p:\,p|_A=1} L(p)
       =1-\|\eta-\pi\|_{\rm TV}=:c .\quad}                           \tag{1}
$$
只用有理 $p$ 也一样。特别地，若存在任何真正不同的极限，其相对于平稳态的削弱配分比在任意远处必有同样大小的严格缺口。反之，只要在离任一指定位置越来越远的全部有限支撑上有一致下界 $1-o(1)$，便得到 $\eta=\pi$。仅有逐个固定形状平移时的估计还不够。

由[绝对值记录](../ising-ii/scalar.md)，
$$
 \eta=c\pi+\xi,\qquad \xi\perp\pi,\qquad
 \xi_r\perp\pi_r,\qquad r_i^a=|s_i^a| .
$$
下标 $r$ 指只保留每个点的各坐标绝对值。这两份奇异的记录可由记录的尾事件区分。由于 $W(p)>0$，立即有 $L(p)\ge c$。

令 $V\supset A$ 为有限盒，$B\subset V^c$ 为另一有限集。对每个 $i\in B$ 独立地按概率向量 $((r_i^a)^2)_{a\le N}$ 抽取 $n$ 个颜色，记各色计数为 $k_i^a$。给定自旋后，整个记录 $k$ 的概率为
$$
 H_k(r)=\prod_{i\in B}\frac{n!}{\prod_a k_i^a!}
                   \prod_a(r_i^a)^{2k_i^a}.
$$
在[带标号积分 (3)–(5)](../continuity/return.md)中，于 $(i,a)$ 放入 $2k_i^a$ 枚标号，采用任意固定的逐条路径完成规则，所得共同路径权记作 $dw_k$，并在其中乘入这里的多项式系数。令 $\mathbb P$ 为先按 $\pi(H_k)$ 选记录、再按条件完成路径的分布，即
$$
 \mathbb P(k,d\gamma)=Z_\pi(p_{\rm end})\,dw_k(\gamma).
$$
这是概率律。对于任何 $0\le f(k)\le1$，
$$
 \mathbb E_\mathbb P\left[f(k)L(p_{\rm end})\right]
 \le\sum_k f(k)\eta(H_k),\qquad
 \mathbb E_\mathbb P f(k)=\sum_k f(k)\pi(H_k).                         \tag{2}
$$
仅 $\pi$ 一侧需要完成质量无损。$\eta$ 一侧只需所有削弱后的带标号积分非负，因而只要这个条件成立，(1) 也适用于未假设有限图逼近的 Gibbs 态。


## 与标号数无关的避开估计

在 $\pi$ 下给定全部绝对值和符号，每色按相应 Ising 耦合及符号生成 FK 边。写
$$
 \epsilon(A,V)=\sum_{a=1}^N
           \Pr_\pi(A\leftrightarrow V^c\text{ 在颜色 }a\text{ 的 FK 图内}).
$$
由[平稳环境的标量后验](../ising-ii/scalar.md)，每色在 $\pi$ 典型半径上没有无限 FK 簇，故固定 $A$ 时 $\epsilon(A,V)\to0$。还有
$$
 \mathbb P\{\operatorname{supp}(1-p_{\rm end})\cap A\ne\varnothing\}
                         \le\epsilon(A,V).                            \tag{3}
$$
这是对所有 $B,n$ 同时有效的上界。先在偶周期盒使用球面回路的配对表示。给定绝对值，标号逐点逐色为偶，$H_k$ 不改符号和各色偶重图的条件律。正重数边都包含在相应的 FK 图内。若路径削弱了 $A$ 的一点，则沿该路径有某色从 $B$ 进入 $A$。对 $k$ 求和时 $\sum_k H_k=1$，故只付上述 FK 事件的原始概率，无须为所有标号分别付费。对有限步前缀和从 $A$ 到 $V^c$ 的固定盒连通事件传局部极限，再放开步数即得 (3)。

## 只用远处的削弱

任给 $\delta>0$，固定 $V$ 后可选 $B\subset V^c$、$n$ 和 $f$ 使
$$
 \sum_k f(k)\pi(H_k)\ge1-\delta,\qquad
 \sum_k f(k)\xi(H_k)\le\delta .                                       \tag{4}
$$
事实上先用只读 $V^c$ 的绝对值尾事件区分 $\pi,\xi$。再在两测度之和下以有限个点的平方坐标的连续函数逼近，函数值域取在 $[0,1]$。把这些平方坐标换成 $k_i^a/n$ 即得所需 $f$，因为对固定 $B$，多项采样的经验频率依概率一致逼近其参数。

记 $I_A$ 为 (1) 左端。由 (2)–(4)，
$$
 (I_A-c)[1-\delta-\epsilon(A,V)]
 \le \mathbb E_\mathbb P[f(k)(L(p_{\rm end})-c)]\le\delta .
$$
先取 $V$ 使 $\epsilon(A,V)<1/2$，再令 $\delta\downarrow0$，得 $I_A=c$。有限支撑下配分比连续给出有理版本。

同一证明还有一个概率结论。选上述标号记录使 (4) 的 $\delta\to0$，则对每个 $t>0$，
$$
 \mathbb P\{L(p_{\rm end})>c+t\}\le\delta+\delta/t .                   \tag{5}
$$
因此只需对这类实际终点读数排除趋向小于一的常数。标号集向外移动并先放大 $V$，还可要求其随机削弱范围以概率趋一避开任意预先指定的有限内区。


## 可以完全删除一个环带

在 (4) 中可以把 $B$ 扩成一个厚环带 $Q_b\setminus Q_a$，只须选择 $V=Q_a$，让 $f$ 忽略多余点即可。固定这样的 $B$ 后，允许将 $n$ 任意增大。在实际完成路径的联合律下，
$$
 \mathbb E_\mathbb P p_{{\rm end},i}^{\,2}
       \le \frac{N+6\beta}{2n}\qquad(i\in B).                          \tag{6}
$$
事实上，先固定偶周期图上的全重数、配对和标号。记 $d_i$ 是边副本在 $i$ 的总度。初始半边数 $d_i+2n$，最后剩余未触碰的半边数 $d'_i\le d_i$ 都是偶数。每次在 $i$ 消去一对时，若消去前有 $2l$ 个半边，所附加的 $u$ 按 $(N+2l-2)u^{N+2l-3}du$ 取样。这些变量条件独立，直接来自[配对展开](../continuity/return.md#参考态的质量无损)。因 $p_{{\rm end},i}$ 是它们的积，条件二阶矩恰为
$$
 \prod_{l=d_i'/2+1}^{d_i/2+n}\frac{N+2l-2}{N+2l}
  =\frac{N+d_i'}{N+d_i+2n}.
$$
对标号计数求和后，$d_i$ 的均值不超过 $6\beta$，理由是偶标号对原重数的总权保持不变，而每条边的总重数均值为 $\beta$ 乘点积均值。先限制完成的步数传热力学极限，后放开步数即得 (6)。

将终点在 $B$ 上全部置零，保持其它点不动，记所得向量为 $q$。两个配分的逐构形比较给
$$
 |\log L(q)-\log L(p_{\rm end})|
        \le12\beta\sum_{i\in B} p_{{\rm end},i}.
$$
给定 $B$，右侧由 (6) 依概率趋零。且无论 $n$ 如何增大，$B$ 外的额外削弱都在从 $B$ 出发的各色 FK 簇的并内。具体地，对任一 $D\supset B$，削弱离开 $D$ 的概率至多是各色 $B\leftrightarrow D^c$ 概率之和，证明同 (3)。故可在选定 $B$ 后、增大 $n$ 之前先给额外削弱指定有限外界。

因此，对每个 $A$，(1) 的下确界即使限定为下列削弱仍然等于 $c$。任意预先指定内半径下限和正整数函数 $w$，要求 $p$ 在某个符合此下限的 $Q_b\setminus Q_a$ 上恒等于零，$b-a\ge w(a)$，仍在 $A$ 上恒为一。这里零值按连续延拓理解。证明取 $a$ 足够大使 (3) 的右侧很小，按 (4) 选择并扩大 $B$，再用 (5)–(6) 及上面的对数比较选定一次路径。**不能**据此将环带以外的削弱也删掉。


## 单层隔离和任意内区

实际上还可以把环带移到它的**最外一层**。若 $q|_{\partial Q_b}=0$，则壳层内外没有相互作用。无论内侧 $q$ 是什么，$\eta_q,\pi_q$ 在 $Q_{b-1}$ 上都是该内区同一个自由 Gibbs 律，与其外独立。因而任意只改变内区边权和单点权的正密度因子在 $L(q)$ 中完全抵消。特别地，内侧 $q$ 可全部恢复为一，也可全部置零。令
$$
 \mathcal S_b=\{q\in[0,1]^{\mathbb Z^3}:\quad
 |\operatorname{supp}(1-q)|<\infty,\quad
 q|_{Q_{b-1}}=1,\quad q|_{\partial Q_b}=0\}.
$$
则有全列结论
$$
 \boxed{\qquad \lim_{b\to\infty}\inf_{q\in\mathcal S_b}L(q)=c .\qquad} \tag{7}
$$
确实，(4) 对所有充分大的 $b$ 均可取 $B=Q_b$，使 $f$ 忽略其余坐标。先用 (5)–(6) 得到在 $Q_b$ 全删的削弱，再恢复 $Q_{b-1}$ 内部。任何 $q$ 下仍有 $L(q)\ge c$。此处不再需要 (3) 的内侧避开条件。

记录本身也可作此改动。每个 $b$ 在 $B=Q_b$ 各点取足够多标号，按 $\mathbb P$ 采样，最后将内侧恢复、壳层全删。所得 $q_b$ 满足 $L(q_b)\to c$ 依概率。对于任一 $D\supset Q_b$，还满足
$$
 \mathbb P\{\operatorname{supp}(1-q_b)\not\subset D\}
 \le\sum_{a=1}^N
       \Pr_\pi(\partial Q_b\leftrightarrow D^c\text{ 在颜色 }a\text{ 的 FK 图内}) .
$$
越出 $D$ 的路径必经过 $\partial Q_b$，故右侧只从壳层计。特别地，(7) 可附加 $\operatorname{supp}(1-q)\subset D_b$，只须选 $D_b$ 使此上界趋于零。


## 远处总磁化增量的精确公式

现在取 $N\ge4$。设普通自由盒 $Q_R$ 的精确中心沿一列收敛到 $\eta$。下文 $R\to\infty$ 均沿此列。取 $a_R=C_\beta\log R/R$，常数如[单点纵场判据](../embedding/association/center.md)。对固定的有限削弱 $q$，记 $m^q_{R,x}(t)$ 为边强度 $\beta q_i q_j$、全盒每点加同一 $tX$ 场时 $X_x$ 的均值，$m_{R,x}(t)$ 为原边强度的值。所有点的场强都相同，即使 $q_i=0$。令 $\mathcal B_b$ 为有限支撑削弱中在整个 $Q_b$ 上取零的那些。则
$$
 \boxed{\quad
 -\log c=\lim_{b\to\infty}\sup_{q\in\mathcal B_b}
  \lim_{R\to\infty}
  \int_0^{a_R}\sum_{x\in Q_R\setminus Q_b}
               [m^q_{R,x}(t)-m_{R,x}(t)]\,dt .
 \quad}                                                              \tag{8}
$$
约定 $-\log0=+\infty$。内层极限对每个固定 $b,q$ 均存在，甚至可把 $Q_b$ 换成任意依赖 $b,q$ 但不依赖 $R$ 的有限集合。特别地，若 $\eta\ne\pi$，则完全删除任意足够大的内盒并在其外适当削弱，必有**严格正**的远处总磁化积分增量。若 $\eta\perp\pi$，这些增量无界。这里必须保留有符号差。

确实，记原自由盒在 $t$ 场的期望为 $\lambda_{R,t}$。对固定 $q$，
$$
 \partial_t\log\lambda_{R,t}(W(q))=\sum_{x\in Q_R}
               [m^q_{R,x}(t)-m_{R,x}(t)] .
$$
由[正场一致去边](../embedding/association/center.md#从纵向试验恢复局部律)，$\lambda_{R,a_R}$ 的局部极限为 $\pi$。因此全盒积分趋于 $-\log L(q)$。任何固定有限点集的贡献绝对值至多为其点数乘 $2a_R$。最后用 (7) 及内区任意性。这一证明对 $a_R\downarrow0$、$R a_R/\log R\to\infty$ 同样适用。

### 局域估计

记 $d_{ij}=\beta(1-q_i q_j)$，$D=\sum_{ij}d_{ij}$。有
$$
 |\log L(q)|\le C_N e^{2D}
 \liminf_{R\to\infty}
 \sum_{ij}d_{ij}\int_0^{a_R}
       [m_{R,i}(t)+m_{R,j}(t)]\,\frac{dt}{t}.                            \tag{9}
$$
与 (8) 合用时可把整个内区恢复为一再用此式，因而右侧只读 $\partial Q_b$ 的一阶内邻以及更远处的点。

把各边强度改成 $\beta-sd_{ij}$，$0\le s\le1$，记均值为 $m^s_i(t)$，记 $Y$ 为与 $X$ 正交的自由坐标。由[仿射观测比较 (12)](../ising-ii/cavity.md#仿射观测的无常数版本)，
$$
 \left|\partial_t\langle s_i\cdot s_j\rangle_{s,t}\right|
 \le N\sum_x [\langle Y_iY_x\rangle_{s,t}+
              \langle Y_jY_x\rangle_{s,t}]
 =\frac{N}{t}[m^s_i(t)+m^s_j(t)] .
$$
这里 $s_i$ 为自旋，$s$ 为插值参数。对点积的每个分量，可分别选含该轴与 $X$ 的余维至少二的子空间。横向核由未受场对称性相同，等号用 Ward 行和。给定垂直于 $X$ 的投影，余下符号是正场铁磁 Ising，削弱后条件符号均值只减，而投影边缘概率比至多 $e^{2D}$。故 $m^s_i(t)\le e^{2D}m_{R,i}(t)$。先对 $s$ 积分恢复 $\partial_t\log\lambda_{R,t}(W(q))$，再对 $t$ 积分，得到 (9)。这个上界仍随削弱边总量指数增长，尚未从 (8) 消去共同质量不足一的可能。


### 场可截在中间环带

(8) 中产生增量的纵场本身可以完全避开内区和盒边。取 $l_R\to\infty$，$2l_R\le R$，$u_R\to\infty$ 且 $u_R^3(\log l_R)/l_R\to0$。仅在
$$
                      D_R=Q_{l_R}\setminus Q_{u_R}
$$
加场 $t$，上端取 $a_{l_R}$，将 (8) 内层求和集改成 $D_R$ 并按这一场读取两磁化，等式保持。这里 $l_R$ 可增长得任意慢。

先在 $Q_{l_R}$ 全部加入 $a_{l_R}$，外部不加。证明正场的固定内窗收敛时只需在此盒内使用[加权旋转 (1)](../ising-ii/positive.md#加权旋转)，取指数距离在半径 $\lfloor3l_R/4\rfloor$ 处截为常数。权差只出现在有正场下界的边，左侧无场区域贡献为零，仍得半径 $\lfloor l_R/2\rfloor$ 处相同的横向尾和界。随后照常施加锁定场及跨界补偿，故原盒的内窗极限为 $\pi$。去掉 $Q_{u_R}$ 的场时，指数总改变量至多 $a_{l_R}|Q_{u_R}|=o(1)$，不改极限。现在对只加在 $D_R$ 上的场用相同的配分导数积分即可。于是若有严格异常，就必须能在任意这样选择的中间环带上检测到同一增量。


这给出不含自由盒列的读法。对任一零场铁磁有限图局部极限 $\eta$，令
$$
 D_l=Q_l\setminus Q_{u_l},\qquad
 A_l(s)=\Phi_N\left(a_l\left|\sum_{i\in D_l}s_i\right|\right),\qquad
 \Phi_N(v)=\int_{S^{N-1}}e^{v\sigma_1}\,d\sigma ,
$$
其中 $u_l^3(\log l)/l\to0$，$u_l\to\infty$，球面积分归一化。则
$$
 \boxed{\qquad
 \lim_{l\to\infty}\frac{\eta_q(A_l)}{\eta(A_l)}
   =\frac1{L(q)}\qquad
 \text{对每个固定有限削弱 }q .
 \qquad}                                                             \tag{10}
$$
事实上先在固定 $l$ 传有限图极限。上述横向估计仅涉及 $Q_l$ 内强度上界，因而在所得态上仍成立。再以同一锁定、去边和小内区删场估计送 $l\to\infty$。按任一轴向对 $D_l$ 加场后，$W(q)$ 的读数趋于 $\pi(W(q))$。由于两读数在加场前均有内部正交对称，平均加场方向给 (10)。因此若 $\eta\ne\pi$，必有远处有限削弱使更远处角平均场权的期望在极限中严格增加。由 (7) 能实现的极限比的上确界为 $1/c$，其中 $c=0$ 时取无穷。


### 单一阶矩的反向变化

在 (10) 中若 $L(q)<1$，任取 $1<\rho<1/L(q)$。对所有充分大的 $l$，必有正整数 $k_l=O_\rho(l^2\log l)$ 使
$$
 \eta_q\left(\left|\sum_{D_l}s_i\right|^{2k_l}\right)
 \ \ge\ \rho\,\eta\left(\left|\sum_{D_l}s_i\right|^{2k_l}\right).
$$
这是因为 $\Phi_N$ 的偶次项非负，且 $a_l|D_l|=O(l^2\log l)$。在次数 $m\ge 4e a_l|D_l|$ 处，每项绝对值至多 $(e a_l|D_l|/m)^m$，尾和一致趋零，而 $\eta(A_l)\ge1$。所以若全部保留项的比均小于 $\rho$ 就与 (10) 矛盾。没有得到阶数不依赖于 $l$ 的结论。

若把削弱以边强度递减的方式一条一条施加，则至少一步中有一条键 $ij$ 满足
$$
 \operatorname{Cov}\left(s_i\cdot s_j,
                  \left|\sum_{D_l}s_x\right|^{2k_l}\right)<0 .
$$
此处的态按已经改变的边强度重加权。若在 (7) 取 $q\in\mathcal S_b$，这条键可限定在 $Q_{b-2}$ 之外，且与 $D_l$ 的距离趋于无穷。因此只证明这类高阶矩的增键单调性也足以排除异常。


也可只用二键，代价是加一个远处的公共点。固定 $q$ 如上，将 $D_l$ 各点以强度 $t$ 连到同一新增球面自旋 $g$，沿用 (9) 的边强度插值 $s$，相应律记为 $\eta_{s,t}$。令 $C_{ij}=s_i\cdot s_j$，则
$$
 \log\frac{\eta_q(A_l)}{\eta(A_l)}
 =-\sum_{ij}d_{ij}\int_0^1 ds\int_0^{a_l}dt
                    \sum_{x\in D_l}\operatorname{Cov}_{\eta_{s,t}}(C_{ij},C_{xg}).
$$
等式直接由对数配分的两个偏导相换得到，新增点的先验积分恰为 $A_l$。所以若 $L(q)<1$，则在固定的某条削弱边 $ij$、一列趋大的 $l$ 以及相应的 $x_l\in D_l$、$0<t_l<a_l$、$0<s_l<1$ 上，有
$$
 \operatorname{Cov}_{\eta_{s_l,t_l}}(C_{ij},C_{x_l g})
 \le-\frac{-\log L(q)}{2D\, a_l |D_l|}
 \le -\frac{c(q,\eta)}{l^2\log l}.
$$
在 $x_l$ 上可以重复取点，但其离固定边的距离趋于无穷。这里只要求一个具体的方向和强度范围，并未证明这一负协方差无法出现。
