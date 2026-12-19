# 放开一个端角与 Schur 补的定量比较

以下对任意有限铁磁 XY 图成立。沿用[端点相位](phase.md)的记号，给定一组端点 $B\cup\{o\}$，全对齐时的端荷协方差写作

$$
 L=\begin{pmatrix}L_{BB}&-b\\-b^{\mathsf T}&S\end{pmatrix},\qquad
 b\ge0,\qquad \sum_{i\in B} b_i=S .
$$

将 $o$ 的角改为自由积分，所得端荷协方差记为 $L'$。这是把端荷向量 $Q$ 条件于 $Q_o=0$ 后在 $B$ 上的协方差。设 $S>0$，写

$$
 \widehat L=L_{BB}-bb^{\mathsf T}/S,\qquad
 D_b=\operatorname{diag}(b)-bb^{\mathsf T}/S .
$$

**定理。** 有绝对常数 $C$，不依赖端点数、图和耦合，使

$$
 \boxed{\qquad
 0\preceq\widehat L-L'\preceq \frac{C}{1+S}D_b .
 \qquad}                                                        \tag{1}
$$

若除 $o$ 之外只有两个端点，写 $b=(P,Q)$，$c=-L_{12}$，$c'=-L'_{12}$，则

$$
 c+\frac{PQ}{P+Q}\left(1-\frac C{1+P+Q}\right)
 \le c'\le c+\frac{PQ}{P+Q}.
                                                                    \tag{2}
$$

这对将两组端点分别锁成一个共同角同样适用。这里 $o$ 可以是由一整个截面锁成的单一标签。放开这个共同角仍使截面内全部自旋同向，不能等同于把截面内各角分别放开。

## 上侧比较

$L'\preceq\widehat L$ 是[相位曲率的 Rayleigh 单调性](../lee/phase/rayleigh.md)的结果。把 $o$ 当内点，附加一条到新端点的边，逐步将这条边从零加强到无穷。在无穷极限，$o$ 的角等于该端点的角；固定其它角后，归一化角积分及其余端角导数收敛，因为该边核除以 $I_0$ 后逼近单位点质量。对新端点角速度取极小值得到 Schur 补。

还有 $L'\succeq L_{BB}-\operatorname{diag}(b)$。确实，对任意两个剩余端点 $i,j$，导纳 $-L_{ij}$ 来自直接键和两组端场在横向核下的配对。把 $o$ 作为内点并加角零正场，场从零到无穷时这个横向核[逐项不增](../lee/response.md)。故放开 $o$ 使每一对剩余端点间的导纳不减。合用得

$$
 0\preceq\widehat L-L'\preceq D_b .                              \tag{3}
$$

因而只须处理 $S$ 足够大的情形。

## 一个独立 Bernoulli 条件化估计

设 $\eta_j$ 独立、$\Pr(\eta_j=1)=p_j$，$v_j=p_j(1-p_j)$，$T=\sum_j\eta_j$，$r=\mathbb E T$ 为整数，$S=\sum_jv_j$ 足够大。用下标 $0$ 表示条件于 $T=r$。以下所有常数均为绝对常数。对 $j\ne k$，

$$
 \begin{aligned}
 |\Pr_0(\eta_j=0)-(1-p_j)| &\le C v_j/S,\\
 |\Pr_0(\eta_j=\eta_k=0)-(1-p_j)(1-p_k)|
 &\le C(1-p_j)(1-p_k)(p_j+p_k)/S,\\
 -\operatorname{Cov}_0(\eta_j,\eta_k)&=
 \frac{v_jv_k}{S}\bigl(1+O(S^{-1})\bigr).
 \end{aligned}                                                    \tag{4}
$$

特别地，对任何实数 $a_j$，

$$
 \operatorname{Var}_0\sum_j a_j\eta_j
 \ge (1-C/S)\min_\lambda\sum_j v_j(a_j-\lambda)^2 .             \tag{5}
$$

这是因为条件协方差矩阵各行和为零，故二次型可按 $(a_j-a_k)^2$ 求和。

**证明 (4)。** 令 $U$ 是从 $T$ 去掉零、一或两项的和，$V=\operatorname{Var}U=S+O(1)$，$u_l=\Pr(U=l)$。对 $|l-\mathbb E U|\le4$，

$$
 \begin{aligned}
 u_l&=(2\pi V)^{-1/2}(1+O(V^{-1})),\\
 |u_l-u_{l-1}|&=O(V^{-3/2}),\\
 2u_l-u_{l-1}-u_{l+1}&=(2\pi V)^{-1/2} V^{-1}(1+O(V^{-1})).
 \end{aligned}                                                     \tag{6}
