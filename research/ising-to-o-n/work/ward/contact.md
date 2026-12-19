# 单点条件分布与空间 Ward 接触项

本节直接构造实际的格点自旋函数，能在任意有限组光滑自旋探针上实现指定的一阶变分。探针可以重叠。对一般向量场，这构造的是散度型接触插入，尚无局部张量原像。对内部旋转另外有精确的最近邻流。

## 记号和结论

沿用 [charge.md](charge.md) 的零场模型，$N\ge1$，$\beta$ 固定有限。写

$$
\Phi_a(f)=c_a\sum_x f(x)\cdot s_x,\qquad
D^a_j b(x)=\frac{b(x+a e_j)-b(x-a e_j)}{2a}.
$$

取空间向量场 $\eta$ 和标量 $\omega$ 光滑紧支撑，设

$$
V_x=\sum_j\eta_j(x)D^a_js_x+\omega(x)s_x,\qquad
K_a f=-\sum_jD^a_j(\eta_j f)+\omega f.
\tag{1}
$$

于是 $c_a\sum_x f(x)\cdot V_x=\Phi_a(K_a f)$。例如在维数 $\Delta$ 的标量初级场约定下，取 $\omega=\frac\Delta3\operatorname{div}\eta$，极限测试函数变分便为 $Kf=-\eta\cdot\nabla f+(\Delta/3-1)(\operatorname{div}\eta)f$。此处 $\Delta$ 是可选参数，变化公式本身不推导临界维数或共形性。

设 $c_a=O(a^{3/2})$。下文构造实的 $X_a(\eta,\omega)=\sum_x X_x$，其中 $X_x$ 线性依赖 $\eta(x),\omega(x)$，支撑在 $x$ 的固定格步邻域，$|X_x|\le C/a$。对光滑紧支撑的实向量测试函数 $f$ 有

$$
\left\langle X_a e^{i\Phi_a(f)}\right\rangle
=\left\langle e^{i\Phi_a(f)}
    \left[i\Phi_a(K_a f)+R_a(f)\right]\right\rangle,
\qquad \|R_a(f)\|_\infty\le C_f\sqrt a.
\tag{2}
$$

$X_a$ 的定义与 $f$ 无关，$R_a(f)$ 是配对中可用的余项，无逐样本等式 $X_a=i\Phi_a(K_a f)+R_a(f)$。只用单点公式时，若 $a^{-3}c_a^2\to0$ 则仍得 $o(1)$。增加有限多个辅助点，(2) 中的 $\sqrt a$ 可换为任意预定的 $a^p$，比较的主项仍是离散 $K_a$。固定 $p$ 后格步半径与 $a$ 无关。

常见方差归一化满足这里的粗条件。若 $c_a^2\operatorname{Var}(\sum_{x\in B_a}s_x^1)=1$ 且 $B_a$ 有 $\asymp a^{-3}$ 个点，零场同一分量的二点函数非负，自身方差 $1/N$，故 $c_a\le\sqrt{N/|B_a|}$。非负性可将各边 $e^{\beta s_x\cdot s_y}$ 按分量逐项展开，均匀测度中仅各坐标偶次幂项存活，且系数非负。

## 单点分数

令 $E_x$ 为给定 $x$ 外所有自旋后的条件期望，条件密度为

$$
p_x(u)=\frac{e^{h_x\cdot u}}{Z(h_x)},\qquad
h_x=\beta\sum_{y\sim x}s_y,\qquad Z(h)=\int e^{h\cdot u}d\nu(u).
$$

$|h_x|\le6\beta$ 给出 $e^{-12\beta}\le p_x\le e^{12\beta}$。设

$$
X_x^{(1)}=\frac{N}{p_x(s_x)}s_x\cdot E_x V_x.
\tag{3}
$$

由 $\nu$ 的中心对称性及 $\int u_i u_j d\nu=\delta_{ij}/N$，

$$
E_xX_x^{(1)}=0,\qquad E_x(X_x^{(1)}s_x)=E_xV_x,\qquad
E_x(X_x^{(1)}s_x\otimes s_x)=0.
$$

这包含 $N=1$ 的二值自旋。若一个单项式在 $x$ 至多含一个自旋分量，乘以这个分数再取期望，就精确得到该处自旋替换为 $V_x$ 的结果。

为处理重合点，令 $t_x$ 为小复向量，点积按双线性延拓，$F_t=\exp(\sum_y t_y\cdot s_y)$。在 $|t_x|$ 充分小时，$|E_xe^{t_x\cdot s_x}|\ge1/2$。把

$$
r_x(t_x)=
\frac{E_x\!\left[e^{t_x\cdot s_x}\big(
 X_x^{(1)}-t_x\cdot V_x+(t_x\cdot V_x)(t_x\cdot s_x)\big)\right]}
{E_xe^{t_x\cdot s_x}}
$$

