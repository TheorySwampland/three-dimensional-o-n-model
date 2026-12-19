# 接线二点的串联与全尺度扭转下界

下文取有限图上的经典零场铁磁 $XY$，容许平行边及零耦合。对于不交非空点集 $A,B$，把 $A$ 的全部自旋锁成一个自由角，把 $B$ 的全部自旋锁成另一个自由角。两个角的点积均值记 $\tau(A,B)$。在两角都固定且相等时相对转角的曲率记 $T(A,B)$。对全格上固定有限点集，接线读数取有限自由盒穷竭，下文也会直接使用有限大盒形式。

## 串联与分片

**命题。** 若 $F$ 与 $A,B$ 分别不交，且删除 $F$ 后 $A,B$ 间没有通路，则

$$
\tau(A,B)\le\tau(A,F)\tau(F,B). \tag{1}
$$

右边两项均在原图中重新接线，原来的另一端恢复为普通格点。若 $F$ 由 $F_1,\ldots,F_k$ 覆盖，每片为非空子集，则

$$
T(F,B)\le\sum_{\ell=1}^k T(F_\ell,B),
\qquad
\tau(F,B)\le8\sum_{\ell=1}^k \tau(F_\ell,B). \tag{2}
$$

证明 (1) 时，在 $A,B$ 分别接线的图上给定 $F$ 全部自旋，两端条件独立。由[任意角度的全对齐比较](../ising-ii/annulus/twist.md#任意角度与全对齐比较)，第一端的条件一荷均值的模至多是 $F$ 全固定为零时的相应值。给定 $F$ 后，第二端所在部分消去，是否保留其接线毫无影响。将 $F$ 固定为零等价于在 $A,F$ 两组分别接线后读点积。第二端同理，均值之积取绝对值后平均即得 (1)。

证明 (2) 时可先将贴片分成不交部分，因接线读数随两端扩大只增不减。加有限正场 $u=\sum_\ell u_\ell$ 在 $F$、$v$ 在 $B$，由横向核逐项随场减小，

$$
u^{\mathsf T}K_{u+v}v\le\sum_\ell u_\ell^{\mathsf T}K_{u_\ell+v}v.
$$

送场强至无穷得第一式。[角度零点比较](phase/angle.md#反向控制与等价判据)给

$$
\tfrac12\frac{\tau}{1-\tau}\le T\le2\frac{\tau}{1-\tau}.
$$

若有一片 $\tau\ge1/2$，(2) 末式平凡成立。否则 $\tau(F,B)\le2T(F,B)\le8\sum_\ell\tau(F_\ell,B)$。

## 有限尺度判据

在三维最近邻模型取[标准柱曲率](spectrum.md) $\mathcal T_R$。存在绝对常数 $c_*>0$，对任意 $\beta>0$ 及任意整数半径 $R\ge1$ 有

$$
\mathcal T_R<c_*
\quad\Longrightarrow\quad
G_\beta(0,x)\le C \exp(-c|x|_\infty/R) . \tag{3}
$$

其中 $G_\beta$ 是全空间自由态点积。故在自由磁化率发散区 $\beta\ge\beta_\chi$，

$$
\inf_{R\ge1}\mathcal T_R\ge c_* .\tag{4}
$$

证明时记 $Q_r(x)$ 为 $\ell^\infty$ 球。对任意中心 $x$，令 $F_x$ 为半径 $4R+1$ 的外壳。由[环带到标准柱的比较](../os/vector/twist.md#把三维环带压到一个标准柱体)与角曲率单调性，

$$
\tau(Q_R(x),F_x)\le 2T(Q_R(x),F_x)\le12\mathcal T_R.
$$

这一估计对足够大的有限外盒一致成立，因可将整个 $Q_{4R}(x)$ 之外的点接到同一端。$F_x$ 可用至多 $k_0$ 个半径 $R$ 的立方体覆盖，中心在 $F_x$ 上，$k_0$ 为绝对常数。例如取每面上的极大 $R$ 分离点集即可。固定远端格点 $y$，当 $|x-y|_\infty>6R$ 时，(1)–(2) 给出

$$
\tau(Q_R(x),\{y\})\le
96 k_0\mathcal T_R\, \max_{x'\in F_x}\tau(Q_R(x'),\{y\}).
$$

可先取热力学极限再迭代，也可按所需的有限迭代次数选择足够大的有限盒。每步中心移动至多 $5R$。取 $c_*=1/(192 k_0)$，从 $x=0$ 出发至少可迭代 $\lfloor(|y|_\infty-6R)_+/(5R)\rfloor$ 次，最后用 $\tau\le1$。第一步前再用 $G_\beta(0,y)\le\tau(Q_R(0),\{y\})$ 就证得 (3)。

## 化学势压强与横向质量

记 $g_\beta$ 为[纯虚扭角体压强](potential.md)。对 $\beta\ge\beta_\chi$，有

$$
g_\beta(\mu)\gtrsim_\beta \frac{|\mu|^3}{\log^2(1/|\mu|)}\quad(\mu\to0),\qquad
\limsup_{\mu\downarrow0}\frac{g_\beta(\mu)}{\mu^3}>0. \tag{5}
$$

第一式直接使用[一荷柱体的估计](../infrared/sharpness/cylinder.md#温区积分) $E_1(R)\le(2\log R+C_\beta)/R$。取 $R=\lceil 10|\mu|^{-1}\log(1/|\mu|)\rceil$，(1) 的体压强变分公式给 $g_\beta(\mu)\ge(|\mu|-E_1(R))/|B_R|$。

对第二式，若 $\mathcal T_R$ 无界，[传递谱归约](spectrum.md)已经给出某列 $R E_1(R)\le C$。若 $\mathcal T_R$ 有界，由 (4) 及角度零点比较，两端接线点积 $\tau=b_1(L)/b_0(L)$ 一致远离零，记号同 [谱分解](spectrum.md#传递算子)。前者在长度 $L=2R+2$ 的柱体上读取。有 $b_0(L)\ge\lambda_0^L\psi_0(\mathbf0)^2$。依次应用该页的 (3)、(4) 和较短柱体分片界，

$$
c\,\lambda_0^L\psi_0(\mathbf0)^2
\le b_1(L)\le \lambda_1^{L/2}b_1(L/2)
\le C'\lambda_1^{L/2}\lambda_0^{L/2}\psi_0(\mathbf0)^2,
$$

故 $R E_1(R)\le C$ 在所有大半径成立。两种情形都可以在相应半径取 $\mu=(C+1)/R$ 得到第二式。特别地，若 $\sup_R\mathcal T_R<\infty$，则第一式的对数损失可以去掉，而且由[上界](potential.md#切成接线层)有 $g_\beta(\mu)\asymp|\mu|^3$。

结合[正场屏蔽判据](screen.md#屏蔽判据)，取 $\mu=m_T(h)/2$，得

$$
m_T(h)\ \lesssim_\beta\
 [hM(h)]^{1/3}\log^{2/3}(1/h) \quad(h\downarrow0).\tag{6}
$$

先用零压区判据及 $g_\beta(m_T/2)\le hM/6$ 知 $m_T\to0$。若 $m_T<h$ 则由 $M\gtrsim h^{1/3}$ 即得，否则 $\log(2/m_T)\lesssim\log(1/h)$，由 (5) 得 (6)。若 $\sup_R\mathcal T_R<\infty$，则 (6) 也可去掉对数损失。这里给出的均为横向质量上界，未补足[足够推出非高斯性的质量下界](screen.md#屏蔽判据)。