$$

为核实一致性，中心化特征函数 $\varphi(t)$ 在 $[-\pi,\pi]$ 上满足
$|\varphi(t)|\le\exp[-2V\sin^2(t/2)]$。当 $|t|\le V^{-2/5}$，

$$
 \log\varphi(t)=-Vt^2/2+\mathrm i a t^3+O(Vt^4),\qquad |a|\le C V.
$$

逐 Bernoulli 项展开即可，因 $\log(1-p+p e^{\mathrm i t})$ 的二到四阶导数在 $|t|\le1/2$ 上均由 $C p(1-p)$ 控制。乘 $e^{-\mathrm i t(l-\mathbb E U)}$ 后，实部与 $e^{-Vt^2/2}$ 的差至多为该高斯乘 $C(t^2+Vt^4+V^2t^6)$，虚部由该高斯乘 $C(|t|+V|t|^3)$ 控制。代入 Fourier 反演，对一阶差分另乘 $1-e^{\mathrm i t}$、二阶差分另乘 $2-2\cos t$；截断外的积分指数小。高斯积分给出 (6)。

对一项或两项，条件全为零的概率等于无条件全零概率乘 $u_r/\Pr(T=r)$。按去掉的项取值分解分母，利用一阶差分，得到 (4) 前两行。对末行去掉 $j,k$，直接展开二元表得到

$$
 -\operatorname{Cov}_0(\eta_j,\eta_k)
 =v_jv_k\,\frac{u_{r-1}^2-u_r u_{r-2}}{\Pr(T=r)^2}.
$$

分子等于 $u_{r-1}(2u_{r-1}-u_r-u_{r-2})-(u_r-u_{r-1})(u_{r-2}-u_{r-1})$，故 (6) 给 (4)。

## 三元表示与一阶读数

