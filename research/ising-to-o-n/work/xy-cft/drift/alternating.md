# 交替相遇的代价与小位移的空间定位

**研究推导，待复核。** 取[时间矩形](patch.md)的三维最近邻 $\beta_\chi$ 自由 XY、两条普通桥 $A,B$、独立乘积测度 $P$、端窗 $f$。假定 $Y_l=l^{o(1)}$。用 $r(x,y)=1+|x-y|_\infty$。先不要求外尺度的普通增长历史。

## 任意两种位移

给定 $\delta,M>0$，有固定整数 $k$，除去 $O(R^{-M})$ 的质量外，以下对所有 $v,w\in Q_R$，$1\le s\le R,\ |v-w|_\infty\le s$，$x\in\mathbb Z^3$ 同时成立。两路上不存在两串严格依次到达，位置分别为
$$
\begin{array}{rccccccc}
     A: & p_0,& y_1,& p_1,& y_2,&\ldots,& y_k,& p_k,\\
     B: & p_0-v,& y_1-w,& p_1-v,& y_2-w,&\ldots,& y_k-w,& p_k-v,
\end{array}                                                         \tag{1}
$$
使 $p_i\in x+Q_s$，$y_j\notin x+Q_{sR^\delta}$。第二串可反读，$p_i$ 之间或 $y_j$ 之间允许位置重复。结论只排除交替次数太多，不要求两中心间有一定步数。

取 $T=\lceil R^{M+6}\rceil$，除去离开 $Q_T$ 的质量至多 $O(R^{-M})$，见[四尾求和](patch.md#任意时间矩形同时比较)。在每条桥上只保留从首枚到末枚 $p$ 的时段，四尾删边及原端求和共付 $CR^8$。若按 $x$ 及所有 $p_i,y_j$ 求和，可先对每个给定的标签串计数。两条截短桥仍取独立权。在每一条桥上按这些到达编号切口，各段都朝 $y$ 标签定向。根据[编号接合](../virial/gap.md#不同距离的真切口)，第一条的费用至多为固定常数乘
$$
      C\left(p_0+p_k+2\sum_{i=1}^{k-1}p_i-2\sum_{j=1}^k y_j\right),
$$
第二条至多为同式各 $p$ 换成 $p-v$、各 $y$ 换成 $y-w$。要估计的是两项乘积。

记
$$
 t_j=r(x,y_j),\qquad d_j=\min\big(t_j,\min_{i\ne j} r(y_i,y_j)\big).
$$
两项中的第 $j$ 个负标签到所有正标签的距离都与 $t_j$ 可比。令 $L_l=\max_{2^i\le l}(2^i)^{3/2}a_{2^i}$。在[零枚原末端的历史估计](carry.md#每对分开的位置)取各负标记的半径 $d_j$，正标签树上每条边长不超过 $1+2s$。
这里取 $4T$ 作估计中的外尺度，保留至多 $C L_{4T}$ 的首项，因而两项乘积至多为
$$
    R^{o(1)} L_{4T}^{\,2}\prod_{j=1}^k t_j^{-6}\frac{L_s^2}{L_{d_j}^2}
      \ \lesssim\
    R^{o(1)} T\prod_{j=1}^k t_j^{-6}\frac{t_j}{d_j} .                \tag{2}
$$
同位 $p$ 只减少所用的树边数。若有同位 $y$，相应 $d_j=1$，按[任意小标记](../virial/long.md#任意正重数)作普通标签即可。末步用 $L_t/L_d\lesssim (t/d)^{1/2}$。标记数固定，$T$ 是 $R$ 的固定次幂，所以上述 $R^{o(1)}$ 一致成立。

## 近邻逆距离的可积性

在各 $D_j\le t_j<2D_j$ 的二进档，一致有
$$
         \sum_{(y_j)} \prod_{j=1}^k \frac{t_j}{d_j}
                             \ \lesssim_k\ \prod_{j=1}^k D_j^3 .    \tag{3}
$$
事实上各 $y_j$ 取相应壳上的均匀概率测度，彼此独立。逐项用
$$
        \frac{t_j}{d_j}\le 1+\sum_{i\ne j}\frac{2D_j}{r(y_i,y_j)}.
$$
展开得到每个顶点出度至多为一的有向图。对固定 $u$，
$$
       \mathbb E_{y_j}\big[(D_j/r(u,y_j))^2\big]\lesssim 1
$$
由三维求和。
反复去掉入度为零的点，只须用上式的一阶版本。剩下互不相交的有向环，每条边对应独立概率空间之间一个 Hilbert–Schmidt 范数有界的核，沿环的积分是核乘积的迹，至多为这些范数之积。环长至少为二，故反向成对也适用。这就证明了 (3)。

每枚 $y$ 由 (2)–(3) 求和至多付 $C(sR^\delta)^{-3}$，各 $p_i$ 的选择至多付 $C s^3$。$x$ 及两位移和 $s$ 可用 $O(T^{10})$ 种选择控制。合计质量至多
$$
             R^{8+o(1)} T^{11} s^3 R^{-3k\delta}.
$$
取 $k$ 充分大即得 (1) 的排除。各方向及整数取整只改常数。

## 同时保留时间矩形与空间邻域

现加上[普通历史](order.md)的假设。任给 $\epsilon,\delta,b>0$，有固定整数 $n$ 及 $\kappa>0$，除 $O(R^{-\kappa})$ 质量外，以下对所有 $v\in Q_{R^\kappa}, w\in Q_R$、所有时段 $I,J$、所有 $x$ 和 $1\le s\le R$ 同时成立。令 $h=1+|v-w|_\infty$。若能在
$$
                 A_I\cap(B_J+v)\cap(x+Q_s)
$$
选出 $n$ 个两两满足 $L_{r(p_i,p_j)}\ge R^\epsilon L_h$ 的点，则
$$
   \boxed{\quad
         |A_I\cap(B_J+w)\cap(x+Q_{sR^\delta})|> b\log R .
          \quad}                                                     \tag{4}
$$

由 $L_t/L_l\lesssim(t/l)^{1/2}$ 得 $|v-w|_\infty\le s$。取 (1) 对应的 $k$ 以及[全位移保留 (1)](carry.md)对应的 $m$。对选出的各点在两路上各定一次到达。若 $n\ge[1+k(m+1)]^2$，由单调子列可取两路次序相同或相反的 $1+k(m+1)$ 枚。视需要反读第二路。沿此顺序每隔 $m+1$ 步取一个 $p_j$，从首至末共有 $k+1$ 个。在连续两个 $p$ 之间，取两路上**开**时段组成时间矩形。各自有至少 $m$ 个相遇满足历史分离，故在 $w$ 下各有超过 $b\log R$ 个不同交点。若 (4) 不成立，每个这样的矩形内都可取一枚 $x+Q_{sR^\delta}$ 外的 $w$ 交点作 $y_j$，与 (1) 的排除矛盾。

与[多点邻域 (1)](neighborhood.md#历史量可与邻域半径同阶)合并，得到一处原相遇即足够的版本。任给 $\epsilon,\delta,b>0$，相应的 $\kappa>0$ 下只须 $x\in A\cap(B+v)$，
$$
     L_s\ge R^\epsilon L_{1+|v-w|_\infty},\quad 1\le s\le R
       \quad\Longrightarrow\quad
         |A\cap(B+w)\cap(x+Q_{sR^\delta})|> b\log R.                 \tag{5}
$$
确实，在 (4) 取 $\epsilon/2$，在多点邻域取 $\lambda=\epsilon$ 和损耗 $\epsilon/8$ 即可。
