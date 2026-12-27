# 在真实基时刻抽取一次漂移理想

**研究推导，待复核。** 在[两端柱的形式式](whitney.md)和[整表平移公式](magjet.md)的条件下。记 $\ell=\log b$，$u_s=x_{s+\ell}-x_s$，$f_s(y)=u_s+\sum_{k\ge1}\Phi_{s,k}(y)$，$P_s(y)=y+f_s(y)-u_s$。设 $w_s=w(s)$。本页使用的 Ising 入口是[一批晚期段的两个端点相同](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/ChartRigidity.lean#L49)。对应的路线是先保留当前真实基点，再将倍率变化及反对称误差分别交给实际漂移，在实际占据的短段取得端点计费，最后用连通片。若用极限的解析替代，[平坦余量](../transport/force.md#真实代入)可能大过该漂移本身。以下先处理第一项。

## 有界系数的意义

在一列真实时刻上，两组形式式记为 $R\sim S$，若对每一固定次数 $k$ 和整数 $N$ 都有
$$
           \big|[R_s-S_s]_k\big|\le C_{k,N} w_s^N .
$$
使用目标为 Banach 空间的式子时按其固定范数计。只取各阶系数一致有界的族，允许在取极限前略去初始一段。实标量族按此商形成环 $\mathcal A$。由 $f_s$ 的 $r$ 个分量生成的理想记 $\mathcal I$。$E$ 属于 $\mathcal I$ 的意思是有同一份各次一致有界的形式式 $C_s$ 使
$$
                         E_s(y)\sim C_s(y) f_s(y).                 \tag{1}
$$
这要求包括 $y=0$ 和所有次数，不允许因 $u_s\ne0$ 就用 $1/|u_s|$ 作系数。对矩阵等目标用相应模。对 $X_\eta$ 的结论可预留一份较强的固定参数。

若 $R_s$ 是这样的一组系数，定义 $\mathcal S R$ 为把 $y+f_s(y)$ 代入 $R_s$ 的式子。因为 $u_s=O(w_s)$，这给出商中的准确运算。具体对每个目标次数 $k$，取原多项式截断至 $m$，代入后取 $k$ 次。由 $P_s(0)=0$，每个新添的 $i>m$ 次带至少 $i-k$ 份 $u_s$。故足够大的任一固定 $m$ 给各预定精度的相同答案。要得到同一个代表，可把 $m$ 随 $s$ 足够慢地增加，对每个 $i$ 的系数和有限个所用上盖，进入 $m\ge i$ 前先要求 $w_s^{i/4}$ 乘以这些常数及代入的组合数小于 $2^{-i}$，只要求 $k\le i/2$。每个门槛皆为晚期可达，尾和保留任意先定的精度。等价地可对所有 $k$ 分别取此对角代表。该定义与有限阶乘法、已写出的有界解析复合、有限次形式链式法则相容。所有这些等式先在截断式上核对，将精度和次数预留到微分以后即可。

## 一次粗化

令 $R_s(y)$ 为 $\mathcal Z^{s,v}(y)$，$v$ 在任意固定紧区间，或第 $j$ 层固定柱 $\mathcal Q^s_j(y)F$。用 $\mathcal Z^{s,v+\ell}$ 或 $\mathcal Q^s_{j+1}F$ 分别记为 $R_s^+$。则
$$
 \boxed{\begin{aligned}
              R^+ &\sim \mathcal S R,\\
       R^+-R &\sim \left(\int_0^1
              \partial_y R_s(y+t f_s(y))\,dt\right) f_s(y),\\
       \partial_y R^+
              &\equiv \partial_y R\,(1+\partial_y f)
                                                    \pmod{\mathcal I}.
 \end{aligned}}                                                       \tag{2}
$$
对所有固定层的有界柱，允许右端各次的上盖乘该层半宽的固定多项式。图式在任一预定 $X_\eta$ 中成立。第一行由[相邻时间复合 (3)](magjet.md#实际一步的复合)先写作 $R_{s+\ell}(P_s(y))$。再由[两动点平移式 (1)](magjet.md#定义与结论)在 $\Delta x=u_s$ 使用任意固定高阶，得原式。柱的版本用[相邻步 (2)](shift.md#以相邻时刻重新取基)和[换基 (1)](whitney.md#结论)；各固定测试半宽的多项式代价见该处末段。第二行用截断多项式上的线段积分，余项的对角取法与 $\mathcal S$ 相同且对 $0\le t\le1$ 一致。第三行先在第一行求导再取商。特别地，不是对第二行已经取商的等式直接微分。

因此对本文的任一式子还有
$$
       R^+\sim\sum_{i=0}^{m-1}\frac1{i!}
                    \partial^i_y R_s(y)[f_s(y)^{\otimes i}]
                      \pmod{\mathcal I^m}
                                   \qquad(m\ge1).                 \tag{3}
$$
余项由线段上同样的积分给有界系数。真实零次在 $\mathcal I^m$ 的代价是 $O(w_s^m)$。若沿着实际两端取 $|\Delta x|\le C W^\gamma$，$\gamma>0$ 任意给定，则 (1) 及[全阶 Whitney 式](magjet.md#定义与结论)还允许将 $E$ 在第二端的零次写成 $C_s^{[l]}(\Delta x)u_t+O(W^N)$，只须 $E$ 自身也有该 Whitney 式且 $l$ 充分大。这由在 (1) 两端取 $l$ 次多项式和 $|\Delta x|^{l+1}\lesssim W^N$ 直接得出，不在两端之间另加一份长度。
