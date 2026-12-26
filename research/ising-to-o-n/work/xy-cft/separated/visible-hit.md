# 在保留区外终止的路径与可由占据读出的命中

**研究推导，待复核。** 取[任意保留区](reserve.md)及[固定起点](sweep.md)的记号。在三维最近邻零场自由 XY、$\beta_\chi$ 的无接触四点 Wick 子列上，$u_R/R\to a$。固定大格盒 $B$，由一个固定有界连续坐标盒放大 $R$ 倍取得，令 $D\subset B$ 与起点隔开至少 $cR$。保护 $D$ 及其 $cR$ 邻域，实际间隙常数允许缩小。停时 $\tau$ 不晚于第一次抵达保留集，允许依赖已读步列、辅助方向和绝对时间。若向某个终点走时未达到停时的读数要求就先终止，不给这个前缀权。写 $0\le A\le1$ 为前缀读数，按此约定补零。

## 任意范围的终点

记 $N=R^3,X=X_R,g=G|_{B\times B}/X$，$V$ 为对角表 $0\le v\le C$，支于 $D$。对 $\|h\|_\infty\le1$ 写
$$
     F_s^A(h)=X^{-1}\sum_{b\in B} h_b M_{u_R b}
                    [A \exp(-sX^{-1}\sum_{i\in D}v_i T_i)] .
$$
则
$$
 \boxed{\quad F_1^A(h)=F_0^A\big((I+Vg/2)^{-1}h\big)+o(1).\quad}   \tag{1}
$$
注意 $h$ 支撑可以与已读前缀重叠。前缀不使用末端标签作选择。读到某一点的前缀仍允许这个点恰为未来的末端，终止是实际使用相应外腿时才发生。