作条件积分即可知，在与 $F_t$ 配对的期望中，可以作替换

$$
X_x^{(1)}
\rightsquigarrow t_x\cdot V_x-(t_x\cdot V_x)(t_x\cdot s_x)+r_x(t_x),
\qquad |r_x(t_x)|\le C |t_x|^3/a.
\tag{4}
$$

利用上列三条条件矩等式，分子中零、一、二阶项全部相消，就得到余项界。替换也可乘任何不含 $s_x$ 的因子。

取 $t_x=i c_a f(x)$。单点公式中的二次误差虽含 $1/a$，对 (1) 却有额外相消。记 $M_j(x)=\eta_j(x)f(x)f(x)^\top$。按边配对及 $M_j=M_j^\top$，

$$
\sum_x s_x^\top M_j(x)D^a_js_x=
\frac1{2a}\sum_x s_x^\top
     \big[M_j(x)-M_j(x+a e_j)\big]s_{x+a e_j}.
\tag{5}
$$

因此只用 (3) 就得到 $\|R_a(f)\|_\infty\le C_f(a^{-3}c_a^2+a^{-4}c_a^3)$。这种全矩阵相消由本单元 Ising III 路线提出，省去了额外的二阶球谐分数。

## 两点修正

以下方法甚至不要求 (5)。允许 $V_x$ 是任意只依赖 $x$ 及最近邻、$|V_x|\le C/a$ 的向量值函数。取

$$
y_\pm=x\pm2ae_1,\qquad z_\pm=x\pm4ae_1,
\qquad
Y_x(y,z)=\frac{N^2}{p_{yz}(s_y,s_z)}
              (s_y\cdot V_x)(s_z\cdot s_x).
$$

$p_{yz}$ 是给定其余自旋后相对 $d\nu(s_y)d\nu(s_z)$ 的联合条件密度。本例 $y,z$ 不相邻，故为两个单点密度的乘积。设

$$
X_x=X_x^{(1)}+\frac12\big[Y_x(y_+,z_+)+Y_x(y_-,z_-)\big].
\tag{6}
$$

给定 $\{y,z\}$ 外的自旋，$V_x,s_x$ 固定。$Y$ 乘条件密度后，均匀独立积分的常数项和一次项为零，二次首项为 $(t_y\cdot V_x)(t_z\cdot s_x)$。除以 $E_{yz}e^{t_y\cdot s_y+t_z\cdot s_z}$，得到

$$
Y_x(y,z)\rightsquigarrow (t_y\cdot V_x)(t_z\cdot s_x)
  +O((|t_y|+|t_z|)^3/a).
$$

取两种方向平均时，光滑函数的对称插值给出

$$
\frac12\sum_{\pm}f(y_\pm)\otimes f(z_\pm)
       = f(x)\otimes f(x)+O_f(a^2).
$$

所以 (4) 的二次项逐点消去到 $O_f(c_a^2 a)$，总余项 $O_f(a^{-2}c_a^2+a^{-4}c_a^3)=O_f(\sqrt a)$。支撑至多五格步。若重视格点立方群协变，可再对三个坐标方向平均。上述积分均在有限集合内，取极限到任何满足相同局部条件分布的 Gibbs 态都保持等式。

## 任意阶修正

这里给出可重复的构造，说明由局部约束产生的接触误差不会限制离散近似阶数。固定整数 $L\ge2,K\ge2$。对每个 $x$ 从 (4) 开始，将线性替换后的误差写为局部解析函数 $R(t_B)$，其中 $B$ 是 $x$ 周围固定格步集合，包含其系数所依赖的所有自旋。误差从二阶起，在一个与 $a$ 无关的局部复多圆盘内绝对值至多 $C/a$。以下逐阶消去次数 $k=2,\ldots,K$ 的齐次项，只保留插值余项。

对这一阶的一个单项式

$$
b(s_B)\prod_{j=1}^k t_{u_j}^{i_j},\qquad u_j\in B,
$$

在 $B$ 外为每个因子选择 $L$ 个格点 $y_{j,\ell}=u_j+n_{j,\ell}ae_1$。取不同的固定正整数位移，使所有这些点互不相同且不在 $B$ 内。用一元 Lagrange 插值在零处的权重 $w_{j,\ell}$，可使

$$
\sum_{\ell=1}^L w_{j,\ell} f(y_{j,\ell})=f(u_j)+O_f(a^L).
$$

对于每一组选择 $y_j=y_{j,\ell_j}$，记 $Y=\{y_1,\ldots,y_k\}$。向格点分数加上

