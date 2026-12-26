# 冻结符号响应沿平方场的完全单调性

研究推导，待复核。有限图零场 Ising，边强 $J_e\ge0$，另加各点磁场 $t h_i$，其中 $h_i\ge0$。取 $s=t^2,\ t\ge0$，约定 $Z_G(t)$ 用每点均匀概率先验，记
$$
 \begin{aligned}
 R_y(s)&=t^{-1}\langle\sigma_y\rangle_{th},\qquad
 B_{yz}(s)=\operatorname{Cov}_{th}(\sigma_y,\sigma_z),\\
 A_{y;uv}(s)&=\partial_{J_{uv}}R_y(s).
 \end{aligned}
$$
在零点用连续值，标号可重合，边的两端不同。这里用[四点 Ursell 单调性的路径余量](../../../ising-to-o-n/work/embedding/association/ursell-path.md#删去一个分量)中与 Camia、Jiang、Newman [勘误](https://arxiv.org/abs/2611.09151)相同的分量展开。以下直接在正实场重推所需式，只沿固定场的射线求导。

## 结论

$B,R,A$ 均关于 $s$ 完全单调，即 $(-\partial_s)^n$ 对每个非负整数 $n$ 给非负读数。因此 $\partial_{J_{uv}}\log Z_G(t)$ 关于 $s$ 是 Bernstein 函数，导数为 $\frac12\sum_y h_y A_{y;uv}(s)$。若 $\sum_i h_i\le D$ 且 $0\le s\le1$，则对这三种读数 $F$ 均有
$$
    \boxed{\qquad
          c_D\, b_F F(s)\ \le\ -F'(s)\ \le\ 2D^2 F(s).
     \qquad}                                                        \tag{1}
$$
其中 $c_D>0$，
$$
  b_{B_{yz}}=h_y^2+h_z^2,\qquad
  b_{R_y}=b_{A_{y;uv}}=\min_{i:h_i>0} h_i^2
$$
且空集最小值记零。故图的大小、其余边强和端点间距离都不进入比值界。

## 保留整块异号分量

取独立两份 $\sigma,\sigma'$，设 $a=(\sigma+\sigma')/2,\ b=(\sigma-\sigma')/2$。每点先验在 $(\pm1,0),(0,\pm1)$ 上均匀，指数为
$$
       2\sum_{ij}J_{ij}(a_i a_j+b_i b_j)+2t\sum_i h_i a_i .
$$
于是 $B_{yz}=2\mathbb E b_y b_z$，$t A_{y;uv}=2\mathbb E b_y(b_u a_v+b_v a_u)$。只将 $b$ 的边指数按 Taylor 重数展开。对 $b_y b_z$，取 $y$ 在正重数边上的整个分量 $S$，按奇偶性它含 $z$。该分量的点都须在 $b$ 轴上，允许 $y=z$ 时的孤点。因而所有触及 $S$ 的 $a$ 边和场都消失。补集的 $b$ 边完整求和，留下两份补图配分。写非负常数 $w_{yz}(S)$ 为该分量的无归一化总权乘二，已包括 $b_y b_z$ 和每点先验。它与 $t$ 无关。令
$$
         L_S(s)= Z_{G\setminus S}(t)/Z_G(t).
$$
上标 $-S$ 表示只在补图求值，删去的读数取零。对带 $a_v$ 的项重复相同展开即得
$$
 \begin{aligned}
 B_{yz}(s)&=\sum_S w_{yz}(S) L_S(s)^2,\\
 A_{y;uv}(s)&=\sum_{(i,j)=(u,v),(v,u)}\sum_S
                     w_{yi}(S)L_S(s)^2R_j^{-S}(s),\\
 R_y(s)&=\int_0^1\sum_z h_z B_{yz}(s r^2)\,dr .
 \end{aligned}                                                       \tag{2}
$$
末式是由零场沿原场方向积分。各式在 $s=0$ 解析。

## 导数递推

先看零阶，$L_S^2$ 为正，(2) 立即给 $B,R,A$ 非负。若所有有限图上的三者到 $n-1$ 阶均有交错符号，则
$$
          -(\log L_S^2)'=\sum_i h_i(R_i-R_i^{-S})                   \tag{3}
$$
也到 $n-1$ 阶都有交错符号。对 $i\in S$ 这是直接的。对 $i\notin S$，先关掉所有触及 $S$ 的边，再沿直线恢复，差是各边 $A$ 的非负加权积分。由 $(L_S^2)'=L_S^2(\log L_S^2)'$ 的乘积求导知 $L_S^2$ 到 $n$ 阶有交错符号。依次在所有图上使用 (2) 的第一、第三、第二行结束归纳。

为得 (1)，用 $\tanh(th_i)/t\le R_i\le D$。下界由关边得到，上界用 (2) 和 $B\le1$。所以
$$
       c_D\sum_{i\in S}h_i^2\le-(\log L_S^2)'\le D^2 .
$$
这立即给 $B$ 的 (1)，含 $y=z$ 时只需减半下界常数。再用
$$
   \int_0^1r^2 B_{yz}(s r^2)\,dr
              \ge \tfrac13 e^{-D^2}\int_0^1 B_{yz}(s r^2)\,dr
$$
得 $R$ 的上下界，上界常数仍为 $D^2$。每个非零 $R_j^{-S}$ 的场最小正值只会变大。由乘积求导和 (2) 得 $A$ 的 (1)。

## 应用于端点平方

用[两根轴](pair.md)和[四荷测量](fourth.md)的 $q,K,C$。给定 $x$ 外所有 $q$ 值，将 $q_x=r$ 留作变量，$y\ne x$。在零场符号图钉住 $\sigma_x=1$，其余图的场为 $\sqrt r\,h_i$，$h_i=J_{xi}\sqrt{q_i}$。因而
$$
 \begin{aligned}
      K_{xy}(q)/r&=\sqrt{q_y}\, R_y(r),\\
      C_{xy,uv}(q)/r&=\sqrt{q_y q_u q_v}\, A_{y;uv}(r)
                                          &&(u,v\ne x),\\
      C_{xy,xv}(q)/r&=\sqrt{q_y q_v}\, B_{yv}(r).
 \end{aligned}                                                       \tag{4}
$$
三种商都完全单调。若 $\sum_i J_{xi}\le D$，则在 $0\le r\le1$ 上各自最大最小值之比至多 $e^{2D^2}$，恒零时理解为两侧不等式。对正星边强均至少 $a>0$ 的情形，前两者的相对下降率还至少为 $c_D a^2\min_{i\sim x}q_i$。第三者在所测 $xv$ 是正星边时也有此界，虚边仍用 (1) 的 $h_y^2+h_v^2$。这可逐点用于 (4) 的其他测试端点，变化后读数的比较只需给这些点的星强度上界。

(4) 控制的是固定其余平方表的符号响应。积分时 $q_x$ 的条件分布依赖其它平方值，不能无条件改用单点 Beta 先验去判定带符号的协方差。
