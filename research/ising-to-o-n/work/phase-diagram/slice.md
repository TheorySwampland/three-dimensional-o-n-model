# Q1　固定链长后的变温亏损

三维，任意有限 $N\ge3$。沿用[弱场开链](recolor.md)的记号，写 $m_\beta=m_*(\beta)$，
$$
 b_\beta=\nu_\beta(X_0X_{e_1}-Y_0Y_{e_1}),\qquad
 \rho_\beta=\frac{6\beta b_\beta}{m_\beta},\qquad
                  \alpha_\beta=\frac1{\rho_\beta}
                  \ \ge\frac1{6\beta m_\beta}
$$
（只在有序点定义后两者）。取 $a<b$ 均有序，变温时保持盒和场不变。取极限时 $h\downarrow0$，$n$ 偶，$h n^3\to\infty$。

## 一　用链长门槛把温度响应分成两项

对非空长度集合 $E\subset\mathbb Z_{\ge0}$，在[按场腿数取根](../periodic-threshold/chain.md)的律 $\mathbb P^\circ$ 下再条件于 $\ell\in E$，以 $\mathbb E_E^\circ$ 表示期望。定义
$$
 \begin{aligned}
  \mathcal L_E&=\mathbb E_E^\circ\ell,\qquad
  \mathcal D_E=\mathbb E K-\mathbb E_E^\circ(K-\ell),\\
  I_E(a,b)&=\int_a^b (\mathcal D_E-\mathcal L_E)\,\frac{d\beta}{\beta},
  \qquad A_E=M_n\mathbb P^\circ(\ell\in E).
 \end{aligned}
$$
$\mathcal D_E$ 比较普通图与删去一条所选链后的平均格边副本数。在每个有限体积，
$$
 A_E=\frac2{hV}\mathbb E\sum_{P\ {\rm open}}\mathbf1_{\{\ell_P\in E\}},
       \qquad I_E(a,b)=\log[A_E(a)/A_E(b)].                        \tag{1}
$$
第一式用 $\mathbb E J=hV M_n$，第二式对第一式取对数后按 $\log\beta$ 求导。任意非负整数长度均有正权，因为两端点不固定。所有图和可逐项求导，理由是稍微放大场和边强的配分仍有限。

固定 $u\ge0$，记 $E_u=\{j:hj\ge u\}$。由[指数长度律](recolor.md)，
$$
 \boxed{\qquad \lim I_{E_u}(a,b)
   =\log\frac{m_a}{m_b}+u(\alpha_b-\alpha_a).\qquad}               \tag{2}
$$
特别是删链净亏损积分关于门槛的斜率精确等于 $\alpha$ 的增量。对于任意固定 $w>0$，若改取 $E_{u,w}=\{j:u\le hj<u+w\}$，则 (2) 右侧再加
$$
                \log\frac{1-e^{-w\alpha_a}}{1-e^{-w\alpha_b}}.       \tag{3}
$$
这个修正与 $u$ 无关。因此在相同宽度的两个长度区间做差，极限中磁化和端点因子都消去。

若有序点 $a$ 所在的分支有有限右端 $r$，任取 $a<b<r$。由连续性，$m_b\to0$，$\alpha_b\to\infty$。对任意固定正门槛，必有
$$
 \liminf_{b\uparrow r} m_b\lim I_{E_{u,w}}(a,b)\ \ge\ \frac{u}{6r}.
                                                                    \tag{4}
$$
无限宽的 $E_u$ 同样成立。若只看 $\alpha$，令 $a_j$ 依次为从 $a$ 向右首次达到 $2^j\alpha_a$ 的温度参数。则 $a_j\uparrow r$，并有
$$
 \lim \big(I_{E_{u,w}}(a_j,a_{j+1})-
                  I_{E_{0,w}}(a_j,a_{j+1})\big)=u\,2^j\alpha_a.    \tag{5}
$$
这允许比较两个区间中同场、同体积、均带一条标记链的图，无需估计普通图的总副本数。在各式中先固定所用的温度端点再取小场。

## 二　把 (4) 传给同一个精确步数

