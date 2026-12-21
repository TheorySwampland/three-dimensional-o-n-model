# 弱场开链的终点、长度与沿途占用

三维最近邻单位球面铁磁，固定有限整数 $N\ge2$ 及有序点 $\beta>0$。纵轴取 $X$，正交补写成向量 $Y\in\mathbb R^{N-1}$。记 $\nu$ 是磁化沿 $X$ 的零场纯态，$m=\nu(X_0)>0$，$\rho$ 是[刚度](../../continuity/stiffness.md)，$e_1$ 是第一条格轴的单位向量。置
$$
 c=3\beta\nu(Y_0^1Y_{e_1}^1),\qquad
 d=3\beta\,\nu(X_0X_{e_1}-Y_0^1Y_{e_1}^1),\qquad
 \alpha=\frac m{2d},\qquad D=\frac{\rho}{2d}.
$$
于是 $\alpha\ge1/(6\beta m)$，$D\ge1/6$。事实上 $0<(N+2)m^4\le2d\le6\beta m^2$ 由[配对计数](../../phase-diagram/loop.md)式 (2) 得到，$\rho\ge\beta m^2$ 用横向红外界。该计数写给 $N\ge3$，其中在 $N=2$ 需要的单点二次谐波下界直接用[整数电荷式 (2)](../../embedding/charge-axis.md)，纵横比较用[圆周式 (1)](../../ising-ii/signed.md)，余下的染色、红外及经验态论证只用两个分量。

下文为研究推导，尚待复核。与[链长指数律](../../phase-diagram/recolor.md)和[终点位移律](../../continuity/warm.md)相比，结论确定二者的联合律，并且保留整条链的占用测度。这里先在每个正场取无限体积。[热响应](confinement.md)给出对有序分支右端的应用。

## 定理

