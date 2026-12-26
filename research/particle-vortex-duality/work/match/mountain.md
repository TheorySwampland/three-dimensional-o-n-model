# 先去格距也成立的单点大荷对应

**条件定理，研究推导待复核。** 接[单点大荷两侧实验](summit.md#单点实验)。自旋侧输入仍是[真谐波的三项条件](../current/harmonic.md)，采用真实 XY 的恒源三次系数 $c_*$。规范侧取[原 GG 的任意格距与荷量联合极限](pointlaw.md)，固定 $t_N\to t$，假设其无荷连续恒源压强满足
$$
                       G(t,H)\sim c_*|H|^3\qquad(H\to0).             \tag{1}
$$
这等价于[一枚光滑圆环的检验](ring.md)。原模型上尚未给出满足 (1) 的 $t$，也未证明两模型的任意固定荷联合律相同。

## 两侧同一极限

固定互异有限点 $x_i$ 和 $n_i=n_i(k)\in\mathbb Z$，$\sum n_i=0$，$n_i/k\to b_i\ne0$。令 $L=\sqrt k$。在单位二点定标的正测度上读真流，包括接触项。

* XY 在 $\beta_\chi$ 用 $z^{n_i}/u_{|n_i|}(R)$，每个 $k$ 先按全格距去格距，在 $x_i$ 读 $X/k$，然后送 $k\to\infty$，见[多点实验](../current/many.md)。
* 规范侧每端只放一枚整数磁荷，位置为 $LT x_i+o(L)$，参考反荷对的端点为 $0,LT e_1$ 加 $o(L)$。用[同模配分比](summit.md#单点实验)及准确线积分，读
    $$
           Y(F)=\frac{1}{T L^3}J_N(F(\cdot/(TL))).
    $$
    先在每一层、每份表取任意无偏正方偶周期聚点。此后固定 $T>0$，令 $N,k\to\infty$，相对速度任意，允许先去格距。最后才送 $T\to\infty$。

写 $\Xi$ 表各自的未归一测度。用[三半次有限部分](../current/end.md#两种截断) $\mathcal E$，各点系数 $B_i=l_*|b_i|^{3/2}$，
$$
       a_*=\frac{2}{3\sqrt{3c_*}},\qquad
                l_*=\frac{a_*}{\sqrt{4\pi}} .
$$
则两侧在各自次序都有
$$
 \boxed{\begin{aligned}
  \lim L^{-3}\log\int e^{L^3v(F)}\,d\Xi(v)
                &=\Lambda(F)=\max_v\{v(F)-\mathcal E(v)\},\\
  \limsup L^{-3}\log\Xi(K)&\le-\inf_K\mathcal E,\\
  \liminf L^{-3}\log\Xi(U)&\ge-\inf_U\mathcal E .
 \end{aligned}}                                                     \tag{2}
$$
其中 $F$ 是任意实 Schwartz 一形式，$K,U$ 是强缓增分布空间的闭、开集。归一前可再乘 $e^{L^3v(F)}$，归一后好率同为 $\mathcal E(v)-v(F)+\Lambda(F)$。因极大场唯一，倾斜下各固定窗的联合矩和复矩母函数也有相同的确定极限，后者在复紧集一致。

## 连续费用再放大

固定 $T$ 时用[联合定理 (1)](pointlaw.md#取极限的次序)，第一重坐标 $y$ 的端点为 $T x_i$，密度 $V$，窗为 $F_T(y)=T^{-1}F(y/T)$。记 $\rho_T=\sum b_i\delta_{Tx_i}$。将[一般有限部分](part.md)平移一份常数，
$$
          \mathcal J_T(V)=\mathcal I_{\rho_T}(V)-\sum_i W_i(1,T).
$$
在主表减各参考表的一半时恰好抵消。先取 $F$ 紧支光滑，证
$$
       \lim_{T\to\infty}
               \max_V[V(F_T)-\mathcal J_T(V)]=\Lambda(F).           \tag{3}
$$

给定[对数势](../current/end.md#两种截断) $\psi$ 并取足够大的 $\mathcal Q$。在第一重坐标只取 $T\mathcal Q$ 内的费用，外壁自由。对任何在该盒费用有限的 $V$，有
$$
 V(F_T)-\mathcal J_{T,\mathcal Q}(V)
                 \le\mathcal K_\psi(F)+o_{T\to\infty}(1) .          \tag{4}
$$
这里的 $V$ 只要求在开盒内有规定散度。半径一的球内，纯径向以上的超额 $H_i$ 非负，且由[二次控制 (4)](part.md#非负的球壳增量)，$\int_{B_i(1)}|V|\le C(1+\sqrt{H_i})$。故源减超额至多 $O_F(1/T)$。在半径一至 $\delta T$ 的二进环按[外区证明](outlet.md#给球心留自由度)逐个支付其超额，源减超额合计至多 $C_F\delta$。确实 (1) 由共轭等价于 $A(z)\sim a_*|z|^{3/2}$，所以每个这样的环的纯径向费用有共同上界，$A$ 也全局控制三半次幂。

截平球内的 $\psi(y/T)$，余域按 Fenchel 估计，正如该页末式，上界为
$$
      \sum_i[W_i(\delta T,T)+b_i\psi_i(\delta)]
                +\int_{\Omega_\delta} T^3G(t,(F+d\psi)/T)
                             +O_F(\delta+1/T) .
$$
固定 $\delta$ 送 $T$，再令 $\delta\downarrow0$ 即 (4)。这对同一紧支、$C^1$ 有界的窗族也给出不随 $T$ 的粗上界。全空间上取 $\psi$ 的下确界得到 (3) 的上界。

反向取径向端试场 $v$，令 $V=T^{-2}v(y/T)$，在各半径 $\delta T$ 的球内恰为本点径向主部。
因此充分小的固定 $\delta$ 下，
$$
      \mathcal J_T(V)=\int_{\Omega_\delta}T^3 A(v/T^2)
                                    -\sum_i W_i(\delta T,T)
           \longrightarrow
                a_*\int_{\Omega_\delta}|v|^{3/2}
                          -\sum_i B_i\log(1/\delta)=\mathcal E(v).
$$
源读数恰为 $v(F)$。再优化试场，(3) 得证。对任一参考表，$\min\mathcal E=0$，这是[单位二点的减除](summit.md)中同一距离一的反荷对。于是规范侧 (2) 首行对紧支窗成立。

## 远窗与开集

这里要对 $T\to\infty$ 保持紧性。取原格复制胞在第一重坐标为 $T\mathcal Q$。按[复制估计 (6)](pointlaw.md#复制实验的上界)，在每个固定 $T$ 先用缩球上界，再加 $\sum_i W_i(1,T)$。在固定外壁令 $\sigma\downarrow0$，由[自由外壁的紧性证明](neck.md#外壁自由的上界)得到
$$
           \sup_V\{V(F_T)-\mathcal J_{T,\mathcal Q}(V)\}
$$
这个上界。具体只需在该证明 (7) 的极限场上保留盒内散度，用内紧集穷尽开盒，再由非负性放大到整个开盒的积分。故可以先在固定 $T$ 消除 (3) 所用的单点常数，真实参考对按[原表下界](pointlaw.md#原实验的下界)处理。
再用 (4) 及参考对的 $\min\mathcal J_T\to0$，得到[远窗所需的单胞上界](../failure/tail.md#单胞输入)，允许取不同固定边长和共同紧支的 $C^2$ 相对紧窗族。无荷胞只须 (1) 和真空开盒上界。由此有强指数紧性及 (2) 首行对所有 Schwartz 窗的延拓。主表的有限窗开集可直接用前节的 $V=T^{-2}v(y/T)$ 及[固定 $T$ 的开集下界](pointlaw.md#去除辅助量)，再逼近有限费用场。由[强拓扑传递](../failure/tail.md#从有限坐标到好率)，得全部 (2) 和倾斜的各项结论。XY 侧由[球面版](../current/many.md#结论)限制到有限图，如[原次序的证明](summit.md#对应)。

这里两个极限层次仍须区分。固定 $T$ 的单点定标已容许先去格距或任意联动。最后的 $T$ 极限只使用连续 $A$ 在小密度处的渐近，未给 $T$ 随 $k,N$ 任意增长的统一性。