写 $I_j=I_{\{j\}}$。即使不知 $h\ell$ 的局部极限定理，也有对**计数比例**的结论。若上面的有限右端存在，固定 $u,w>0$ 及 $0<\epsilon<1$，则
$$
 \boxed{
 \limsup_{\substack{h\downarrow0,\ n\ {\rm even}\\hV\to\infty}}
 \frac{\#\{j\in E_{u,w}:I_j(a,b)<(1-\epsilon)u\alpha_b\}}
 {|E_{u,w}|}
   \ \le\ C(a,u,w)\,m_b e^{-\epsilon u\alpha_b}.}                 \tag{6}
$$
这特别允许在 $b\uparrow r$ 时去掉任意预先选定、相对个数趋于零的步数，或限制到偶步。

证明的关键是热端每一个步数都有下界。由[逐步终止概率式 (9)](recolor.md)，
$$
   A_{\{j\}}(a)\ \ge\
      \frac{h}{h+6a}\,M_n(a,h)\Pr_a^\circ(\ell\ge j)
     \ \ge\ c(a,u,w)\,h ,\qquad j\in E_{u,w}.
$$
最后一步对所有 $j$ 使用同一个更高门槛 $u+w$ 的正极限。凡属于 (6) 分子的步数，(1) 给
$A_{\{j\}}(b)\ge c h e^{-(1-\epsilon)u\alpha_b}$。求和后使用
$A_{E_{u,w}}(b)\to m_b e^{-u\alpha_b}(1-e^{-w\alpha_b})$
及 $h|E_{u,w}|\to w$，得到 (6)。不要求单步数的条件律随步数连续。

在固定 $j$ 的积分中，$\mathcal L_{\{j\}}=j$ 在整个变温区间恒定。故 (6) 要求删掉恰好这么多步之后，**剩余图**的平均副本亏损超过 $j$，超出部分在对数逆温上的积分至少为 $(1-\epsilon)u\alpha_b$。单链长度分布随温度挪动无法单独解释这一条件。

## 三　同一批长度的磁化响应

固定 $L\to\infty$ 为整数，$V/L\to\infty$。将场写成 $h=z/L$，$z>0$，用同一个步数集合 $E=\{L\le j<(1+\delta)L\}$，$\delta>0$。为明确删链操作，记 $Z$ 为普通配分，$Z^{[v]}$ 为每点改成 $N+2v_x$ 维后的配分，仍只在前 $N$ 维相互作用并沿第一轴加场，球面参考律仍取概率。在环面从原点出发令 $\gamma$ 为允许自交的最近邻游走，$v_x$ 计其顶点表中 $x$ 出现的次数，包括起终点。则
$$
 W_j(\beta,h)=\frac{A_{\{j\}}}{h}
     =\sum_{\gamma:\,|\gamma|=j}
       \frac{\beta^j}{\prod_x D_N(v_x)}
                       \frac{Z^{[v]}}{Z},\qquad
 D_N(k)=\prod_{l=0}^{k-1}(N+2l).                                  \tag{7}
$$
确实，给链一个方向，首端用平移固定，两个场腿的选择带出 $h^2$，每个所走副本带出 $\beta$，所有选择抵消相应阶乘。余下因子逐点分解球面分母即可，参见[前缀计数](recolor.md#四条件于已走路径的尾界)。零步时首尾虽重合也只抽去一个配对，顶点表长度为一。

用 (7) 在 $E$ 内归一化作为路径权，记路径平均为 $\overline{\phantom{f}\cdot\phantom{f}}_E$。设 $X_\Sigma$ 为全图纵自旋和，$\Delta_X(v)=\langle X_\Sigma\rangle-\langle X_\Sigma\rangle^{[v]}$。固定 $L$ 和 $n$ 时，
$$
   -\partial_z\log\left[\frac{1}{\delta L}
                \sum_{j\in E}W_j(\beta,z/L)\right]
                      =\frac{\overline{\Delta_X(v)}_E}{L}.          \tag{8}
$$
这次对数导数没有显式的长度项。由 (1) 和指数长度律，在有序点中括号的极限为
$$
        \frac{m_\beta}{\delta z}
             e^{-z\alpha_\beta}(1-e^{-\delta z\alpha_\beta}).
$$
故对任意 $0<z_1<z_2$，
$$
 \boxed{\qquad
 \lim_{\delta\downarrow0}\lim_{L\to\infty}
   \frac1{z_2-z_1}\int_{z_1}^{z_2}
            \frac{\overline{\Delta_X(v)}_E}{L}\,dz
                 =\alpha_\beta .\qquad}                            \tag{9}
$$
先对 (8) 积分再取端点极限，不交换导数和极限。对相同的步数集合和固定 $z$，温度积分则为
$$
 \lim_{\delta\downarrow0}\lim_{L\to\infty} I_E(a,b)
        =\log\frac{m_a\alpha_a}{m_b\alpha_b}
                              +z(\alpha_b-\alpha_a).               \tag{10}
$$
于是两个场尺度的热亏损积分之差，除以 $z_2-z_1$，恰是 (9) 的两温度差。所有这些读数都可在改维后的普通模型中计算，不必辨认剩余图中哪条路径通到远处。

沿有界有序分支的右端，(9) 每步造成的总磁化损失必须趋于无穷。单凭这一点没有给出趋近相界的方向。要排除重入，一个足够的方向性估计是沿 $b\uparrow r$ 的某个子列，在 $E_{u,w}$ 中找到比例有正下界的精确步数，使 $I_j(a,b)\le u/(12r m_b)$，体积和小场只需沿子列。此条件将与 (6) 矛盾。目前还缺这一上界。
