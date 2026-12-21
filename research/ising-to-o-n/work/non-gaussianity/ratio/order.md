# 任意固定阶的磁二点差分检测

**研究稿，待复核。** 采用[磁二点差分](defect.md)的模型和记号。任给固定正整数 $K$，该页 (1)–(3) 可在同一列上要求对全部 $1\le k\le K$ 成立。也可以用同一列 $R$ 对所有固定 $k\ge1$ 同时得
$$
       \frac{R^{4k} L_k(c_k R)}{g_R}
           \gtrsim_{\nu,k}\left(\frac{g_R}{A_R^{(\nu)}}\right)^2,
                                                                    \tag{1}
$$
其中 $c_k\in(0,1]$ 是允许依赖 $k$ 的固定二进倍率。结论不保证误差常数随阶数的增长。

## 在磁二点上降阶

只需沿用[所选下降步 (7)](defect.md#选一个可检验的轴点)，证明任一子列都不能对某个固定 $k$ 满足[该页 (6)](defect.md#轴上的反射范数)。先反设其成立。反射比较 (5) 对任意固定 $k$ 不变。另有
$$
                       L_1(n)^k\le g_n^{k-1}L_k(n)
                           \qquad (n>2k).
$$
确实令 $L_0=g$，在同一镜面内取 $\Delta_{\rm lat}^{i-1} z$ 和 $\Delta_{\rm lat}^{i+1} z$，得 $L_i(n)^2\le L_{i-1}(n)L_{i+1}(n)$。故在各固定倍率 $v>0$ 有 $R^4L_1(\lfloor vR\rfloor)/g_R\to0$。由[同一调和论证](defect.md#轴上的反射范数)，定标磁二点为 $1/|x|_2$，消掉轴值下降异常。这里没有把 $(A_R^{(\nu)}/g_R)^2$ 一同带入低阶界。

在三点 $J_R$ 中，用[荷二对单臂之比 (4)](defect.md#从普通二点控制荷二和单臂之比)和原阶误差，严格分离时的反射 Cauchy 适用于 $R^{2k}\Delta_{\rm lat}^k\bar z_u$。由[偏方程延拓](null.md#用另一枚普通端延拓)，局部有界的非负对称极限 $J$ 有
$$
             \Delta_x^k J=\Delta_y^k J=0\qquad(0,x,y\text{ 互异}).
$$
多调和函数的实解析性仍可作相同延拓。与[双调和的情形](biharmonic.md#分离偏方程)相同，保留在两端同时远时 $J(x,y)\le1/|x|_2+1/|y|_2$ 及一端远时局部有界的性质。下面给出高阶时对角和角向的两个处理。

## 用常系数系统去掉对角项

令 $U=\mathbb R^3\setminus\{0\}$，$D=\Delta_x^k J$ 于 $U\times U$。该分布支撑在对角。若 $k=1$ 则直接可去，以下 $k\ge2$。令 $m=2k-3$。有分布 $a_\alpha$ 于 $U$ 使
$$
           D(f\otimes h)=\sum_{|\alpha|\le m}
                              \langle a_\alpha,(\partial^\alpha f)h\rangle .
                                                                    \tag{2}
$$
事实上若测试 $\Phi$ 的 $x$ 方向 $m$ 阶及以下各阶导数在对角都为零，乘以宽 $\epsilon$ 的光滑对角截断后，将 $\Delta_x^k$ 打在乘积上再对局部有界 $J$ 积分，得到 $O_\Phi(\epsilon^{3+m+1-2k})=O_\Phi(\epsilon)$。Taylor 展开至 $m$ 阶，即得 (2)，见[二阶的截断](biharmonic.md#从两侧消掉碰撞项)。

由 $J$ 对称及两算子可交换，
$$
                 D(f\otimes\Delta^k h)=D(h\otimes\Delta^k f).
$$
局部取 $f(x)=e^{t\cdot x}$，在 $\operatorname{supp}h$ 邻域外截断。令 $q(t)=t_1^2+t_2^2+t_3^2$，$A(t)=\sum_\alpha t^\alpha a_\alpha$。移走 $h$ 上的导数并除掉指数，得
$$
             q(\partial+t)^k A(t)
                  -q(t)^k\sum_\alpha(-\partial-t)^\alpha a_\alpha=0 .
                                                                    \tag{3}
$$
这是关于 $t$ 的多项式恒等式。取每个系数为一行，得常系数矩阵方程 $M(\partial)a=0$。对任意复向量 $\xi\ne0$，$M(\xi)$ 满列秩。确实，若某个系数向量给多项式 $P$ 满足
$$
                q(t+\xi)^k P(t)=q(t)^k P(-t-\xi),
$$
则 $q(t)^k$ 整除 $P(t)$。这是因为三变量非退化二次型 $q$ 在复数域不可约，其非平凡平移与它不同且互素。而 $\deg P\le2k-3$，所以 $P=0$。

因此每个满列阶子式代入 $\partial$ 都将各 $a_\alpha$ 消为零，用方阵伴随矩阵即可。所有这些子式的公共复零点只可能是零点。由 Hilbert 零点定理的根理想形式，每个 $\xi_i$ 的某个正整数次幂属于这些子式生成的理想。于是 $\partial_i^N a_\alpha=0$ 对某个统一的 $N$ 成立。局部卷积光滑后是每个变量次数小于 $N$ 的多项式，有限维空间在分布拓扑闭，故各 $a_\alpha$ 局部为多项式。由 $U$ 连通可取同一多项式。

最后取 $\Phi_T(x,y)=\Phi(x/T,y/T)$，$\Phi$ 支撑在 $2<|x|_\infty,|y|_\infty<3$ 且靠近对角。由两端同时远的界，
$$
                     |D(\Phi_T)|\lesssim_\Phi T^{5-2k}.
$$
对任一 $\alpha$ 取 $\Phi(x,y)=(x-y)^\alpha\chi(x-y)\varphi(y)$，$\chi$ 在零附近为一，令 (2) 只留下该 $\alpha$。若 $a_\alpha$ 为次数 $l$ 的非零多项式，选取与最高齐次项配对非零的 $\varphi$，左边为 $T^{3+l-|\alpha|}$ 的量级。由于 $3+l-|\alpha|\ge6-2k$，这不可能。故 $D=0$。两变量互换，联合椭圆正则性表明 $J$ 在全部 $U\times U$ 光滑。

## 保持角窗不变，只改变径向分布

固定 $y$ 时，$J$ 关于 $x$ 的球面平均仍只有 $1,1/r$，其中 $r=|x|_2$。事实上阶数 $l$ 的球谐系数满足 Euler 方程，幂根为
$$
                   l+2i,\quad -l-1+2i,\qquad 0\le i<k.
$$
这些根互异。球面平均取 $l=0$ 再用无穷远有界即可。其余球谐系数由非负性得 $O_y(1+1/r)$，故允许的幂只剩 $0,-1$。$l$ 偶数且 $l\ge2$ 时只允许 $-1$，$l$ 奇数时只允许 $0$。阶数充分大时全无。比[双调和情形](biharmonic.md#在一条腿上独立取立方平均)多出的偶数阶可能有立方不变量。

对两变量分别作正负平均，消去奇数阶。由对称性及两端同时远时的上界，所得核在 $x=r\omega,\ y=s\theta$ 写成
$$
       J_{\rm ev}(x,y)=\frac{A(\omega,\theta)}{rs}
                            +\frac{B(\omega)}r+\frac{B(\theta)}s ,
$$
且 $B\ge0$，例如固定 $r,\omega$ 令 $s\to\infty$。现在取两个光滑概率窗 $\mu,\nu$，角向分布为同一个偶的光滑概率密度 $\psi$，径向独立，半径均值 $r_\mu<r_\nu$。由[同号背景均值比较](null.md#单臂比例的斜率)，$h(\mu,\nu)/t_R$ 的极限为 $A_{\psi\psi}+B_\psi(r_\mu+r_\nu)$，$-h(\nu-\mu,\nu-\mu)=o(t_R)$。所以
$$
           \lim_R\frac{t(\nu)-t(\mu)}{t_R}
                         =B_\psi(r_\nu-r_\mu)\ge0.
$$
取 $\epsilon>0$ 小，内窗半径在 $(1-2\epsilon,1-\epsilon)$，外窗半径在 $(2+\epsilon,2+2\epsilon)$。使 $\psi$ 支撑充分靠近 $\pm e_1$，令内窗 $|x|_1<1$ 而外窗 $|y_1|>2$。由位置比较，内窗 $P\ge p_R$ 而外窗 $P\le p_{2R}$。磁二点已定标为 Coulomb 核，故
$$
                 \liminf t_{2R}/t_R\ge (1-2\epsilon)/(1+\epsilon).
$$
令 $\epsilon\downarrow0$，排除了另一种下降异常。

至此[磁差分 (6)](defect.md#轴上的反射范数)对每个固定 $k$ 都不能在所选步的任何子列成立。仍用该文末节的单调性与对角选取，得到 (1)。对有限个 $k$ 取倍率的最小值后重定标即可。