$$
-b(s_B)\left(\prod_j w_{j,\ell_j}\right)
\frac{N^k}{p_Y(s_Y)}\prod_{j=1}^k s_{y_j}^{i_j}
\tag{7}
$$

并对所有选择求和。$p_Y$ 是相对 $\nu^{\otimes Y}$ 的联合条件密度，$p_Y\ge e^{-12\beta |Y|}$。与 $F_t$ 配对时，给定 $Y$ 外自旋，(7) 中密度分母消掉条件权重，每个均匀积分都至少取一次 $t_{y_j}$ 才非零。其首项恰为 $-b(s_B)\prod_j w_{j,\ell_j} t_{y_j}^{i_j}$，其余项从 $k+1$ 次开始。联合指数平均分母的常数项为一，且在较小但与 $a$ 无关的复多圆盘内不为零。这证明所有高次余项仍为局部解析函数，界为 $C_{K,L}/a$。将 $Y$ 和其邻点加入新的 $B$，继续下一阶。每阶只有有限个单项式和插值点，故最终半径只依赖 $K,L$ 及初始格步范围。

所有保留的 $k$ 阶插值差在 $t=i c_a f$ 上为 $O_f(c_a^k a^L/a)$。剩余泰勒尾为 $O_f(c_a^{K+1}/a)$，因此

$$
\|R_a(f)\|_\infty\le
C_{f,K,L}a^{-4}\big(c_a^2a^L+c_a^{K+1}\big).
\tag{8}
$$

选 $L-1\ge p$、$3(K+1)/2-4\ge p$ 即得任意预定误差。若需提高 $K_a\to K$ 的阶数，可在 (1) 用固定更高阶反对称差分，扩大初始 $B$。高阶修正只控制这里的接触替换误差，不估计自旋模型本身趋向标度极限的速度。

## 多个插入和矩极限

固定 $m$ 组 $(\eta_r,\omega_r)$，其支撑互有正距离。$a$ 小时全部局部修正的邻域互不相交。对每一组求和前，(4)、(6)、(7) 的替换可乘其他组的任一因子，因为所积分的自旋与那些因子的依赖集合不交。逐组替换得

$$
\left\langle e^{i\Phi_a(f)}\prod_{r=1}^m X_{a,r}\right\rangle
 =\left\langle e^{i\Phi_a(f)}
  \prod_{r=1}^m\big[i\Phi_a(K_{a,r}f)+R_{a,r}(f)\big]\right\rangle.
\tag{9}
$$

若沿某列各阶自旋矩作为分布收敛，则 (9) 的所有有限阶自旋矩版本收敛到相应的 Ward 接触公式。具体地，将 $f$ 换成 $\sum_i u_i f_i$，在 $u=0$ 取多重导数。余项对有界复 $u$ 满足同样的界，逐系数由 Cauchy 估计控制。剩余特征函数和主项的导数只给出有限个自旋多项式，绝对矩一致有界由更高偶数矩和 Hölder 不等式得到。因而含余项的项趋零，无需假定一致指数矩。单插入给出

$$
\lim_a\left\langle X_a\prod_i\Phi_a(f_i)\right\rangle
=\sum_i S_n(f_1,\ldots,K f_i,\ldots,f_n).
\tag{10}
$$

多插入给出每个 $r$ 作用于不同测试因子的求和，因为各 $K_r$ 支撑分离。重合的多个 $X$ 之间可能需要额外接触反项，(9) 不涉及该情形。

## 与内部流的区分

取 $A_x$ 为反对称的 $N\times N$ 矩阵，$s_x\mapsto e^{tA_x}s_x$。均匀参考测度不变，微分得

$$
\langle \delta_A F\rangle
=\beta\left\langle F\sum_{\{x,y\}}s_x\cdot(A_x-A_y)s_y\right\rangle.
\tag{11}
$$

对 $A_x=\alpha_x A$，边上出现反对称内部流 $J^A_{xy}=\beta s_x\cdot A s_y$，乘以 $\alpha_x-\alpha_y$。$N=2$ 时取 $A$ 为逆时针直角旋转，此流是 $\beta\sin(\theta_x-\theta_y)$。$N=1$ 时 (11) 只有零生成元，但 (2)–(10) 完整成立。

关键差别在于 (11) 已经写成局部边流乘格点梯度；(10) 只构造右侧接触项的局部实现。若要称为对称无迹应力张量，还需把左侧写成统一张量对 $\frac12(\partial_i\eta_j+\partial_j\eta_i)-\delta_{ij}\operatorname{div}\eta/3$ 的配对，实现任意张量测试的局部化，并控制分离的应力混合矩与二点系数。取 $\omega$ 可自由改变 (10) 的参数这一事实本身说明，单靠接触公式无法决定 $\Delta$。
