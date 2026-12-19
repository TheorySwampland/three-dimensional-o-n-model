# 隐图中分离支撑的平方根比较

## 定理

沿用[单一外端](field.md)的图。半图上的隐藏点构成最大度四的任意有限简单图，边强为 $J_{ij}\in[0,0.235]$。每个隐藏点 $x_i$ 以 $K_i\in[0,0.47]$ 接同一个外端 $z$。其中一部分点还可各接一个独立的共同记录 $m_i$，其边强 $c_i\in[0,0.235]$。要求
$$
c_i>0\quad\Longrightarrow\quad \deg_X(i)\le3.
$$
即当共同记录边也计入时，平面度数仍至多为四。各 $m_i$ 没有其他边。设
$$
q=0.53,\quad D=(I-qJ)^{-1},\quad d=1-z\cdot z'.
$$
则逐对成立
$$
\frac{\int A_z A_{z'}\,dm}{\int A_0^2\,dm}
\le\frac{\int B_z B_{z'}\,dm}{\int B_0^2\,dm}
\exp\left[-0.002d\sum_i c_i^2 (DK)_i^2\right].\tag{1}
$$

不要求 $K$ 与 $c$ 的支撑有交集。因而外端和共同记录之间允许有任意宽的隐图。只要有正强度通路且角度不同，(1) 就有严格余量。该结果与[直接的星形下界](transmission.md)共用拆点图估计。这里真正新增的是把合并图中的磁化下界传递到没有外端边的点。记录之间的边、多个不同方向外端和一般未观测体网络仍不在此定理范围内。

## 合并图磁化的逐点下界

取合并后的隐藏图，内部边强 $2J$，共同方向 $e_1$ 上的场为 $2K$。记 $M_i=\langle e_1\cdot x_i\rangle$。将点 $i$ 与其关联边删去，场保持不变，删点图的读数加上上标 $(i)$。对所有 $\deg_X(i)\le3$ 的点，
$$
M_i\ge0.61(DK)_i .\tag{2}
$$

### 磁化递推

写 $X_j=e_1\cdot x_j$，$u=K_i e_1+\sum_j J_{ij}x_j$，$r(t)=I_1(t)/I_0(t)$。直接积分 $x_i$，
$$
M_i=\frac{\mathbb E^{(i)}[(e_1\cdot u) I_1(2|u|)/|u|]}{\mathbb E^{(i)} I_0(2|u|)} .
$$
函数 $I_1(2|u|)/|u|$ 是 $|u|^2$ 的非负系数幂级数，$|u|^2$ 又是非负余弦项与常数之和。因此由 Ginibre 正关联可得
$$
M_i\ge
\left(K_i+\sum_j J_{ij}M_j^{(i)}\right)
\mathbb E\left[\frac{r(2|u|)}{|u|}\right].\tag{3}
$$
最后一个期望已经回到**未删点**的完整图，这是由于 $I_0(2|u|)$ 正是该边缘相对于删点图的增权。

给定其余变量，任意一点的场模长不超过 $2(0.47+4\cdot0.235)=2.82$。故 $M_j\le r(2.82)<0.8$，且 $j\ne l$ 时 $\langle x_j\cdot x_l\rangle\le0.8$。对度数至多三的 $i$，
$$
\mathbb E|u|^2\le
0.47^2+1.6\cdot0.47\cdot0.705+
0.8\cdot0.705^2+0.2\cdot0.235\cdot0.705<1.088^2.
$$
由[单点公式](temperature.md)，$r(2\sqrt y)/\sqrt y$ 递减且凸。Jensen 给出 (3) 右侧的期望至少为 $r(2.176)/1.088>0.665$。所用两个 $r$ 的数值界均可取 $I_l(v)$ 的前十一项，余项以首个略去项除以 $1-(2.82/2)^2/144$ 控制。

### 线性逆矩阵的递推

置 $U=DK$。由 Schur 补，
$$
U_i=D_{ii}\left(K_i+q\sum_j J_{ij} U_j^{(i)}\right).
$$
对 $i$ 的逆矩阵列，令 $p_j=D_{ji}/D_{ii}$。则 $p_i=1$，$j\ne i$ 时 $p_j=q\sum_l J_{jl}p_l$。由 $q\|J\|_\infty<1$ 知非负的 $p_j$ 至多一。记 $p_*=\max_{j\ne i}p_j$，空集时取零。没有 $i$ 为邻点的 $j$ 满足 $p_j\le q\cdot0.94 p_*$，其余点满足 $p_j\le q(0.235+0.705 p_*)$。因此
$$
p_*\le\frac{0.235 q}{1-0.705 q},\qquad
D_{ii}\le(1-0.705 q p_*)^{-1}<1.081
\quad(\deg_X(i)\le3).
$$
对点数归纳可证 (2)。在删点图中每个原邻点度数至多三，故由 (3)
$$
M_i\ge0.665\left(K_i+0.61\sum_j J_{ij}U_j^{(i)}\right)
\ge0.61\cdot1.081\left(K_i+q\sum_j J_{ij}U_j^{(i)}\right).
$$
最后只需 $0.665\ge0.61\cdot1.081$ 及 $0.665\ge1.081q$。空邻点同理。这样既控制了长路，也控制了线性逆矩阵中重复访问的代价。

## 横向协方差

记 $\mathcal K$ 为边强 $2J$、正场 $2K$ 下沿 $e_2$ 的横向核。对支撑在 $S=\{i:c_i>0\}$ 上的实向量 $v$，
$$
v^{\mathsf T}\mathcal K v\le\chi\|v\|^2,\qquad
\chi=\frac{1}{2(1-3\cdot0.235)} .\tag{4}
$$
确实，由[横向逐项单调性](../../lee/response.md#正场与分离源)，$\mathcal K$ 的元素非负且至多为零场点积核的一半。在零场整数流展开中，带一对正负单位电荷的流含一条从正端指向负端的简单路。沿该路减去一个单位后成为零源流。原权与新权之比至多为路上各 $J_{ij}$ 的乘积，因为
$$
I_n(2J_{ij})/I_{n-1}(2J_{ij})\le J_{ij}/n\qquad(n\ge1).
$$
给定路径时可逆，故二点函数被全部此类路径权之和控制，对角项计空路。从 $S$ 内出发，第一步至多三种选择，后续每一步不回头也至多三种。求和给 (4)。

## 负向补偿

令 $\mathcal A,\mathcal B$ 为 (1) 中两积分比。对 $i\in S$ 令 $a_i=r(2c_i)$，测试向量 $v_i=\lambda_i(z-z')$，$\lambda_i\ge0$。按[指数测试式 (5)](field.md)对 $m$ 用 Cauchy–Schwarz，再按 $\log I_0(\sqrt y)$ 的切线积分掉各 $m_i$。保持新外场的实际方向，此时
$$
\log\mathcal A\le
d\sum_{i\in S}\frac{a_i\lambda_i^2}{2c_i}
+\log\left\langle\exp\left[-\sum_{i\in S}a_i\lambda_i (z-z')\cdot x_i\right]\right\rangle_{2J,2K z}.
$$
第二项使用[行列式给出的单方向压强界](../../walsh/finite/pencil.md)式 (1)。此处扰动沿同一个向量 $-(z-z')$，各点的倍率 $b_i=a_i\lambda_i$ 非负。纵向分量为 $-d$，模平方为 $2d$，故该项至多
$$
-d\sum_i b_i M_i+d b^{\mathsf T}\mathcal K b
\le-d\sum_i b_i M_i+d\chi\sum_i b_i^2.
$$
这一步允许 $K_i=0$ 的点直接接受负向补偿。取 $\lambda_i=c_iM_i/(1+2c_i a_i\chi)$，由 (2) 和 $1/(1+c_i^2/2)\le a_i/c_i\le1$，
$$
-\log\mathcal A\ge
\frac d2\sum_i\frac{c_i a_i M_i^2}{1+2c_i a_i\chi}
\ge\frac d2\frac{0.61^2}{(1+0.235^2/2)(1+2\cdot0.235^2\chi)}
\sum_i c_i^2 U_i^2
\ge0.304\frac d2\sum_i c_i^2 U_i^2 .
$$
在 $S$ 外的求和项取零。

对拆点图用[交叉协方差公式](transmission.md)的 (3) 及其后 $U$ 矩阵的分解，得到
$$
-\log\mathcal B\le\frac d2
\frac{q^2}{1-2q^2\cdot0.235^2/(1-0.94q)}\sum_i c_i^2 U_i^2
\le0.30\frac d2\sum_i c_i^2 U_i^2 .
$$
本页 $U=DK$ 是向量。两式合并即为 (1)。