在偶环面施加齐次场 $h X$，按[正场配对图](../../phase-diagram/infinite.md#一加场再撤场)取样。按全图场腿数 $J$ 乘权归一化，均匀选一枚场腿，由此定向该腿所在开链并把起点平移至零。记所得律为 $\Pr^\circ$，开链的格点序列为 $x_0=0,\ldots,x_\ell$，在环面上沿步子提升到 $\mathbb Z^3$，可有重访。置 $R=h^{-1/2}$，
$$
 T_R=h\ell,\qquad Z_R=x_\ell/R,\qquad
 \mathcal L_R=h\sum_{i=1}^\ell\delta_{(x_{i-1}+x_i)/(2R)} .
$$
在每个 $h>0$ 先送环面边长到无穷，再取 $h\downarrow0$，有
$$
 \boxed{\qquad
 (T_R,Z_R,\mathcal L_R)\ \Longrightarrow\
 \left(T,B_T,\int_0^T\delta_{B_u}\,du\right).
 \qquad}                                                            \tag{1}
$$
$T$ 是率 $\alpha$ 的指数变量，$B$ 是与它独立、从零开始、生成元为 $D\Delta$ 的三维布朗运动。有限测度用弱收敛拓扑，含总质量。允许将任意有界连续测试乘上 $T_R$ 的固定非负整数次幂。

还可以在链上按缩放时间取至多 $N-2$ 个有序标记。具体地，令 $X_R(u)=x_{\lfloor u/h\rfloor}/R$ 于 $0\le u<T_R$。若 $1\le j\le N-2$，对任意有界连续函数 $H$，
$$
 \boxed{\quad
 \begin{aligned}
 &\mathbb E^\circ\int_{0<u_1<\cdots<u_j<T_R}
 H(T_R,Z_R,\mathbf u,X_R(u_1),\ldots,X_R(u_j))\,d\mathbf u\\
 &\hspace{10mm}\longrightarrow
 \mathbb E\int_{0<u_1<\cdots<u_j<T}
 H(T,B_T,\mathbf u,B_{u_1},\ldots,B_{u_j})\,d\mathbf u .
 \end{aligned}\quad}                                                \tag{2}
$$
即在按 $T_R^j$ 乘权后有 $j$ 个独立均匀时间排序所得的结论。这里没有逐个固定时刻的收敛，也没有宣称整条有序路径在连续路径空间的紧性。

## 横向削键的局部压强

以 $S$ 表示光滑紧支、实对称半正定的 $(N-1)\times(N-1)$ 矩阵场，$f$ 为同维实向量光滑紧支测试。对格边 $b=xy$、中点 $b^*=(x+y)/2$，只在横向把恒等耦合矩阵换成
$$
 U_b=\exp(-h S(b^*/R)).
$$
还在场中加 $h t f(x/R)\cdot Y_x$。取相对未改动的正场配分比，记其对数除以 $R$ 为 $P_R(S,t f)$。这里按固定 $R$ 的有限改动先取体积极限，等于对[齐次正场态](../../continuity/face.md)作局部倾斜。记
$$
 A_0=1-(\rho/m)\Delta,\qquad A_S=A_0+\frac{2d}m S.
$$
将证对小复数 $t$，
$$
 P_R(S,t f)=-c\int\operatorname{tr}S+
       \frac{m t^2}{2}(f,A_S^{-1} f)+o_R(1)+O(|t|^4).              \tag{3}
$$
内积为实 $L^2$ 配对，$o_R(1)$ 在一个固定小圆盘内一致。以下分清纯态分类给出的上界与试验律给出的下界。

按[锥管定理](../../continuity/cone-source.md)式 (1)，因 $\|U_b\|_{\rm op}\le1$，在 $|\operatorname{Im}t|\|f\|_\infty<1$ 内配分无零点。有限体积对数分支在 $t=0$ 取实值。在复紧集上实部有一致上界，因受影响的边和点数是 $O(R^3)$ 且逐项改动是 $O(h)$，$hR^3=R$。在零处有同样的一致下界。圆盘实部估计和解析延拓给对数的局部一致界，传到无限体积可先用实轴值。横向同时反号给偶性，因而只须在实轴定出常数与二次系数。$S=0$ 的情形由[齐次场横向极限](../../continuity/crossover.md)直接成立，二次导数就是 $R^{-5}$ 乘两个加权磁窗和的协方差。

记 $y=A_S^{-1}f,\ g=f-(2d/m)S y=A_0 y$。$g$ 光滑紧支，由 $A_0^{-1}$ 的两阶 Sobolev 增益迭代即可。对于小实数 $t$，比较 $P_R(S,t f)$ 与 $P_R(0,t g)$。二者之差夹在相应指数差除以 $R$ 在后者和前者两份倾斜律中的期望之间。忽略一致的 $O(h+1/R)$，所评估的量为
$$
 R^{-3}\sum_x\left[
      t(f-g)(x/R)\cdot Y_x
       -\beta\sum_{a=1}^3 Y_x^{\mathsf T}S(x/R)Y_{x+e_a}\right].      \tag{4}
$$

取包含支撑的固定物理盒，盒内均匀抽一个格点作根。保留根的物理位置和根处平移后的整格自旋。因作用在每个固定窗口一致趋向原模型，任一联合聚点在给定位置后几乎处处为平移不变零场 Gibbs 态。平移不变性只需同时对物理位置乘连续测试，移动固定格距改变测试趋零，边界位置比例趋零。由[球面分类](../../continuity/sphere.md)，此态是纯态 $\nu_e$ 的混合，$e$ 是单位向量，记其横向投影为 $v$。因 $\nu_e$ 为 $\nu$ 的整体旋转，(4) 的极限是对位置积分、对给定位置的方向律平均
$$
      -c\operatorname{tr}S+2dt\,y^{\mathsf T}S v-d\,v^{\mathsf T}S v
   = -c\operatorname{tr}S+d t^2 y^{\mathsf T} S y
                    -d(v-t y)^{\mathsf T}S(v-t y).                  \tag{5}
$$
取前一份律，丢掉末项给上界。

取后一份律，场为 $h(X+t g\cdot Y)$，各向同性键未动。[非齐次弱场式 (4)](../../continuity/weak-profile.md#二紧支扰动后仍取最大长度)给均值向量剖面在局部强 $L^2$ 中相对紧，任一极限长度为 $m$。故对上述联合聚点，给定位置的方向律集中于单个 $e$，横向均值极限恰为 $m v$。进一步，
$$
               \|v-t y\|_{L^2(\operatorname{supp}S)}\le C t^2 .
$$
确实同文式 (2) 给横向均值 $O(|t|)$ 的逐点界，式 (3) 在固定盒上与任意一致有界格点表配对，给横向均值相对于一次项的 $L^1$ 余项 $O(|t|^3)$，这里用同时反号的奇性。一次项是 $t h K_h g$，$K_h$ 为齐次场单横向核，由同文式 (8) 取 $s=0$ 逐坐标得局部强极限 $tm A_0^{-1}g=tm y$。用 $L^\infty$ 与 $L^1$ 两界便得所称二范数估计。这里用到的是未削键的试验律，引用的式 (2)–(4) 允许任意有界紧支向量扰动。

这样下界的末项至多损失 $O(t^4)$。把 $P_R(0,tg)$ 的二次系数加回，用
$$
       \tfrac m2(g,y)+d(y,S y)=\tfrac m2(f,y)
$$
得到实轴所需上、下界。在 $t=0$ 先得常数项收敛，再除以实 $t^2$ 先取 $R$ 的极限上下界、后令 $t\to0$，由一致四次余项得二次系数收敛。这证明 (3)。

## 未改权的开链

以下只取 $S$ 的非对角元非正。此时每个 $U_b$ 逐项非负，且
$(U_b)_{ii}\ge e^{-h S_{ii}(b^*/R)}$，可将 $-S$ 加足够大的标量阵后展开指数。对定向路径 $\gamma$ 置 $U(\gamma)$ 为依次从左到右乘上的 $U_b$。闭环任选起点及方向，开链反向使乘积转置。

在有限图，未动的正场图期望满足
$$
 e^{R P_R(S,t f)}
    =\mathbb E\prod_{L\ {\rm closed}}\frac{1+\operatorname{tr}U(L)}N
               \prod_{P\ {\rm open}}(1+t^2 F_P),
 \quad F_P=f(x_{\rm start}/R)^{\mathsf T} U(P) f(x_{\rm end}/R).     \tag{6}
$$
此处 $P_R$ 暂读有限图值。每个配对传递同一坐标，沿途缩并给转移矩阵，外腿用双线性乘积，故虚 $t$ 也有此式。$|F_P|\le\|f\|_\infty^2$。闭环只保留全程同坐标的项，再用算术几何均值，有
$$
       \log[(1+\operatorname{tr}U(L))/N]\ge
         -\frac hN\sum_{b\in L}\operatorname{tr}S(b^*/R).
$$
对右侧取图期望，每条格边的闭环副本期望为 $N\beta\langle Y_x^1Y_y^1\rangle$，因为任取一个横色都只能给闭环，均匀染色后即得。故全部闭环下界的期望除以 $R$ 在两次极限后趋于 $-c\int\operatorname{tr}S$。另一方面，$\mathbb E\sum_P F_P^2\le C_f R$，只需计支撑内场腿，同点腿数期望为 $h\langle X_x\rangle\le h$。

对小实数及纯虚数 $t$，所有因子严格正，按 Jensen 把对数移入期望，用 $\log(1+t^2 F_P)\ge t^2 F_P-C t^4 F_P^2$。与 (3) 比较，再送 $|t|\to0$，两种符号恰好给出
$$
            \lim\frac2R\mathbb E\sum_P F_P=m(f,A_S^{-1} f).         \tag{7}
$$
这里无需控制闭环因子在两种图律之间的密度比。所有含路径的极限先送环面边长趋于无穷。在固定 $h>0$，从一枚场腿出发的链有尾界
$$
                 \Pr^\circ(\ell\ge k)\le(6\beta/(6\beta+h))^k       \tag{8}
$$
由[逐步终止式 (9)](../../phase-diagram/recolor.md#四条件于已走路径的尾界)，用到的球面升维和非负场展开对 $N=2$ 也成立。每一固定长度路径的权由[删链式 (7)](../../phase-diagram/slice.md#三同一批长度的磁化响应)给出，其中有限升维的配分比是固定局部量，先把更换先验的点积分即可。故体极限存在，提升位移与周期代表的差也可用 (8) 截断。

极化 (7) 并按两种方向求和，再用 $R^3 h=R$ 和单点期望腿数趋于 $h M(h)$（固定 $h$，$M(h)$ 为齐次磁化），可得任意两个测试 $f,g$ 的公式
$$
 \lim_{R\to\infty}R^{-3}\sum_z
 \mathbb E^\circ\left[f(z/R)^{\mathsf T} U(z+\gamma)\,
                                  g(z/R+Z_R)\right]=(f,A_S^{-1}g).  \tag{9}
$$
$\gamma$ 是由零出发的原链。这里已除去 $M(h)\to m$，并且 $U(z+\gamma)$ 在平移后的实际边中点采样。

## 沿途占用

由于 $A_S=\alpha^{-1}(\alpha-D\Delta+S)$，(9) 右侧为
$$
 \int_{\mathbb R^3} f(x)^{\mathsf T}\,
       \mathbb E\left[U_B(x,T) g(x+B_T)\right]dx,\qquad
 U_B'(x,u)=-U_B(x,u)S(x+B_u),\quad U_B(x,0)=I.                      \tag{10}
$$
可直接在时间 $u$ 用等长小段，在每段起点乘 $e^{-\delta S}$ 并接布朗热核。条件期望给算子乘积，小段趋零时路径连续给所列常微分方程。算子极限为 $e^{-u(-D\Delta+S)}$，也可按有限时间上的 Duhamel 级数逐项利用布朗独立增量验证。两侧算子都是收缩，对 $\alpha e^{-\alpha u}du$ 积分即得。

在 (9) 将起点平均收窄至零。平移 $z/R$ 引起的矩阵乘积算子范数变化至多为 $C_S T_R |z/R|$，由逐个因子望远镜及指数的一阶积分式得出。由 (8)，$T_R$ 有一致小正指数矩，(10) 有同样的平移界。选 $f$ 为单位坐标向量乘光滑近似恒等核，先取 $R\to\infty$ 再缩核，便得 (9) 右边起点固定为零的矩阵式。取 $S=sI$、$s\ge0$ 得
$$
 \lim\mathbb E^\circ[e^{-\mathcal L_R(s)}g(Z_R)]
              =\mathbb E[e^{-\int_0^T s(B_u)\,du}g(B_T)] .         \tag{11}
$$

先令 $s=0$ 可知终点紧，因为候选概率质量为一。测度总质量由 (8) 一致可积。式 (11) 确定任一模糊极限中的终点和占用测度联合律，先用紧支光滑测试，再以非负线性组合取联合 Laplace 变换。没有质量逃逸，因[有向开链计数 (3)](../../periodic-threshold/chain.md#正比例的远端和开链长度)给出
$$
 \lim\mathbb E^\circ T_R
   =\lim \frac{6\beta}{M(h)}
       \nu_h(X_0X_{e_1}-Y_0^1Y_{e_1}^1)=\frac{2d}{m}=\mathbb E T .
$$
确切地说，在联合子列极限上总质量变量至少是模糊极限的质量，由一致可积及上式，两者期望相同，故几乎处处相等。这就给出 (1) 及多项式加权的结论。

特别地，(9)–(10) 的固定起点版本也可取有界光滑、导数有界且不紧支的 $S$，保留符号与半正定条件。以光滑截断乘上 $S$，乘积误差至多是常数乘截断外的占用质量，期望由 (1) 和一致可积控制。

## 按顺序读出中间位置

在横向取 $j+1$ 根坐标，编号 $0,\ldots,j$。令 $s_i>0$，取非负光滑紧支函数 $v_1,\ldots,v_j$。用对角元 $s_i$、紧邻非对角元
$$
          S_{i-1,i}=S_{i,i-1}=-\epsilon_i v_i,\qquad
                    i=1,\ldots,j,
$$
其它元零，未用坐标可独立取单位阵。充分小非负 $\epsilon_i$ 时满足上节条件。在 (9) 的固定起点版本取矩阵的 $(0,j)$ 元，提取 $\prod_i\epsilon_i$ 项。提取合法，因为在一个与 $R$ 无关的复多圆盘内，各乘积范数至多为 $\exp(C\max_i|\epsilon_i| T_R)$，由 (8) 得到正规族，实开集极限决定解析极限。布朗侧同理。

沿链在每个长度 $h$ 的时间段把位置取为该步中点，解 (10) 中同型的常微分方程，终值恰为矩阵乘积。上述系数只能依次沿 $0,1,\ldots,j$ 变色。故给 $u_0=0,\ u_{j+1}=T_R$，系数恰为
$$
 \int_{0<u_1<\cdots<u_j<T_R}
 e^{-\sum_{i=0}^j s_i(u_{i+1}-u_i)}
                 \prod_{i=1}^j v_i(X_R(u_i))\,d\mathbf u
$$
加上将中点换成起点的 $O_v(T_R^j/R)$ 误差。允许同一步内多次变色。布朗侧有完全相同的表达，终点仍可乘任意测试。以各段时间为变量用 Laplace 唯一性，结合位置测试的乘积稠密性，确定标记测度的模糊极限。两侧总质量由 (1) 的矩收敛同趋于 $\mathbb E T^j/j!$，故无质量逃逸，得到 (2)。此处所用时间单纯形边界的极限质量为零。
