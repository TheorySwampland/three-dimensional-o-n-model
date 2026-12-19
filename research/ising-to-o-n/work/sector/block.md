# 允许任意多环的单点拼接图

[树上单泡估计](tree.md)的逐边消去有一个带环版本。下面只讨论 XY 自由态，一个块内可有任意多点和边，拼接树的分支数也不受限。所得常数由块内两个关联界决定。分隔集只有一个点这一条件仍很重要。

## 假设与结论

有限零场铁磁 XY 图由下述规则生成。先取一个根块，再接上若干子块，每个子块只以一个顶点 $p$ 与先前部分相交。所有以后在同一个 $p$ 接入的块都记为最早含 $p$ 的块的直接子块。除接点外，每块的点称新点，根块的所有点都是新点。各块的边不重合。给每点的测试权只记在它首次加入的块中。若根块只有一个顶点，规则不变。

记 $G^A$ 为单独块 $A$ 的自由二点函数，采用点积归一化。假设存在 $0<g\le1$ 和 $0\le r<1$ 使

* 每块任意两点 $v,w$ 满足 $G^A_{vw}\ge g$。
* 每个非根块的接点 $p$ 和每个新点 $v$ 满足 $G^A_{pv}\le r$。

有统一正下界、有限上界的非零边耦合与有界大小的连通块满足条件。下界可沿一条简单路并用 Ginibre 单调性得到，上界由紧性与有限耦合时自旋不被固定得到。下文不需要块大小有界。

对全图记 $G_{ij}=\mathbb E z_i\bar z_j$，$u=Gf$，$V=f^{\mathsf T}Gf$，$z_i=e^{i\theta_i}$，$z_f=\sum f_i z_i$。对所有 $f,h\ge0$，

$$
\boxed{\left(\sum_x h_x u_x^2\right)^2
\le C(g,r)\,\left(2V^2-\mathbb E|z_f|^4\right)
\sum_{x,y}h_x h_y G_{xy}^2.}
\tag{1}
$$

## 单点连接处的四阶矩

给定接点自旋，两侧条件独立。单侧自由配分函数在固定接点后与该自旋的角度无关。因此各块的自由态正是全图边缘分布。穿过接点 $p$ 的二点函数相乘，$G_{xy}=G_{xp}G_{py}$。

对任一子树上的非负加权自旋和 $M$，接点为 $p$，记

$$
y=\mathbb E M\bar z_p,\qquad q=\mathbb E M^2\bar z_p^2.
$$

这里 $M$ 用复坐标。由旋转与反射对称性，

$$
\mathbb E[M\mid z_p]=y z_p,\qquad
\mathbb E[M^2\mid z_p]=q z_p^2,\qquad
0\le q\le y^2.
\tag{2}
$$

最后一个上界由[双副本定向数中的 (4)](../switch/identity.md)逐对作用。标记点为 $p$ 时，单访数 $b_p$ 满足 $0\le b_p\le n$，故 $\mathbb E z_i z_j\bar z_p^2=[b_p^2]\le[n b_p]=G_{ip}G_{jp}$。

定义四线性型 $\mathcal J$ 为同一实分量联合四阶累积量的 $-8/3$ 倍，即

$$
\mathcal J(M,M,M,M)=2(\mathbb E|M|^2)^2-\mathbb E|M|^4.
$$

所有正测试的混合项均非负。还有

$$
\mathcal J(M,M,M,z_p)\ge y^3/2.
\tag{3}
$$

事实上，用[匹配表示](matching.md)的 $J$ 记号，$J(Mp;\cdot\,\cdot)$ 是半正定核，见[同行极化](residue/polarization.md)。经正腿克隆求和与极限仍半正定。硬约束给出 $J(Mp;pp)=y$，$J(Mp;Mp)=y^2/2$，所以 $J(Mp;MM)\ge y^3/4$。由极化，$\mathcal J(M,M,M,z_p)=2J(Mp;MM)$。当 $y=0$ 用非负性即可。

在一个块上，把每个新点的本地权视为一个来源，再把每个子块以下的全部权各视为一个来源。第 $i$ 个来源的和记为 $M_i$，其接点为 $p_i$。本地来源即 $f_v z_v$，取 $p_i=v$。考察四条腿的来源标签。

* 四个不同来源时，用 (2) 的第一式逐个条件化。混合 $\mathcal J$ 恰等于把每个 $M_i$ 换成 $y_i z_{p_i}$ 后的值。
* 来源按 $2+1+1$ 或 $2+2$ 分组时，混合 $\mathcal J$ 至少为同样替换后的值。为看清符号，设 $X_i=\Re M_i$，$x_i=\Re z_{p_i}$。给定块自旋，$\mathbb E[X_i^2\mid\text{块}]=(\mathbb E |M_i|^2-q_i)/2+q_i x_i^2$。四阶累积量里与其他来源的协方差因此只乘 $q_i$，而两个交叉 Wick 项均乘 $y_i^2$。块上 $\operatorname{Cov}(x_i^2,x_j x_k)=\mathbb E[\bar z_{p_i}^2 z_{p_j} z_{p_k}]/8\ge0$，包括 $j=k$ 的情形。再用 $q_i\le y_i^2$，必要时对两个重复来源都使用此式。
* 来源按 $3+1$ 分组时，$M_j$ 来自另一侧，给定 $z_{p_i}$ 后，把它换成 $y_jG^A_{p_i p_j}z_{p_i}$ 即可。由 (3)，至少得到 $g y_i^3 y_j/2$。
* 四条腿均在同一子块来源时，完整保留这个子树的 $\mathcal J$。同一本地来源的四条腿贡献 $f_v^4$。

