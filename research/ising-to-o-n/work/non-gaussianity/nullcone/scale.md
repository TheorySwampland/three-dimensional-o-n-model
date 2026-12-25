# 在一般磁核下逐点缩放零向量

**研究推导，待复核。** 取[磁链](../tensor/apply.md#结论)的三维周期磁化率端点、W、宽二荷纪录和共同分离核极限，固定有限 $N\ge3$。沿用[编号配对](diagram.md#指定配对)的记号，允许一般正 Yukawa 混合 $G$。只读至多两处张量的分离磁矩。以下上界在格距极限后成立，常数不依赖位置、阶数和核的短距增长率。

## 行和不超过一

令 $d_i$ 为位置 $x_i$ 的编号腿数，磁点为一，标记为二，标记集为 $I$，$m$ 为总位置数，$n=|I|$。每点取方向 $q_i=(e+\mathrm i u_i)/\sqrt2$，其中 $e$ 为固定单位实向量，$u_i$ 为 $e^\perp$ 中任意单位实向量。记 $p_{ij}=q_i^{\mathsf T}q_j$。令
$$
       U_{ij}=p_{ij}G(x_i-x_j)\quad(i\ne j),\qquad U_{ii}=0.
$$
取 $a_i>0$，使 $W_{ij}=a_i a_j U_{ij}$ 满足 $\max_i\sum_j W_{ij}\le1$。则
$$
 \boxed{\qquad
       \limsup_R\sum_\pi \rho_{R,\pi}
                   \prod_{\{i,j\}\in\pi} a_i a_j p_{ij}
                              \le C^m .
       \qquad}                                                       \tag{1}
$$
给定这些位置、方向及 $a_i$ 后取极限。$a_i$ 可依赖整表。关键是把[匹配多项式中添一个编号的代价](diagram.md#添一个编号的代价)改为按行求和的代价。

## 分组调节辅助源

在[实根的平方和 (3a)、(4)](diagram.md#实根的平方和)中用 $A_i=a_iP_i,\ B_i=a_i^2D_i$。给所有辅助腿选同一零方向 $q_0$，使 $p_{i0}>0$ 对所有原编号都成立，这里用 $N\ge3$。各点 $x_j$ 附近取一个与原表互异的位置 $o_j$，置
$$
       \beta_j=[a_j p_{j0}G(x_j-o_j)]^{-1},\qquad
       H_i=a_i p_{i0}\sum_{j=1}^m\beta_j G(x_i-o_j).
$$
可使 $1\le H_i\le2$，因为本组给一，而 $G$ 在零处发散，离开零处连续，各异组项可同时压小。取定这些 $o_j$。每组取 $d$ 个不同的辅助点 $o_{jk}$，所有位置两两互异。在 (3a) 中将辅助因子换为
$$
               \prod_{j=1}^m\prod_{k=1}^d
                        (1-\mathrm i z\beta_j P_{o_{jk}}/d).
$$
稳定性不变，$t^j$ 系数 $c_j(z)$ 的 $z$ 次数仍至多 $m+j$，因为两根辅助腿不相配。

先对固定辅助位置取格距极限，再令 $d\to\infty$ 及 $\max_{j,k}|o_{jk}-o_j|\to0$。于是[头三项的匹配公式 (7)](diagram.md#辅助磁腿与匹配多项式)原样成立，未配点权为 $z H_i$，匹配边权为 $-W_{ij}$，余项
$$
       E_{ij}=\tfrac14 a_i^2 a_j^2 p_{ij}^2
                  [K(x_i-x_j)-2\alpha^2G(x_i-x_j)^2]
             \in[0,C W_{ij}^2].
$$
事实上，给每个未配点选择相连的组后，同组内不同辅助编号的分配数除以 $d$ 的相应次幂仍趋于一。再求和所有组选择就得到 $H_i$。此处辅助位置的极限只用于零、一次和二次系数。

## 添点误差按行可和

令 $M(S)$ 为[带符号的匹配和](diagram.md#辅助磁腿与匹配多项式)。在原编号集 $V$ 上给每个 $i\in I$ 备一份复制编号 $i'$，各自沿用原系数，同源复制间边权为零。扩表每行的和至多二。取 $8\le z\le16$，对扩表的任一子集和新编号，
$$
       R_u(S)=\frac{M(S+u)}{M(S)}
             =zH_u-\sum_{b\in S}\frac{W_{ub}}{R_b(S-b)}
                      \in[4,32] .                                  \tag{2}
$$
由空表起归纳即可，所有 $M(S)>0$。对 $u\ne v$ 记
$$
        D_{uv}=\max_{S:\ u,v\notin S}|R_u(S+v)-R_u(S)|,\qquad D_{uu}=0.
$$
两份递推式相减，得
$$
        D_{uv}\le \tfrac14 W_{uv}
                      +\tfrac1{16}\sum_b W_{ub}D_{bv},\qquad
                  \max_u\sum_v D_{uv}\le 1 .
$$
第二式是按行求和再取最大值。因而置 $r_i=R_{i'}(V)$ 后，
$$
     \sum_{i,j\in I,\ i\ne j}
        \left|\frac{M(V+i'+j')}{M(V)}-r_i r_j\right|
                   \le 32\sum_{i,j\in I}D_{j'i'}\le 32 n .
$$
又 $M(V-i-j)/M(V)\le1/16$，而 $\sum_{i,j\in I}E_{ij}\le Cn$。这使[高次项](diagram.md#高次项)中 $(c_1/c_0)^2-2c_2/c_0$ 的两步极限至多为 $C n$，包括 $\sum_{i\in I} r_i^2\le 32^2 n$ 的对角贡献。常数项极限 $M(V)\le32^m$。故在 $[8,16]$ 上每个固定 $z$ 都有
$$
       \limsup_{d\to\infty}\limsup_{R\to\infty}|c_n(z)|\le C^m .
$$
$n=0$ 只用常数项。按 $z$ 次数至多 $m+n$ 用等距节点插值回零，系数绝对值之和至多 $(4\mathrm e)^{m+n}$。$c_n(0)$ 不含辅助腿，取模后由[编号配对 (2)](diagram.md#复颜色)等于 (1) 左侧上极限内的和乘 $2^{-n}$。即得 (1)。

## 纯张量的永久式

若每个位置都放两根腿，则
$$
    \boxed{\qquad
       \limsup_R\sum_\pi \rho_{R,\pi}
                        \prod_{\{i,j\}\in\pi}p_{ij}
                         \le C^m\operatorname{per} U .
           \qquad}                                                  \tag{3}
$$
与[同一平面的永久式](../frequency/permanent.md)相比，允许每点使用不同方向，$U$ 为原来 $m$ 点的对称矩阵，零对角。

给 $U$ 每个元素加 $\epsilon>0$ 得 $U_\epsilon$。取
$$
    \frac12\sum_{i,j}(U_\epsilon)_{ij}\exp(t_i+t_j)-\sum_i t_i
$$
在实向量上的极小点。对角项和线性项保证其存在。令 $a_i=\exp(t_i)$，由驻点方程，$S_{ij}=a_i a_j(U_\epsilon)_{ij}$ 为双随机矩阵。由[稳定多项式的容量下界](../frequency/permanent.md#消去辅助权)应用于 $\prod_i(\sum_j S_{ij}x_j)$，有 $\operatorname{per}S\ge m!/m^m$，因为加权算术几何平均给该多项式的容量为一。故
$$
        \prod_i a_i^{-2}=
              \operatorname{per} U_\epsilon/\operatorname{per} S
                         \le \mathrm e^m\operatorname{per}U_\epsilon .
$$
用 (1) 后送 $\epsilon\downarrow0$ 即得 (3)，包括永久式为零的情形。

例如 $U$ 中的 $p_{ij}$ 可直接撤去，左侧也撤去。确实各点独立取同一实二维平面上均匀的 $u_i$，则每条边的 $\mathbb E\log p_{ij}$ 为同一有限常数。按每图用 Jensen，再用 $0\le p_{ij}\le1$ 控制右侧。取角平均以前，可先选一组所有异点内积严格正的方向，由 (1) 知每个配对系数有界，沿实现所求上极限的子列令有限多个系数同时收敛。这样不用交换随机上极限和积分。单独保留一枚圈时，永久式仍会包含分成多枚圈的项，下一步改用[有效电阻和单圈树](tree.md)消除这笔费用。
