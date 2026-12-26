# 按被动轴分别记数后的两个传输式

研究推导，待复核。保持[自环](diagonal.md)中 $d=N-2\ge1$、$t>3\beta$、$C=J+2tI$、$c=6\beta+2t$。在每个正交补坐标内部单独作高斯配对。只需控制一维的配对商，不要求 $C^{-1}$ 的非对角元非正。

## 分开的次数

把每个位置的被动半度数 $n_i$ 进一步拆成 $d$ 份 $n_i^a$。整张细表记为 $\mathbf n$。选第一根被动轴，写 $b_i=n_i^1$，$g$ 表示该轴的标量高斯。置
$$
    P_b(g)=\prod_l\frac{g_l^{2 b_l}}{(2 b_l)!},\qquad
    Z(b)=\mathbb E_G P_b .
$$
细表的概率正比于
$$
       Z_n^{\rm act}
          \prod_l \frac{\prod_{a=1}^d(1/2)_{n_l^a}}{(d/2)_{n_l}}
                        \prod_{a=1}^d Z(n^a).                        \tag{1}
$$
其中 $Z_n^{\rm act}$ 是活动软圆周的配分，取[原先的平方半径密度](diagonal.md#同一张表的两个读数)。这正是把 $|g_l|^{2n_l}$ 的各项按坐标展开。给定细表，活动模型只读总次数 $n$，写 $C_k(i)=\langle z_i^k\rangle_n$，特别 $A_i=C_2(i), D_i=C_3(i)$。

下面的 $K,s$ **只用第一根轴的次数**。记 $\partial_i=\partial_{g_i}$，定义
$$
 \begin{aligned}
    K_{ij}&=\frac{\mathbb E_G[g_i g_j P_b]}{Z(b)},&
     s_i&=\frac h c\sum_x K_{ix},\\
    T_{ij}&=\mathbf1_{i=j}+\frac{\mathbb E_G[g_j\partial_i P_b]}{Z(b)},&
     y_i&=h\sum_x\frac{\mathbb E_G[\partial_i\partial_x P_b]}{Z(b)} .
 \end{aligned}
$$
这里 $T$ 是一个被动核。各项非负，分部给 $K=C T$，$s_j=h\sum_i T_{ij}$，$s_i=h+\sum_l C_{il}y_l$。以上 $K,s$ 在给定总表后取平均，恰为[被动核和行和](excess.md)的同名量，因 (1) 中各轴对称。下标 $+j$ 表示令 $b_j$ 增一，其余轴不动。对一切非负函数有
$$
     \mathbb E_t[y_i F]=\mathbb E_t[s_i R_i F_{+i}],\qquad
      R_i=\frac{Z^{\rm act}_{n+e_i}}{(d+2n_i)Z^{\rm act}_n} .         \tag{2}
$$
确实，$\partial_i P_{b+e_i}=g_i P_b/(1+2b_i)$。在 (1) 把 $b_i$ 增一时，分割因子多乘 $(1+2b_i)/(d+2n_i)$，正消去标量分母。这也是下文每次转移一个配对的局部计算。

## 反向的两种次序

记
$$
      H_{k-1}(i,j)=\langle z_i^{k-1}z_j\rangle_n,\qquad
      L_k(i,j)=\tfrac1k\langle \Im(z_i^k)Y_j\rangle_n ,
$$
$Y$ 仍是活动块的第二根轴。对任意有界测试 $F(\mathbf n)$，$k\ge1$，
$$
 \boxed{\begin{aligned}
  \mathbb E_t[(y_i C_{k-1}(i)-C_k(i))F]
    &=\sum_j\mathbb E_t[T_{ij} H_{k-1}(i,j)(F_{+j}-F)]\\
    &=\sum_j\mathbb E_t[s_j L_k(i,j)(F_{+j}-F)] .
 \end{aligned}}                                                       \tag{3}
$$
两式也允许将 $F$ 换成依赖 $i$ 的测试。没有对单个 $j$ 断言两个求和项相等。

从 $C_k(i)$ 的实配对中取出指定的第一枚活动外腿到场端的路径。每个出发及最后到场的访问在 $l$ 处使活动表的 $n_l$ 增一，付 $1/(d+2n_l)$。把全部访问转入第一根被动轴的次数，正给出 $y_i C_{k-1}(i)$。具体地，若指定路从 $i$ 到 $x$，被动端头按 $\partial_i\partial_x P_b$ 计数。先在 $i$ 使用一次 $\partial_i P_b$ 的降阶，再沿 $g_i$ 的高斯分部读出下一步 $C_{il}$，直到命中另一处偏导。每一步用 (2) 的分割因子。零步也付一次配对。剩下的活动外腿都是同号，不能连回指定外腿。

在路上固定一次访问 $j$，将 $F$ 的总差写成各次 $F_{+j}-F$ 的和。若从 $i$ 开始逐次转入，把到这次访问以前的步列求和，所得为 $T_{ij}$。确实其零步为 $\mathbf1_{i=j}$，其余由 $g_j\partial_i P_b$ 降阶分部，最后一次访问 $j$ 尚未付分母。后段从 $j$ 到场端连同 $i$ 的其余同号腿给 $H_{k-1}(i,j)$。若从场端开始，已转入部分是[前缀恢复 (2)](diagonal.md#同一张表的两个读数)的标量版本，给 $s_j$。剩下 $i$ 到 $j$ 的指定路及 $i$ 处其余外腿，正是 $L_k(i,j)$，因为横向 $Y_j$ 必连到 $i$ 的一枚外腿，选择数被 $k$ 消去。当前一次未付的访问在此段中。由有限图上阶乘收敛可以逐路求和。

## 单个被动位置的变动

有逐表上界
$$
       \boxed{\qquad
            |K_{ix,+j}-K_{ix}|\le \frac{2K_{ij}K_{jx}}{K_{jj}},
        \qquad
            |s_{i,+j}-s_i|\le \frac{2K_{ij}s_j}{K_{jj}} .
               \qquad}                                               \tag{4}
$$
给定第一轴次数，将 $2b_l$ 个带编号的 $g_l$ 视作点，任意两点的配对权为相应的 $C$ 元。允许同处的不同点相互配对。写 $W(S)$ 为在这份点表上额外加入标号集 $S$ 的完美匹配总权。$K_{ix}=W(ix)/W(\varnothing)$，$K_{ix,+j}=W(ixjj')/W(jj')$，其中 $j,j'$ 同址不同号。其余位置重合也另编号。两份不同颜色的完美匹配叠加，内部点各有两边，四个外点各有一边。开分支给出四点间的配对。

比较
$$
       W(ixjj')W(\varnothing)-W(ix)W(jj') .
$$
两种情形都在配对为 $(ix)(jj')$ 时翻转第二条交替路，使两项相消。其它两种配对的第一项均可通过翻转其中一整条路，嵌入 $W(ij)W(xj')$ 或 $W(ij')W(xj)$。第二项剩下的每一种配对也可翻转一条交替路，嵌入同一对乘积之一。例如从红 $ix$、蓝 $jj'$，若 $(ij)(xj')$，翻转 $ij$ 后是红 $xj$、蓝 $ij'$。因此差的绝对值至多为两种乘积之和。除以分母、再对 $x$ 求和便得 (4)。这里完全匹配无需二分，尤其不要求全部交替路的长度奇偶相同。

还可逐表用
$$
        2t\le K_{jj}\le C_0(1+\sum_{l:\ C_{jl}>0} b_l),\qquad
        s_{i,+i}\ge\frac{6t}{K_{ii}}s_i.                            \tag{5}
$$
下界只选两枚额外腿直接配对。末式在三枚同处 $i$ 的额外腿中先选两枚配对。中间上界对 $g_j^2 P_b$ 作一次分部，得到 $C_{jj}+\sum_l 2b_l C_{jl}\mathbb E_{G,b}(g_j/g_l)$，下标 $b$ 表按 $P_b$ 改权，只取 $b_l>0$。在 $l$ 固定一端，选该处其它任一原端配对，给 $\mathbb E_{G,b}g_l^{-2}\le[(2b_l-1)C_{ll}]^{-1}$。用 Cauchy，解关于 $\sqrt{K_{jj}}$ 的二次不等式即可。

## 一个强制的平方项

沿[原幂同阶序列](pressure.md#在同一张表上)，记 $\mathcal E$ 为 $t_0$ 至 $t_1$ 的平均及上述细表平均。则
$$
  \boxed{\qquad
       \sum_j \mathcal E[K_{ij}^2 s_j H_2(i,j)]\gtrsim u^{18},
           \qquad
       \mathcal E[K_{ij}^2 s_j H_2(i,j)]\le C_0 u^{20}
                             \quad\text{逐个 }j .
        \qquad}                                                     \tag{6}
$$
为说明局部次数费用，先注意
$$
     \mathcal E[s_i A_i]\lesssim M^3,\quad
     \mathcal E[s_j H_2(i,j)]\lesssim M^4,\quad
     \mathcal E[s_i D_i]\lesssim M^4.
$$
可在左边另乘任一有界个位置总次数的固定多项式，或固定参数的指数。事实上活动量只读总表，可先将被动读数平均回[合并表的前缀](diagonal.md#同一张表的两个读数)。反向接回一枚同号荷，各外腿只能到场端，用多点同号上界。总次数是正交补度数加前缀访问数，接回后至多按最终配对图中相应位置的总端数支付。按[有限荷的局部度数矩](../disorder/charge.md#有限荷下的局部度数)放大这些位置，仍只付常数。由 (5) 和 $K_{ij}^2\le K_{ii}K_{jj}$，得到 (6) 后一式。

取[标记限制 (1)](pressure.md#在同一张表上)中 $m_i\asymp u, A_i\asymp u^4, U_i\asymp u^4$ 的部分。按总表平均 $s_i$ 即得在此部分 $\mathcal E s_i A_i\gtrsim u^{15}$，而不带 $s_i$ 的 $\mathcal E A_i$ 贡献至多 $C_0 u^{12}$。故在这份细表上仍可保留 $s_i\ge c_1 u^3$ 且 $i$ 和邻点的全部次数有固定上界，所留质量至少是 $u^{15}$ 的固定倍。对有界次数，$R_i\gtrsim1$，$A_{i,+i}\gtrsim A_i$，后者直接用带荷角图的局部度数矩和 Beta 积分。由 (2)、(5)，取 $F=\min(1,s_i/(c_2 u^3))$ 及合适的正常数 $c_2$，得到
$$
           \mathcal E[y_i A_i F]\gtrsim u^{15},
            \qquad \mathcal E[D_i F]\le C_0 u^{17}.
$$
用 (3) 第一行及 (4)，$2t T_{ij}\le K_{ij}$，即得 (6) 第一式。尤其同一个被动轴的两份条件二点的乘积须在多于任意 $o(u^{-2})$ 个位移的范围出现。这里没有把其平方替换成在同一份高斯配对里强制两条不同跨线。
