# 全格距选择只验一套物理试验

**条件定理，研究推导待复核。** 沿用[局部压强和开角](transport.md)的 $M_k,G_v,A,W,Z,B$。物理试验可一开始就选在时间零附近和 $(\log3,0)$ 附近，半径 $x=R+2r,y=R$，允许的开集见 [Ising II 的 LoopRange](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialRange.lean)。这里 $x,y$ 表示实际半径，传给 $U$ 时取对数。固定一个支于 $[1/4,1/3]$ 的有界概率密度 $f$。记
$$
 \mathcal R(t,\epsilon)=\int f(h)[U_{h\epsilon}]_t\,dh,\qquad
 \mathcal W(t,\epsilon)=\int f(h)
       [W_{h\epsilon}(e^x,e^y)+W_{h\epsilon}(e^y,e^x)]_t\,dh .
$$
方括号内的 $x,y$ 为两个对数标签。以 $Y_t$ 表示[方差归一](../normalization.md)后格距 $e^{-t}$ 的场律，与直臂总量 $Y(t)$ 区分。

## 三项条件与选择

假设 [局部包络 (1)](transport.md#读数) 有限，且以下两个条件成立。

* 在任意晚的整数 $m$ 上可使 $M(m,\epsilon_*)$ 有同一上界。由[未来一侧的局部上界](transport.md#用未来一侧的稀疏读数给共同上界)，只要该处的 $B_+$ 在一列无界时刻有共同上界即可。也可直接由 $\liminf_n P_n/n<\infty$ 推出。事实上按[固定角正部](../modular/top.md)，在 $[0,n\log2]$ 上，原始 $U_{\epsilon_*}$ 正部的积分按两标签一致至多 $C P_n$。用 $H_{\epsilon_*}\le U_{\epsilon_*}$、$\varphi$ 的紧支和有界性，对距两端至少固定常数的整数直接求和即可。由于 $M$ 随开角不减，所有 $k$ 共用这列整数。下极限条件只用在这里，不能用它自动保证全轴包络有限。
* 在固定相对臂长上有
  $$
       \lim_{v\downarrow0}\liminf_{t\to\infty} G_v(t)\ge0.           \tag{1}
  $$
  由割线凹性，内层下极限随 $v$ 缩小不减。取任意 $v_k\downarrow0$，可丢掉有限项，选 $d_k\downarrow0$、$T_k\uparrow\infty$，使 $G_{v_k}(t)+d_k\ge0$ 于 $t\ge T_k$。这里 $d_k>0$。不要求以 $v_k$ 的正幂趋零。

令 $e_k=\pi d_k/2+C\eta^{1/32}\sqrt{v_k}$，取 $L_k\ge2$ 趋无穷且 $L_k e_k\to0$。记
$$
 D_k(t)=G_{v_k}(t)+d_k+A(t,\epsilon_k(t))
                       +W(t,\epsilon_k(t))+Z(t,\epsilon_k(t)).
$$
由[输运 (5)](transport.md#同一张表的斜率)，对某个 $b>0$，
$$
                    M_k'(t)\ge bD_k(t)-e_k\ge-e_k .                \tag{2}
$$
所以[等式场选择](../isolation/passage.md#轨道和角势)的第一项已得。其等式集 $E$ 非空、紧，且其中每一点都由 $D_k\to0$ 的真实场列实现。这里 $E$ 仍按 $M'_k\to0$ 定义。事实上，若某张晚期表在一个尾部满足 $M_k'\ge d>0$，即与共终上界矛盾，故能对每个大 $k$ 取 $t_k\ge T_k$ 使 $M'_k(t_k)<1/k$。再用 (2)、场律紧性和对角选取得结论。

其余输入可以用下面三项。

* **取等。** 对 $k_j,t_j\to\infty$、$t_j\ge T_{k_j}$，若 $D_{k_j}(t_j)\to0$ 且 $Y_{t_j}\to P$，则 $P$ 是归一化伸缩作用的不动点。也可只验 $M'_{k_j}(t_j)\to0$ 的列。由[方差单位的换元 (2)](../normalization.md#标度和指数)，这给 $E$ 上有界偏移稳定性，适用于任意趋于该场的列。此时已经有一条伸缩协变子列。这里只凭取等条件，不能自动断定它非高斯。
* **同场端点。** 只对同一张表序号 $k_j$ 的两列[平静时刻](../isolation/passage.md#轨道和角势) $t_j,u_j$ 作比较。若 $Y_{t_j},Y_{u_j}\to P$，要求
  $$
    \mathcal R(t_j,\epsilon_{k_j}(t_j))-
    \mathcal R(u_j,\epsilon_{k_j}(u_j))\longrightarrow0.            \tag{3}
  $$
  两中心的开角可不同。若只能比较同一开角，见下一节。
* **等式族。** 在 $E$ 上假定[一次访问与完美子集](../isolation/passage.md#轨道和角势)的局部条件。特别地，若 $E$ 至多可数，该项自动成立。

由 (2)，在平静中心 $s=t_j,u_j$ 有 $A,W,Z\to0$，且对 $k=k_j$，
$$
      b\int_{-L_k}^{L_k}D_k(s+w)\,dw
       \le M_k(s+L_k)-M_k(s-L_k)+2L_k e_k=o(1).                    \tag{4}
$$
由[实角误差 (3)](transport.md#两项非负余量)，原中心的 $\mathcal W$ 趋零且 $\mathcal R(s,\epsilon_k(s))-M_k(s)\to0$。于是 (3) 给出同场势差消失。应用[完美子集的选择定理](../isolation/passage.md)得 $Y_t$ 在实时间上收敛。以[已有的非高斯子列和归一化分类](../normalization.md#只需要哪一种唯一性)识别极限，即得 W 及所有正竞争单位的分类。共形性另需证明。

在 (1) 中若把 $G_v$ 减去 $C_0'$，按[修正势](transport.md#同一张表的斜率)同时修正全部势与实角试验，(2) 至 (4) 原样适用。若在上述好前缀上 $\int_0^{n\log2}|C_0(t)|\,dt\lesssim n$，时间取样宜先把该项也包含在 $\varphi$ 的卷积里，或另给整数时刻的平均控制。

## 只比较固定开角

假定 (1) 有稍强的定量版。取 $v_i=e^{-\kappa i}$，其中 $\kappa>0$ 固定，要求 $\sum_i d_i<\infty$。选定 $T_i$ 时使其不减。此时 $i e_i\to0$，可取
$$
              L_i=(1+D)i+4,\qquad D>32\kappa/c .
$$
设 $s_j$ 为上述任一平静列，$k=k_j$。写 $a_i=\eta v_i^{16}$，$\Delta_i=\sum_{l\ge i} e_l$。则
$$
 \sup_{|w|\le1}\big|M_i(s_j+w)-M_k(s_j)\big|
                 \le D\Delta_i+o_j(1)\qquad(i\le k).                \tag{5}
$$
这里比较的是同一压力修正 $B^{-40}$ 下的两张表，余项对 $i\le k$ 一致。下界由开角单调和平静性。上界从 $s_j+w$ 出发，每长 $D$ 的一段把 $a_l$ 对数线性地缩小到 $a_{l+1}$，始终乘以当前的 $B^{-40}$。速度向下至多 $16\kappa/D+40\delta<c$。在这一段用 (4) 的[原始方向下界](transport.md#同一张表的斜率)，取臂长 $v_l$，故导数至少 $-e_l$。末点在平静窗内，求和即得。允许 $s_j+w$ 向前或向后移，因平静中心的时刻不小于 $T_k+2L_k$。

若沿该平静列另有
$$
                        \sup_j B(s_j)<\infty ,                      \tag{6}
$$
则 (5) 可换到开角 $a_i$，不再依赖中心。确实对 $|w|\le1$ 有 $B(s_j+w)\le e^\delta B(s_j)$，所以取固定 $J$ 充分大，$M(s_j+w,a_i)$ 介于 $M_i(s_j+w)$ 与 $M_{i-J}(s_j+w)$ 之间。于是
$$
 \lim_{i\to\infty}\limsup_{j\to\infty}\sup_{|w|\le1}
          |M(s_j+w,a_i)-M_{k_j}(s_j)|=0 .                          \tag{7}
$$
对固定 $i$ 在 $s_j+[-1,1]$ 上积分[方向下界 (4)](transport.md#同一张表的斜率)，使用 $G_{v_i}\ge-d_i$、(6) 和 (7)，得到
$$
 \lim_{i\to\infty}\limsup_{j\to\infty}
  \int_{-1}^1 (A+W+Z)(s_j+w,a_i)\,dw=0 .                            \tag{8}
$$
令 $\psi$ 为 $[-1,1]$ 内任意有界概率密度。以 $\varphi*\psi$ 替换原时间试验，记对应的实角势与作功为 $\mathcal R_\psi,\mathcal W_\psi$。由 (7)、(8) 及[实角误差](transport.md#两项非负余量)，
$$
 \lim_{i\to\infty}\limsup_{j\to\infty}
  \left(\left|\mathcal R_\psi(s_j,a_i)-M_{k_j}(s_j)\right|
                    +\mathcal W_\psi(s_j,a_i)\right)=0.             \tag{9}
$$
原试验和 $\psi$ 均可事先选在任意小邻域内。对两份同场平静列，只要都满足 (6)，就能将 (3) 换成对同一 $a_i$ 先取格距极限、再取 $i\to\infty$ 的比较。只须沿一列 $i\to\infty$ 使差的绝对值上极限趋零。若 (6) 未知，此处没有将固定角的识别用于两份不同的随动开角。

## 仅在平静窗内有界

(6) 还可以改成稀疏的良时刻条件。对一对平静列允许先取任意子列，要求能再取子列，在每个中心 $s_j=t_j,u_j$ 的
$$
       s_j+[-L_k/4,L_k/4]
$$
各选一时刻 $s'_j$，满足 $B(s'_j)$ 一致有界，且两份 $Y_{s'_j}$ 趋向同一场。此时取 $L_i=2(1+D)i+8$，则 (5) 至 (9) 的证明可直接从 $s'_j$ 起步，右边的末点仍落在原平静窗中，比较值始终为原来的 $M_{k_j}(s_j)$。因此只需对所选两份列验证 (9) 的固定角物理比较。任一原子列有子列使势差消失即够。

若已知[完美子集条件](../isolation/passage.md#轨道和角势)和取等，选点时的同场要求自动成立。事实上在整段平静窗内任意两个整数样本的距离一致趋零。否则由[固定距离迫使正增量](../isolation/passage.md#固定距离迫使有一枚正增量)会有固定大小的一步上升，与平静性相矛盾。该引理的证明只用斜率下界、取等稳定性、紧性与完美子集条件，不用端点比较。取整后的中心与原中心极限相同，再用同一场的有界偏移稳定性从整数移到所选实数。特别地，平静窗中间一半上 $B$ 的均值有界就足以选点。全时间前缀的均值有界本身没有给出这个局部结论。

## 同场的势差只需遗漏任意小的一列数

保留第一节的输入，唯独放宽同场端点 (3)。对每个 $P\in E$ 定义 $\mathscr D(P)$ 为以下差值的所有有限聚值
$$
 \mathcal R(t_j,\epsilon_{k_j}(t_j))-
 \mathcal R(u_j,\epsilon_{k_j}(u_j)).
$$
要求同一列严格递增的 $k_j$、两列平静时刻和 $Y_{t_j},Y_{u_j}\to P$。允许每个聚值用自己的序列来实现。由 (2)、[角导数界](transport.md#两项非负余量)，换为 $M_{k_j}(t_j)-M_{k_j}(u_j)$ 得到相同集合。以下条件仍足以推出 W。
$$
 \boxed{\qquad
       \forall P\in E,\quad 0\notin\operatorname{int}\mathscr D(P).
 \qquad}                                                           \tag{10}
$$
例如允许任意可数个有限差值，不要求有统一最小间隔，也不要求势的绝对值收敛。下面证明只用[固定距离迫使正增量](../isolation/passage.md#固定距离迫使有一枚正增量)和该处的完美子集条件。特别地，(10) 也适用于其它满足同样斜率、共终上界和取等稳定性的实势。

**一段下降的水平。** 若实时间轨道不收敛，则整数轨道也不收敛。否则由 $E$ 非空和有界偏移稳定，取等点的实现时刻取整即得整数极限在 $E$，再作有界偏移得到实时间收敛。按[再定位一次](../isolation/passage.md#再定位一次)中只用正增量和共终上界的论证，有 $k_j\uparrow\infty$ 和整数段 $I_j=[a_j,b_j]$，$a_j\ge T_{k_j}$，满足
$$
          M_{k_j}(a_j)-M_{k_j}(b_j)\ge d>0 .
$$
简记 $m=M_{k_j}$，$e=e_{k_j}$，$L=L_{k_j}$。这一段必有 $e>0$，并可把 $L$ 向上取整。相对水平记为 $z(s)=m(a_j)-m(s)$。允许在 $I_j$ 中取所有满足
$$
 \begin{gathered}
   s\ge T_{k_j}+2L,\qquad [s-L,s+L]\subset I_j,\\
   |m'(s)|\le 3e,\qquad \sup_{|w|\le L}|m(s+w)-m(s)|\le 10Le,
   \qquad 0\le z(s)\le d
 \end{gathered}                                                     \tag{11}
$$
的时刻。在积空间内取 $(Y_s,z(s))$ 的闭包，记为 $H_j$。下文证明它最终非空。取子列使 $H_j$ 按 Hausdorff 距离收敛到紧集 $H$。此处可像[访问定理](../isolation/passage.md)一样把场律放在紧度量空间中。沿 $H$ 的每一点，都可在**这同一整列** $j$ 上取满足 (11) 的逼近点，因 $Le\to0$，都是平静序列。故 $H\subset E\times[0,d]$。若某个垂直纤维 $H_P$ 含非退化区间，则在同一列上实现其中任意两高度，得到 $\mathscr D(P)$ 包含零的邻域。按 (10)，每个 $H_P$ 都是闭且无内点的。

**每个内部水平都可局部下降。** 沿当前这列定义 $A_0\subset E$，一点的任一邻域中都可在 $I_j$ 的某一子列内找到一列整数子段，整数样本全在该邻域中，且势的下降至少为某个正数，允许依赖邻域。此定义使 $A_0$ 在 $E$ 中闭。断言
$$
              (0,d)\subset\bigcup_{P\in A_0} H_P .                 \tag{12}
$$
固定 $0<q<d$ 和很小的 $\beta>0$，使 $[q-2\beta,q+2\beta]\subset(0,d)$。取首次满足 $z(n)\ge q+\beta$ 的整数 $n$，再取此前最后一个满足 $z(l)\le q-\beta$ 的整数 $l$。因 $z$ 向上每步至多 $e$，该段宽度至少 $2\beta/e$，全部整数水平都在 $[q-\beta-e,q+\beta+e]$ 中。记 $p$ 为该段首次 $z(p)\ge q$ 的整数。$p-l,n-p$ 皆至少 $\beta/e-1$，大于 $8L$。在 $p$ 以前 $6L$ 的实时间内，相对水平落在 $[q-6Le,q+e]$ 中。下界用终点 $p$ 和斜率，略过整数的上界用前一整数和同一斜率。在 $[p-4L,p-2L]$ 由均值定理取 $s$，其导数绝对值至多 $3e$，因为两端都是 $q$ 下方的整数，较早端距 $q$ 至多 $4Le$。于是 (11) 成立，且 $z(s)\to q$。这也说明 $H_j$ 最终非空。

给任意 $\epsilon>0$，取 $\beta$ 足够小，使 $2\beta$ 小于两样本相距 $\epsilon$ 时所迫使的一步正增量。对固定的这个 $\beta$，以上整数段在一切充分大的 $j$ 上场直径小于 $\epsilon$，否则正增量大于全部水平范围。把 $s$ 处的场抽到某个极限 $P_\epsilon\in E$，其最近整数同样趋向 $P_\epsilon$，因 (11) 和有界偏移稳定性。于是 $H_{P_\epsilon}$ 含 $q$，且半径 $2\epsilon$ 的邻域内有一列下降至少 $2\beta$ 的子段。再沿 $\epsilon\downarrow0$ 使 $P_\epsilon\to P$。$H$ 闭给出 $(P,q)\in H$，而 $P$ 的每个邻域包含某个固定 $\epsilon$ 处的上述小球，故 $P\in A_0$。这就得 (12)。

**第二次定位。** 由 (12) 和 Baire 定理，$A_0$ 不可数。取 $A_0$ 中每一邻域都碰到不可数多个 $A_0$ 点的全体 $A$。紧度量空间有可数基，故 $A_0\setminus A$ 可数，$A$ 闭且无孤立点。对 $A$ 选[完美子集条件](../isolation/passage.md#轨道和角势)给出的 $P,V$，在 $P$ 的闭包包含于 $V$ 的小邻域中取一列有固定下降的整数子段。取子列使这些子段的整数样本集收敛到紧集 $F$，则 $F\cap A$ 至多可数。仅在这列子段上重做 (11) 至 (12)，得到新的不可数集 $A_1$。按局部下降的定义 $A_1\subset A_0$，又 $A_1\subset F$，因为每个邻域都碰到这些子段的整数样本。可是 $F\cap A_0\subset(F\cap A)\cup(A_0\setminus A)$ 至多可数，矛盾。

因此若未取得 W，且其余输入已证，必有一份等式场能在同一物理试验的平静端点上实现一个零邻域内的全部势差。取 (11) 的阈值还说明，只需在导数为 $O(e_k)$、振幅为 $O(L_k e_k)$ 的平静列上检验 (10)。