块上任意四点的 $\mathcal J$ 至少为 $2g^6/3$。这由[定向数估计 (6)](../switch/identity.md)取标记点为一个端点、其余三个二点函数用 $g$ 下界即可。故除同一子块来源外，各混合项至少为相应 $y$ 乘积的 $c=g^6/2$ 倍。

## 从下往上合并

在块 $A$ 内，把各来源的权 $y_i$ 按所接的点相加为 $F^A_v$，总和记作 $a_A$。子块 $D$ 传到父块的权为

$$
y_D=\sum_{v\text{ 为 }D\text{ 的新点}}G^D_{p_D v} F^D_v.
$$

于是 $g a_D\le y_D\le r a_D$。根据上面的混合项估计，把每层保留的完整子树项继续展开，得到

$$
\mathcal J(z_f,z_f,z_f,z_f)
\ge c\sum_A \left(a_A^4-\sum_{D\text{ 为 }A\text{ 的子块}}y_D^4\right)
\ge c(1-r^4)\sum_A a_A^4.
\tag{4}
$$

对非根块记 $b_A$ 为子树以外所有 $f$ 对其接点的二点加权和。对根块规定 $b_A=y_A=0$。若 $D$ 的接点 $p_D$ 是块 $A$ 的新点，置 $t_D=G^A_{p_Ap_D}$，根块的孩子取 $t_D=0$。则

$$
b_D\le a_A+t_D b_A,\qquad
\sum_{D\text{ 子块}}y_D\le a_A,\qquad
\sum_{D\text{ 子块}} y_D t_D^3\le r^2 y_A.
$$

最后一式用到非根块接点不再挂直接子块。选 $\varepsilon>0$ 满足 $\alpha=(1+\varepsilon)r^2<1$。由 $(s+t)^3\le C_\varepsilon s^3+(1+\varepsilon)t^3$，有

$$
\sum_D y_D b_D^3\le C_\varepsilon\sum_A a_A^4+\alpha\sum_A y_A b_A^3 .
$$

从而

$$
\sum_A (a_A^2+2a_A b_A)^2\le C_1(g,r)\sum_A a_A^4,
\tag{5}
$$

其中混合项用 $a_A^2 b_A^2\le a_A^4+a_A b_A^3$ 和 $g a_A\le y_A$ 处理，根块没有混合项。

## 对偶测试的平方和

对块 $A$ 的新点 $v$ 置 $t_v=G^A_{p_A v}$，根块置零。由二点函数穿过接点相乘，

$$
u_v=\sum_{w}G^A_{vw}F_w^A+t_v b_A,\qquad
u_{p_A}=y_A+b_A\quad(A\text{ 非根}).
$$

所以 $|u_v^2-t_v^2 u_{p_A}^2|\le a_A^2+2a_A b_A$，根块取左侧为 $u_v^2$。对每点 $x$，在从根到其所属块的每个块 $A$ 中，记 $v_A(x)$ 为通往 $x$ 的下一个子块接点。如果 $x$ 本就在 $A$ 首次出现，则 $v_A(x)=x$。逐级望远镜得到

$$
\sum_x h_xu_x^2\le\sum_A H_A(a_A^2+2a_A b_A),\qquad
H_A=\sum_{x\text{ 在 }A\text{ 子树中}} h_x G_{x,v_A(x)}^2 .
$$

对任意 $x,y$，它们在 $\sum_A H_A^2$ 中的系数只来自共同祖先块。最深共同块 $A$ 上，

$$
G_{xy}=G_{x,v_A(x)}G^A_{v_A(x),v_A(y)}G_{v_A(y),y}.
$$

这一式包括两个来源在同一点接入的情形。再向上每一级，两个平方因子各多乘一个至多 $r^2$ 的因子。故

$$
\sum_A H_A^2\le \frac1{g^2(1-r^4)}\sum_{x,y}h_x h_y G_{xy}^2.
\tag{6}
$$

合并 (4) 至 (6) 和 Cauchy–Schwarz 即证 (1)。

## 适用边界

块内的均匀下界允许直接控制所有在一个块内分开的四元组，单点接合使各来源的二阶信息只有一个实谐波系数。三维立方格的截面随尺度增长，两者都不可照搬。此结果给出了允许环路的一类检验图，也指出若改走分区证明，接合处二阶条件矩的比较是独立于二点传递的问题。