先用[端角稳定多项式](phase.md#应用到端点净荷)的有限逼近。清去单项式分母后的归一化齐次多项式记为 $p$，其随机指数向量记为 $N$。有 $N-\mathbb E N\overset{d}=-(N-\mathbb E N)$，均值各坐标为整数，因为每条边的两个方向用了相同的逼近。暂以同一符号 $L,b,S$ 表示这个分布的协方差数据。固定非零实方向 $u\in\mathbb R^B$，以 $u_o=0$ 补齐。令
$$
 U=\sum_i u_iN_i,\qquad U_2=\sum_i u_i^2 N_i,\qquad T=N_o.
$$

对 $p(t\mathbf1+s e_o+w u)$ 应用[Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，得

$$
 p(\mathbf1+(z-1)e_o+w u)=\det(I+(z-1)D+wA).
$$

$D,A$ 实对称，可取 $D=\operatorname{diag}(p_j)$。由于非负坐标向量在正正交象限的闭包，在线性表示中对应半正定矩阵。具体说，在三个方向张成的切片内，从 $\mathbf1$ 到各坐标严格为正的向量沿线段移动，行列式始终为正，故矩阵保持正定，再取边界极限。因此

$$
 0\preceq D\preceq I,\qquad
 -\|u\|_\infty(I-D)\preceq A\preceq\|u\|_\infty(I-D).
$$

令 $B_*=(I-D)^{-1/2}A(I-D)^{-1/2}$，逆根只在像空间取，核上置零。于是 $A=(I-D)^{1/2}B_*(I-D)^{1/2}$。取上节参数 $p_j$ 的独立 Bernoulli 变量，记 $C_\eta=\{j:\eta_j=0\}$，$B_\eta$ 为 $B_*$ 在这个集合上的主子矩阵。按行选择来自 $zD$ 或其余矩阵，得

$$
 p(\mathbf1+(z-1)e_o+w u)=
 \mathbb E_\eta\left[z^{\sum\eta_j}\det(I+w B_\eta)\right].
                                                                    \tag{7}
$$

尤其 $T$ 与 $\sum\eta_j$ 同分布。对 $w$ 求一阶导数，$U$ 的条件均值和 $\operatorname{Tr} B_\eta$ 的条件均值在给定相应总数时相同。

写 $a_j=(B_*)_{jj}$。可以在 $D$ 的每个等特征值子空间中选正交基，使 $a_j$ 在该组内都相等。取一个 Rayleigh 商等于组平均的单位向量，再在正交补归纳即得。此时有
$$
 \sum_j v_j a_j^2\le\sum_{i\in B} b_i u_i^2.                     \tag{8}
$$
证明如下。以 $w=0$ 处的一阶对数导数写出
$$
 \frac{\partial_w p}{p}
 =\sum_{j:p_j<1}\frac{(1-p_j)a_j}{1-p_j+p_j z}.
$$
不同 $p_j<1$ 的分式线性无关，其中允许 $p_j=0$ 的常数项。故每个组的平均 $a_j$ 是 $u$ 的线性泛函，不受行列式表示选择影响。它对 $u\ge0$ 非负，因为可以对该方向单独取上述表示，此时 $A\succeq0$。对 $u=\mathbf1_B$ 该泛函取一，直接用 $A=I-D$ 即得。因此 $a_j(u)^2\le a_j(u^2)$，平方在 $u$ 上逐项取。又由 (7) 或上式对 $z$ 微分，
$\sum_j v_j a_j(u^2)=-\operatorname{Cov}(T,U_2)=\sum_i b_i u_i^2$。这证明 (8)。

## 二阶读数和第三累积量的消去

对 (7) 求二阶导数。左侧读出 $U^2-U_2$，右侧读出 $(\operatorname{Tr} B_\eta)^2-\operatorname{Tr} B_\eta^2$，可不条件化也可取 $z^r$ 系数后条件化。于是
$$
 \operatorname{Var}_0 U
 =\mathbb E_0 U_2-\mathbb E_0\operatorname{Tr}B_\eta^2
      +\operatorname{Var}_0\operatorname{Tr}B_\eta .              \tag{9}
$$
去掉下标 $0$ 同样成立。中心反号对称使 $\mathbb E_0 U_2=\mathbb E U_2$。由 $\operatorname{Tr}B_\eta=\sum_j(1-\eta_j)a_j$，(5)、(8) 给
$$
 \operatorname{Var}_0\operatorname{Tr}B_\eta
 \ge \operatorname{Var}\operatorname{Tr}B_\eta
   -\frac{\operatorname{Cov}(T,U)^2}{S}
   -\frac C S\sum_i b_i u_i^2 .                                 \tag{10}
$$

对平方迹，(4) 分别作用于对角和非对角，得

$$
 \left|\mathbb E_0\operatorname{Tr} B_\eta^2-
       \mathbb E\operatorname{Tr} B_\eta^2\right|
 \le\frac C S\left[\sum_j v_j a_j^2+
       \sum_{j,k} v_j(1-p_k)(B_*)_{jk}^2\right].
                                                                    \tag{11}
$$

第二项正等于 $\operatorname{Tr}D A^2$。用中心反号对称再一次，有

$$
 0=\kappa(T,U,U)=2\operatorname{Tr}D A^2+\operatorname{Cov}(T,U_2).
                                                                    \tag{12}
$$

确实，取 $\log p(\mathbf1+(e^s-1)e_o+(e^{t u_i}-1)_{i\in B})$ 的 $\partial_s\partial_t^2$，其中 $B$ 上的向量在 $o$ 处补零。三次对数微分由行列式切片给 $2\operatorname{Tr}D A^2$，$t$ 的二次链式项为 $\operatorname{Cov}(T,U_2)$。故 (11) 的方括号至多为 $\tfrac32\sum_i b_i u_i^2$。由 (9)–(11) 及其无条件式得到
$$
 \operatorname{Var}_0 U\ge \operatorname{Var}U
 -\frac{\operatorname{Cov}(T,U)^2}S-\frac C S\sum_i b_i u_i^2 .
$$
因总次数固定，将 $u$ 在 $B$ 上改成 $u-\lambda\mathbf1_B$ 不改左侧和前两项之差。对 $\lambda$ 取极小，把最后一项中的加权平方和改成 $u^{\mathsf T}D_bu$。最后用有限逼近的一致收敛，零荷条件对应对 $o$ 的角积分，二阶导数也收敛。对于足够大的实际 $S$ 得 (1) 的右界，小 $S$ 用 (3) 补齐。

## 适用界限

本页把全图中放开一个角的误差控制为该角直接形成的 Schur 补增量的 $O(1/S)$。对由两张图在一个顶点串联的情形，(2) 在 $c=0$ 时给出大导纳下的近似串联定律。由两个相同强度 $J$ 的裸键串联即可看到误差阶的必要性，实际导纳为 $(J/2) I_1(2J)/I_0(2J)$，理想值为 $J/2$。在立方格上，逐点放开一个普通平面的自旋时单点 $S$ 仍然有界，因此不能仅用 (1) 逐个消去整层并断言总损失很小。
