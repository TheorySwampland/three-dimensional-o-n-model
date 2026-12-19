# 三、四分量球面模型的条件谐波收缩

取有限零场铁磁球面模型，$N=3,4$，$z_x=s_x^1+i s_x^2$。给定两个不交非空点集 $A,B$，令 $F(\varphi)$ 为把 $A$ 的自旋全部固定为 $e_1$，$B$ 全部固定为 $e_1\cos\varphi+e_2\sin\varphi$ 时的配分函数。直接相连的边也计入。写
$$
 F(\varphi)=\sum_{n\in\mathbb Z} c_n e^{in\varphi},\qquad
 T=-(\log F)''(0).
$$
若 $P,Q$ 分别是 $A,B$ 中的有界自旋函数，且各自在本组前两分量统一旋转 $\alpha$ 时乘 $e^{in\alpha}$，则对正整数 $n$ 有
$$
 \boxed{\quad |\langle P\bar Q\rangle|
 \le \sqrt{c_n/c_0}\,\langle |PQ|^2\rangle^{1/2}. \quad}             \tag{1}
$$
特别地，令 $f,g$ 为非负磁窗，分别支在 $A,B$，记
$$
 U=\langle z_f\bar z_g\rangle>0,\qquad
 \rho=\frac{U}{\|z_f\|_2\|z_g\|_2},\qquad
 D_n=\frac{\langle z_f^n\bar z_g^n\rangle}{n!U^n},\qquad d=1-D_2 .
$$
在 $N=3$ 时，有绝对常数 $c>0$ 使
$$
 \boxed{\qquad d\,T\ge c\frac{\rho}{1+\log(1/\rho)} .\qquad}                               \tag{2}
$$
这是[圆周单荷估计](shape.md)在 Heisenberg 模型中的版本。这里的 $T$ 是原球面图的曲率。

## 振幅的两次增加

令 $r_x=|z_x|$，$t_x=\sqrt{1-r_x^2}$。给定 $r$ 时，前两分量的角服从边耦合 $J_{xy}r_xr_y$ 的 XY 律，余分量的方向服从耦合 $J_{xy}t_xt_y$ 的 $O(N-2)$ 律，二者独立。振幅律的密度相对于独立先验正比于
$$
 Z_{\rm XY}(rJr)\,Z_{N-2}(tJt).
$$
它具有 FKG 性，见[条件方向块](../os/vector/cluster.md)。确切地说，两因子的对数对不同 $r_x,r_y$ 的混合导数都非负，因为 Ising 与 XY 的边观测均满足 Ginibre 非负相关，且 $t_x$ 对 $r_x$ 递减。对边界值可用连续性。

给定振幅，将条件圆周图上 $A$ 各角接成同一自由角、$B$ 各角接成另一个自由角，记两个自由角差的第 $n$ 个 Fourier 均值为 $h_n(r)$。由圆周增边单调性，$0\le h_n\le1$，且 $h_n$ 对 $r$ 逐点不减。记原振幅律为 $\mu$，先令 $A\cup B$ 上的 $r$ 全部取一并保留其余的条件律，记为 $\mu_1$。由 FKG 有 $\mu(h_n)\le\mu_1(h_n)$。事实上先条件于这些点的振幅都至少为 $1-\epsilon$，再由正连续密度取极限。

接着在 $\mu_1$ 下分别将 $A$ 和 $B$ 的条件圆周角接线，不固定两组角的相对值。新的振幅密度相对于 $\mu_1$ 正比于
$$
 L(r)=\frac{Z_{\rm XY,wired}(rJr)}{Z_{\rm XY}(rJr)} .
$$
这也是关于 $r$ 的递增函数。事实上，先在两组各加一棵树的强铁磁耦合。配分比关于任一原耦合的对数导数为增边后的二点减增边前的二点，非负。把每条新增边的角核除以其单边配分并让强度趋于无穷即可。$\mu_1$ 仍有 FKG 性，因此
$$
 \mu(h_n)\le\mu_1(h_n)\le\frac{\mu_1(Lh_n)}{\mu_1(L)}
 =\frac{c_n}{c_0}.                                                   \tag{3}
$$
最后一步由于各组的振幅都已等于一，余分量为零，两组接出的自由角的相对角密度恰正比于 $F(\varphi)$。