沿用[前缀和删圈](incoming.md#前缀和删圈的两种次序)的记号，$\lambda=\lambda_{u_R}$ 为前缀边权，$k_s$ 为先读前缀后删圈的核除以 $X$，$\bar k_s$ 为在原图删圈的相应核。由任意可续路径的分解，
$$
 \begin{aligned}
   F_s^A(h)&=\mathbb E_\lambda A\, k_s(Y,h),\\
  -2\partial_s F_s^A(h)
       &=\mathbb E_\lambda A \sum_{x\in D}
                                 k_s(Y,x)v_x (k_s h)_x .
 \end{aligned}                                                       \tag{2}
$$
前缀和删圈次序的交换仅需 $D$ 在保留区内，因等待项在前缀经过的位置没有速率。

对 $x\in D$，有
$$
  \mathbb E_\lambda k_s(Y,x)(k_s h)_x
       = E\,\bar k_s(u_R,x)(\bar k_s h)_x .                         \tag{3}
$$
这是对[前缀守恒](prefix.md#守恒)的一个单侧扩展。先删圈，取此时背景 $P$，对任意 $b\in B$ 从物理源
$$
                P+u_R-x,\qquad -P+b-x
$$
出发。即使 $b$ 位于未保留的区域，合在一起的两枚负腿都只在 $x$，所以从 $u_R$ 出发必能读到规定停时。$b$ 是另一枚正腿，不作终止选择。每个已用位置的剩余半径按通常规则改变，未用的 $b$ 外腿也带新振幅。合上后缀便得 $k_s(Y,x) k_s(x,b)$，按 $h_b$ 求和给 (3)。


[均匀绝对连续](incoming.md#均匀点和被选端点)仍然只用 $x\in D$，由[端点平移](reserve.md#任意保留集上的入口公式)保证。取全 $B$ 上 $1\le w\le2$，令
$$
          d_s=(I+s Vg/2)w,\qquad N_x(s)=(k_s d_s)_x-(g w)_x .
$$
用[未指定端点的行估计](incoming.md#以未指定端点作参考)时，可保留 $D$ 作参考端点窗，仅将行测试 $d_s$ 放大到全 $B$。该步的[终图平方](terminal.md#在开迹前缀上的应用)允许 $d_s$ 在途中被碰到，缺损所取四根也只须在同一大盒内。对原图删圈的确定逼近改用全 $B$ 上的二点稳定性，起点固定时的缺损求和见[点源公式](sweep.md#固定起点与内部任意终点)。由此在 $k_s(Y,x)\,d\lambda$ 乘 $x\in D$ 计数及删圈律下，$N_x(s)$ 的负部积分趋零。由 (3) 和 $\| \bar k_s(u_R,x)\|_{L^2}\le C/N$ 处理有号积分，得
$$
       \mathbb E_\lambda \sum_{x\in D}
                    k_s(Y,x)v_x |N_x(s)|=o(1).
$$
由 (2) 积分得到 $F_1^A((I+Vg/2)w)=F_0^A(w)+o(1)$，允许沿子列取任意一致有界实表 $w$。最后用[逆算子的多项式逼近](stability.md#撤去测试的变化)。逼近 $(I+Vg/2)^{-1}h$ 的多项式保留首项 $h$，故误差与其乘 $I+Vg/2$ 后都只支在 $D$。$F_0^A,F_1^A$ 在这个支撑上按归一二阶范数一致有界，足以传极限。未用起点附近的二点平方可积。

## 可见命中部分

再设定标极限 $g_\infty(x,y)=c|x-y|^{-2}$，保留开集 $U$ 满足[点源假设](sweep.md)，$D_n\Subset U$ 是递增的有限盒并，耗尽每个紧子集。对 $A_R$ 再取一列，使目标在 $U$ 内的极限入口为 $\mu$。固定非负连续紧支实函数 $h$，在格点用 $h_b=h(b/R)$。允许 $h$ 跨过 $U$ 的边界。则
$$
 \boxed{\begin{aligned}
     &\lim_{n\to\infty}\lim_R\frac1X
             \sum_b h_b M_{u_R b}
               \left[A_R\left(1-\exp\left\{-\frac{2n}{X}
                                     \sum_{i\in R D_n} T_i\right\}\right)\right]
        \\ &\hspace{35mm}
             =\int h(b)\,g_\infty(b,z)\,db\,d\mu(z).
 \end{aligned}}                                                     \tag{4}
$$
换言之，筛选后的有效入口给出一项在**全空间**上的正势。若不扣掉指数项，未扣的正测度极限在全空间上至少为此势乘 Lebesgue 测度，在 $U$ 内取等。由此保留下来的差量只能集中于 $U$ 外部。


确实对固定 $n$ 以大盒同时包含 $D_n$ 和 $h$ 的支撑，在 (1) 取 $V=2n\mathbf1_{RD_n}$。将 $F_0^A(h)-F_1^A(h)$ 合并，得到 $F_0^A$ 作用在支于 $RD_n$ 的表
$$
                 n(I+n g|_{RD_n\times RD_n})^{-1}
                           \mathbf1_{RD_n}g h
$$
上，加 $o(1)$。由[二点强极限](stability.md#三维无接触的-wick-子列)和 $U$ 内端点的局部一致收敛，极限为
$$
         \int_{D_n} n(I+n g_{\infty,D_n})^{-1} F
                              \cdot (g_\infty h) .
$$
其中 $F$ 是 $U$ 内的极限筛选密度。这正是[能量逼近](sweep.md#任意开集与嵌套)中的 $\langle\mu_n,h\rangle_{g_\infty}$，弱极限为 $\langle\mu,h\rangle_{g_\infty}$。能量空间取在全空间，$h$ 无需支在 $U$。故 (4) 成立。

例如在首次触到保留区时停止，取到达时 $A_R=1$，未到达即终止取零。则 (4) 对应 $\mu=\nu_{a,U}$。若 $U=B(0,r)$，$a,b$ 都离原点至少 $2r$，由[球内公式](sweep.md#球与球外的显式入口)，可见部分的密度为
$$
          (g_\infty\nu_{a,U})(b)\asymp
                      \frac{c\,r^2}{|a|^2|b|^2}.
$$
这给实际命中质量的下界。余项容许已经走进 $U$ 却只在其中花了趋零的定标时间。交换 (4) 中两重极限还需控制这样的路径。