在原模型中给定 $r$ 及余分量的全部方向，按[条件整体角的估计 (2)](shape.md#每个谐波上的收缩)，条件下的 $\langle P\bar Q\rangle$ 模长至多为 $h_n(r)$ 乘 $|PQ|$ 的条件均值。积分后用 Cauchy–Schwarz，因 $0\le h_n^2\le h_n$，由 (3) 即得 (1)。

## 三分量的两种稳定多项式

以下使用[三分量平面荷的稳定逼近](../continuity/heisenberg.md#配分函数的稳定逼近)。首先，因端点固定在指定平面的大圆上，[端角稳定性](../continuity/heisenberg.md#端角与实场)给出 $F(\varphi)/F(0)$ 为有限乘积 $\prod_j(1-p_j+p_j\cos\varphi)$ 的极限，$0\le p_j\le1/2$，$\sum p_j\to T$。两组端角的齐次实稳定多项式清去公共单项式因子后，仅依赖角变量之比，其根全为实非正。同向、反向对称使非零根两两互为倒数，根 $-1$ 的重数为偶数，配成一对后即得该乘积。直接边按指数单独取极限。由[谐波的阶乘估计](shape.md#净荷的阶乘代价)，
$$
 c_n/c_0\le(2T)^n/n! .
 \tag{4}
$$

其次，取独立电荷变量 $p_i=2t f_i,\ q_i=2t g_i$，配分比为
$$
 \frac{\mathcal Z(2t f,2t g)}{\mathcal Z(0,0)}
 =\sum_{n\ge0} \frac{\langle z_f^n\bar z_g^n\rangle}{(n!)^2}t^{2n}.
$$
因稳定逼近保持总次数平衡和非负系数，每个近似都是 $t^2$ 的多项式，在 $\Re t>0$ 无零点，故 $t^2$ 的根全为负实数。窗中有零坐标时先作严格正逼近，常数项严格正。以相应近似的一次系数归一，写成 $\prod_j(1+\lambda_j x)$，则 $\lambda_j\ge0,\sum\lambda_j=1$。由[无重复抽样](spectrum.md#一条或多条前缀路径)中只使用初等对称式的估计，对每个固定 $n$ 取极限，得到
$$
 0\le d\le1,\qquad D_n\ge\prod_{k=0}^{n-1}(1-kd)
 \quad\text{当 }(n-1)d<1.                                           \tag{5}
$$
这一步没有对条件圆周模型的零点直接求平均。

在 (1) 取 $P=z_f^n,Q=z_g^n$，用[磁荷矩界](vector.md#高荷矩与截断)及 Cauchy–Schwarz 得
$$
 D_n\rho^n\le C^n\sqrt{c_n/c_0}\le C^n\frac{(2T)^{n/2}}{\sqrt{n!}} .
$$
若 $d=0$，此界与任意大的 $n$ 矛盾。否则取 $n=\lfloor1/d\rfloor$，由 (5) 得 $D_n\ge n!/n^n\ge e^{-n}$，故 $T\ge c n\rho^2$。

再利用 Hölder 改进 $\rho$ 小时的代价。对任意 $p\ge2$，在 (1) 的证明中利用 $h_n^{p/(p-1)}\le h_n$，并用单窗次高斯估计 $\|z_f\|_{2np}\le C\sqrt{np}\|z_f\|_2$，得到
$$
 D_n\rho^n\le(Cp)^n(c_n/c_0)^{1-1/p}.
$$
仍取上述 $n$，用 (4) 化为
$$
 T\ge c n\left(\frac{\rho}{C p}\right)^{p/(p-1)} .
$$
取 $p=2+\log(1/\rho)$，此时 $(\rho/(Cp))^{1/(p-1)}$ 有绝对正下界，得 (2)。

## 临界场的两个用途

* 将两个区域的磁腿支撑放在指定的环带两侧，若以整块 $Q_R$ 和 $Q_{4R}^c$ 作为 $A,B$，则 (2) 中的 $T$ 为三分量模型本身的环带量。它只涉及有限层，可传至上述固定环带的热力学极限。这里没有使用三分量模型关于所有其他边的相位曲率单调性。
* 对三分量模型，(5) 还可直接代入[任意分量的体积流压强下界](vector.md)。在该页支撑和 $\rho$ 的下界条件下，存在固定 $T_0$ 使
$$
 P_R(T_0)\ge c\min\{R,1/d\}-C .
$$
确实，$nd\le1/2$ 时 $D_n\ge e^{-n}$。对四分量，(1) 与 (3) 的振幅比较仍适用，未在这里取得两类稳定逼近。任意分量的判据也未在此证明所需的临界压强上界。
