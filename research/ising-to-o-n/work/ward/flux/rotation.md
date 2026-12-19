# 横层角旋转与时间生成元的局域性

在三维最近邻 XY 的整数层间放一块内部角旋转。即使旋转角本身为一阶量，横向变化足够慢时，旋转后向量仍有**体积一致的一步逆转移**。这里的控制允许任意固定数目的外磁点，能保留每一条腿的二点归一化。由此可估计两个分离角旋转与时间平移生成元的双交换子。结论涉及内部角与物理时间，不直接构造空间应力。

## 定义与结论

在[半层表示](dual.md)中加上真空归一。横向有限自由截面为 $B$，单层势为 $L=\sum_{e=xy}J_e s_x\cdot s_y$，$U=e^{L/2}$，竖向核 $V(s,t)=e^{\beta s\cdot t}$，其中 $s,t$ 各是整个截面的二维向量列。取 $0<c\le J_e\le C$，$\beta>0$，横向度数有界。令

$$
\lambda=\|UVU\|,\quad X=UV^{1/2}/\sqrt\lambda,\quad
A=XX^*,\quad G=X^*X,\quad K=-\log G.
$$

两单位真空满足 $X\widetilde\Omega=\Omega$，$X^*\Omega=\widetilde\Omega$。对 $\phi\in\mathbb R^B$ 取酉算子 $R_\phi f(\theta)=f(\theta+\phi)$，记

$$
D_\phi=L(\theta+\phi)-L(\theta),\qquad
\mathcal E_\phi=\sum_{e=xy}J_e[1-\cos(\phi_x-\phi_y)],\qquad
b_\phi=\max_{e=xy}|e^{i(\phi_x-\phi_y)}-1|.
$$

取 $F$ 为从真空出发，交替施加任意非负整数步 $A$ 和至多 $n$ 只单点磁角色 $e^{\pm i\theta_x}$ 得到的向量。则

$$
\begin{split}
\|G^{-1/2}R_\phi X^*F\|^2&\le e^{C_n\mathcal E_\phi}\|F\|^2,\
\|G^{-1}R_\phi X^* A F\|^2&\le e^{C_n\mathcal E_\phi}\langle F, A F\rangle
\qquad (b_\phi\le c_n).
\end{split}
\tag{1}
$$

常数与截面、时间、各磁点位置无关。后式需留出一个完整的普通时间步。固定光滑紧支函数 $f$ 的缩放 $\phi_x=f(x/R)$ 在二维横截面满足 $\mathcal E_\phi=O_f(1)$、$b_\phi=O_f(1/R)$。式 (1) 适用于单个磁词。线性组合可用后文的双线性比较或逐项三角不等式，不能直接对任意带符号向量作同比值断言。

回到均匀三维立方格的零场自由耗尽态，写 $g_R=R^{-3}\sum_{|x|_\infty\le R}\langle s_0^1s_x^1\rangle$。令 $\phi,\psi$ 分别支持在两个横层小片内，小片中心相距至少 $R$，半径至多 $c_0R$，$c_0$ 仅依赖磁腿数而且足够小。两相位均有 $\mathcal E\le C_0$、$b\le c_n$。在两侧取总计 $n$ 只磁角色，彼此相距至少 $R$，距切面时间至少 $R$。将左右两侧的词分别传递到切面相邻的整数层，得向量 $F_-,F_+$。先取时间无限，再取宽度极限，有

$$
\boxed{\quad
|\langle X^*F_-,[[K,R_\phi],R_\psi] X^*F_+\rangle|
\le C_{n,C_0}\, g_R^{n/2} R^{-4}\log^4(2R).
\quad}
\tag{2}
$$

因而在每腿点归一 $z_R^2g_R\le C$ 时，物理时间生成元 $RK$ 的双交换子矩趋于零。只保留能量界，去掉 $b$ 的限制时，式 (2) 仍可用 $R^{-2}\log^2(2R)$ 代替最后因子。以下给出证明。

## 带磁源的键比较

有限图上的零场 Fourier 配分系数 $\mathcal Z_b$ 与[单键流尾](tail.md)同记号。设原图连通，$\sum b_v=0$、$\sum|b_v|\le m$。对任一原边 $uv$，

$$
\frac{\mathcal Z_{b+\delta_u-\delta_v}+\mathcal Z_{b-\delta_u+\delta_v}}
 {2\mathcal Z_b}=\partial_{J_{uv}}\log\mathcal Z_b
 =\mathbb E_b K_{uv}/J_{uv}\le C_m.
$$

这里 $K_{uv}$ 为该边副边总数，固定正上下界只对所用原边要求。故即使任意添加其他非负耦合，沿原图中长度 $l$ 的路径逐步移动一荷，仍有

$$
\mathcal Z_{b+\delta_u-\delta_v}/\mathcal Z_b\le C_{m+2}^{\,l},
\tag{3}
$$

其中常数已放大，因为中间每一步的总荷绝对值之和至多 $m+2$。据此，在任意两点 $u,v$ 之间增设强度 $a\ge0$ 的边，配分系数的增长因子至多 $\exp(a C_{m+2}^l)$。对原边的增量可视为新平行边，使原边始终保留原来的上下界。对任意有限组额外边先把每条实相位耦合 $a\cos(\theta_u-\theta_v+\alpha)$ 换成 $a\cos(\theta_u-\theta_v)$，配分系数的模不会增加到此上界以外。这是逐流取绝对值。若替换的是同一边上的原耦合，先合并余弦和正弦的系数再取模。

上述界用于层上 $F$ 的配对时，先在长有限柱两端用自由边界逼近真空。反射后共至多 $2n$ 只磁角色，左侧取共轭。所有未改变的归一化因子相同，故可对未归一配分系数直接比较后再取极限。两侧若来自不同词，仍有此比较，只需总荷平衡。若不平衡，所有这里使用的相位差耦合下积分均为零。

## 半步逆转移与能量

由 $R_\phi$ 与 $V$ 对易，

$$
R_\phi X^*=X^* R_\phi e^{-D_{-\phi}/2}.
$$

$G^{-1/2}X^*$ 延拓成酉算子，故 (1) 第一行左侧恰为 $\langle F,e^{-D_{-\phi}}F\rangle$。插入后所在的整数层，每条横边复强度变成 $J_e(2-e^{-i(\phi_x-\phi_y)})$，其模至多 $J_e[1+2(1-\cos(\phi_x-\phi_y))]$。由 (3) 即得。若 $F=\Omega$，去掉相位后直接逐点比较可取 $C_0=2$。

真空还有较强的一次能量界

$$
0\le\langle R_\phi^*\widetilde\Omega,K R_\phi^*\widetilde\Omega\rangle
\le -\langle\Omega,D_\phi\Omega\rangle
=\sum_{e=xy} J_e [1-\cos(\phi_x-\phi_y)]
\langle s_x\cdot s_y\rangle\le \mathcal E_\phi.
\tag{4}
$$

事实上 $R_\phi G R_\phi^*=X^* e^{D_\phi}X$。对 $t>0$，将其加 $tI$ 后的逆在 $\widetilde\Omega$ 上的二次型写成
$$
\sup_z\{2\Re\langle\Omega,Xz\rangle-\langle Xz,e^{D_\phi}Xz\rangle-t\|z\|^2\}
\le\langle\Omega,(e^{D_\phi}+tI)^{-1}\Omega\rangle.
$$
用到 $\|X\|\le1$。两侧减去 $1/(1+t)$ 再积分即可，最后用角反演对称性。对 $P_\phi=-i\sum_x\phi_x\partial_{\theta_x}$，以 $h\phi$ 代入 (4)，减去真空后除以 $h^2$，由闭二次型的下半连续性得

$$
2\langle P_\phi\widetilde\Omega,K P_\phi\widetilde\Omega\rangle
\le\sum_{e=xy} J_e(\phi_x-\phi_y)^2\langle s_x\cdot s_y\rangle .
\tag{5}
$$

有限截面上 $\widetilde\Omega=X^*\Omega$ 由 $V^{1/2}$ 的 Fourier 系数衰减属于所需角导数定义域。

## 一步逆转移的 Fock 空间估计

在本节所有 $s$ 都视作实列向量，维数 $d=2|B|$。写

$$
D_\phi(s)=\tfrac12\beta s^{\mathsf T} M s,\qquad M=M^{\mathsf T}.
$$

$M$ 的 $xy$ 块为 $J_{xy}/\beta$ 乘以一个二维旋转矩阵与恒等的差，$yx$ 块为其转置。令 $P_{xy}=\|M_{xy}\|_{\mathrm{op}}$。则 $P$ 为对称非负矩阵，$\|P\|_{\infty\to\infty}\le C b_\phi$，
$\sum_{xy}P_{xy}^2\le C\mathcal E_\phi$。下设 $b_\phi$ 小到使 $\|M\|\le1/2$。

由 $R_\phi G=V^{1/2}e^{L+D_\phi}V^{1/2}R_\phi/\lambda$，要证 (1) 第二行，只需控制

$$
G^{-1}R_\phi X^* A F
=G^{-1}R_\phi G X^*F
=\lambda^{-1/2} V^{-1/2}e^{D_\phi} V f,
\qquad f=R_\phi U F.
\tag{6}
$$

等号的定义域由下述证明给出，左乘 $G$ 后也可直接核对。

取复 $d$ 维标准高斯测度 $d\gamma(z)=\pi^{-d}e^{-|z|^2}dz$，令 $\mathscr F$ 为其中平方可积的整函数所成空间。单层 Haar 乘积记作 $d\nu$。定义

$$
(Wf)(z)=\int e^{\sqrt\beta z^{\mathsf T}s}f(s)d\nu(s).
$$

积分单项式得 $W^*W=V$，$W^*p(s)=p(\sqrt\beta s)$。后一等式先对单项式成立，再用高斯空间中指数核的有限范数延拓。为明确其完备性，可对整函数的幂级数在每个坐标的圆周上用 Parseval 后对各半径积分，所得平方范数恰为系数平方乘多重阶乘之和。因 $\|M\|<1$，函数

$$
p(z)=e^{z^{\mathsf T}Mz/2}(Wf)(z)
$$

属于 $\mathscr F$，且 $W^*p=e^{D_\phi}Vf$。由 $W$ 的极分解，$V^{-1/2}W^*$ 延拓为收缩，故 (6) 的平方范数至多 $\lambda^{-1}\|p\|^2$。

在 $\|p\|^2$ 内对 $z$ 的实部、虚部分别作高斯积分，得

$$
\|p\|^2=\int\overline{f(s)} f(t)\,
\frac{\exp\left\{
\beta s^{\mathsf T}H t+
\tfrac\beta2 (s^{\mathsf T}MHs+t^{\mathsf T}MHt)
\right\}}{\sqrt{\det(I-M^2)}}d\nu(s)d\nu(t),
\qquad H=(I-M^2)^{-1}.
\tag{7}
$$

行列式因子至多 $e^{C\mathcal E_\phi}$，因为 $-\operatorname{tr}\log(I-M^2)\le 2\operatorname{tr} M^2$。指数中的前三个最低次项恰是

$$
\beta s\cdot t+D_\phi(s)+D_\phi(t).
$$

对 $s,t$ 同时作坐标替换 $\theta'=\theta+\phi$，使 $f$ 回到 $UF$，竖边不变，$D_\phi$ 回到 $-D_{-\phi}$。两整数层的横边于是与半步证明相同，取相位的绝对值后总增加量至多 $4\mathcal E_\phi$。

剩余的指数每项来自 $M^k$，$k\ge2$。其 $xy$ 块范数至多 $(P^k)_{xy}$，在原柱体的两端点距离至多 $k+1$，允许两点相同。每块都是二维旋转的实线性组合，故变成一条强度等于块范数的相位差耦合，坐标替换保持范数。相同端点项是常数，直接取模。又

$$
\sum_{xy}(P^k)_{xy}
\le \|P\mathbf1\|_2^2\,\|P\|_{2\to2}^{k-2}
\le C\mathcal E_\phi(C b_\phi)^{k-2},
$$

因为每行非零块个数有界。由 (3) 在所有附加边上逐项插值，配分系数比的对数上界至多

$$
C_n\mathcal E_\phi\left(1+\sum_{k\ge2} C_n^{k+1}(C b_\phi)^{k-2}\right).
$$

取 $b_\phi\le c_n$ 使级数收敛。这里可先截在有限 $k$，固定截面后用绝对收敛取极限。没有额外相位和附加边时，(7) 除以 $\lambda$ 后为 $\langle F,AF\rangle$。这就证明了 (1)。证明还给出一个双线性版本。用两个不同的 $F$ 分别定义 (7) 的两个整函数，对其内积取绝对值，右端改用这两个原磁词的洁净配对，仍有相同指数因子。该版本控制整函数范数展开，足以估计带测试权的向量和。

## 相位片的解析图与双交换子

$C_\phi=X R_\phi X^*$ 是一层竖边的真实相位改变，其核为

$$
\lambda^{-1}U(\theta)U(\theta')
\exp\left\{\beta\sum_x\cos(\theta_x+\phi_x-\theta'_x)\right\}.
$$

读数始终以未改变的配分函数归一。一般实相位片的 Gibbs 密度比点态可以很大，然而[分离解析图](chart.md)的式 (1) 对 $n$ 个磁点加任意固定数目的相位片仍成立，右侧仍是 $C g_R^{n/2}$。每片可包含任意多条带相位的键，只要支持于半径 $c_0R$ 的球，片心与全部磁点共同满足宏观分离。平移变量是这组磁点及整片的位置。

为证该扩展，只需核实单条切缝上解析延拓时两端向量的范数。平方范数是各自的半柱与镜像粘合，磁点有镜像共轭，相位键在两侧均带实相位。对其逐流取绝对值，至多等于去掉所有相位的原磁角色配对。每个复角色展开成两个实分量，再用[逐颜色 Wick 上界](../../os/cluster.md)和[自由态二点比较](../../infrared/scale.md)。因切缝留有宏观空隙，所有磁点及其镜像间的距离仍有下界，故每侧的范数至多 $C g_R^{n_\pm/2}$。这一路径同时适用于正坐标转移和面角平分双步转移。先在有限横向柱中读数，再取共同自由极限。固定 $R$ 时相位改变只是有限支撑的有界密度比，故与原来方向的自由极限一致。随后可原样使用该文的插值与投影退化处理。

现在将 (2) 的双交换子展开为
$$
K R_{\phi+\psi}+R_{\phi+\psi}K-
R_\phi K R_\psi-R_\psi K R_\phi .
$$
对每一项以[加权对数逼近](generator.md)式 (2) 的 $p_m(G)$ 代替 $K$，取 $m=\lfloor\kappa R\rfloor$。每侧向量恰为 (1) 第二行的形式，$F_\pm$ 可先去掉一个普通步。式 (1) 右端的反射配对仅少固定层数，所有腿仍分离。于是每项误差至多 $C g_R^{n/2}m^{-4}\log^4(2m)$。用任意趋于无穷的 $m$ 做相同的替换，也证明了固定点组的宽度极限存在。

中间两旋转之间插入 $G^l$ 时，$l\ge1$ 有
$$
X R_\phi G^l R_\psi X^*= C_\phi A^{l-1} C_\psi .
$$
$l=0$ 则为 $C_{\phi+\psi}$，恰为在同一层同时插入互不重叠的两片。因此四项 $G^l$ 的读数都是**同一张解析图**上把切口右侧的全部插入沿时间平移 $l$ 格。写 $D_+,D_1,D_2$ 分别为对右外磁点整组、第一片、第二片时间坐标的导数。由[单切口的论证](generator.md#单切口的时间导数)，对小的固定 $\kappa>0$，四个多项式读数在 $O(e^{-cR} g_R^{n/2})$ 误差内分别给出
$$
-(D_++D_1+D_2),\qquad -D_+,\qquad -(D_++D_2),\qquad -(D_++D_1)
$$
作用于该图。具体地，正向移位 $S$ 在 $m$ 阶 Taylor 多项式上满足 $(1-S)^{m+1}=0$，$p_m(S)=-\partial_t$，且 $p_m$ 的幂基系数和至多 $C^m$，取 $\kappa$ 足够小能吸收格点误差及 Taylor 尾项。四项按符号相加精确消去，得 (2)。

只用 (1) 第一行时，需在 $x$ 权下逼近 $-\log x$。在上述加权逼近证明中，令 $d=1-t+tx$，仅把余项积分分母的 $1/d$ 换成 $1/(d+t\varepsilon)$，误差在 $x$ 权下至多 $\varepsilon$，因为 $x\int_0^1d^{-2}dt=1$。同一椭圆截断及 $\varepsilon=C\log^2(2m)/m^2$ 即给出所需的较弱估计。

## 一般正交自旋

式 (1) 的两种逆转移估计对任意固定 $N\ge1$ 仍成立。取每点 $O_x\in O(N)$，按 $s_x\mapsto O_xs_x$ 旋转，并令
$$
\mathcal E=\tfrac12\sum_{xy}J_{xy}\|O_x-O_y\|_{\mathrm{op}}^2,\qquad
b=\max_{xy}\|O_x-O_y\|_{\mathrm{op}}.
$$
外腿取任意单位向量上的实投影，右端普通配对改为相同位置全部取第一分量的配对。此时 $c_n,C_n$ 可以只依赖 $N$ 及原耦合、度数界。式 (4)、(5) 也有相应的上界，后者对每点固定反对称生成矩阵取二阶小角展开即可。$N=1$ 时 $b$ 的小量条件只允许每个连通分支取常数变换。

证明只需替代键比较。记
$$
Z_b=\int \prod_x(s_x^1)^{b_x}\exp(\sum_{xy}J_{xy}s_x\cdot s_y)d\nu,
\qquad b_x\in\mathbb N_0 .
$$
这里 $b_x$ 是外腿计数。把边改为任意实矩阵 $C_e$，外腿改成任意实单位方向后，积分绝对值不超过以 $J_e=\|C_e\|_{\mathrm{op}}$ 读出的 $Z_b$。为见此，逐边展开指数，逐点用球面偶阶矩公式。$2l$ 阶矩为全部配对的 Kronecker 符号乘积之和，除以 $N(N+2)\cdots(N+2l-2)$，可由标准高斯向量拆成独立的方向与长度求得。固定各配对后，闭链矩阵迹至多为 $N$ 乘沿途范数之积，外腿之间的开链缩并至多为沿途范数之积，转置不影响范数。全同色外腿和标量矩阵同时达到这些界。单点二次型可作两端相同的附加边。

原图连通且总次数偶时 $Z_b>0$，由配对连接外腿可见。利用单位长度与全同色最大化得
$$
Z_b\le N Z_{b+2\delta_v}.
$$
在原边 $uv$ 上分别对各颜色展开标量积，记第一色的重数为 $k_{uv,1}$。则
$$
Z_{b+\delta_u+\delta_v}/Z_b=\mathbb E_b k_{uv,1}/J_{uv}\le C.
$$
给定全部其余重数，允许的该重数有固定奇偶性。增加二的权比至多 $J_{uv}^2/[(k_{uv,1}+1)(k_{uv,1}+2)]$，因为两端均多乘一个至多一的分量平方，其余因子在留下的偶幂项上非负。这就给出与外腿数无关的上界。沿路径逐步用
$$
Z_{b+\delta_u+\delta_v}
\le N Z_{b+\delta_u+\delta_v+2\delta_w}
\le CN Z_{b+\delta_u+\delta_w}
$$
把 $v$ 移至相邻 $w$，即得 (3) 的替代式。对新边求导会插入点积，用颜色展开及全同色上界再付 $N$ 即可。原边仍只需自己的正上下界。

取 $d=N|B|$，式 (6)–(7) 不变。横向一次改变出现的矩阵满足
$$
\|2I-O_x^{\mathsf T}O_y\|_{\mathrm{op}}
=\sqrt{1+2\|O_x-O_y\|_{\mathrm{op}}^2}
\le 1+\|O_x-O_y\|_{\mathrm{op}}^2.
$$
其余矩阵照旧用 $P^k$ 控制。因此上述比较证明了 (1) 的一般版本。由于全同色支配同时适用于镜像图，若对给定 $N$ 还有各方向同一自由极限和分离磁矩所需的 $C g_R^{n/2}$ 上界，则 (2) 也原样成立。没有这些输入时这里只主张有限截面的逆转移估计。

## 范围

这里控制了两个分离相位片和原时间平移之间的弱交换关系。相位片的角度可以固定，但其作用属于内部群，且估计是对特定磁词配对的。不能把它直接替换为平移一片自旋的空间置换，后者可能同时改变大量键的端点。也还没有得到对正边界双端柱的统一曲率界。

## 真正的算子范数与能量输运

式 (7) 还有一个独立的算子范数推论。对任意固定 $N$ 和前节的正交旋转 $R$，存在仅依赖 $N$、耦合和度数界的常数，使
$$
\boxed{
\|G^{-1}R G^{3/2}\|\le e^{C\mathcal E}\quad(b\le c),
\qquad \|G^{-1/2}R G\|\le e^{C\mathcal E}\quad(\text{任意 }b).
}
\tag{8}
$$
与 (1) 相比，这里支付了相邻整数层的正时间步，右侧使用任意输入向量的范数。

确实，(6)、(7) 对任意 $F\in L^2$ 成立，且 $X^*A=G^{3/2}Q^*$。对 (7) 做同样的变量替换，将右端写作 $\langle F,T'F\rangle$，其中 $T'$ 是不含 $\lambda^{-1}$ 的有界自伴核，包含行列式因子。对 $\operatorname{Tr}(T')^{2l}$ 使用上节的矩阵键支配。每个整数层前后各有半个原横势和一份 $-D$，故合并后的横向矩阵为 $J(3I-2O_x^{\mathsf T}O_y)$ 或同范数的对应逆旋转形式。它的模为
$$
J\sqrt{1+6\|O_x-O_y\|_{\mathrm{op}}^2}
\le J(1+3\|O_x-O_y\|_{\mathrm{op}}^2).
$$
其余项来自 $k\ge2$ 的块，取范数后的每步总强度至多 $C\mathcal E$，这次只需求和，不必再付移荷代价。对已换成标量的正核逐点支配，得
$$
\operatorname{Tr}(T')^{2l}\le e^{C l\mathcal E}\operatorname{Tr}(UVU)^{2l}.
$$
取 $2l$ 次根后令 $l\to\infty$，即得 $\|T'\|\le e^{C\mathcal E}\lambda$，证明第一界。第二界从 $G^{-1/2}R X^*F$ 的半步公式取 $F=A^{1/2}F_0=XQ^*F_0$。相应的平方范数算子与 $X^*e^{-D}X$ 酉等价。其幂迹恰为每个整数层增加一份 $-D$ 的周期柱配分除以相应的 $\lambda$ 幂，矩阵键模为 $J\|2I-O_x^{\mathsf T}O_y\|$，同一论证不要求 $b$ 小。

特别地，若 $\Pi_I$ 是 $K$ 在区间 $I$ 的谱投影，则
$$
\|\Pi_{[E',\infty)}R\Pi_{[0,E]}\|
\le \min\{1,\exp(C\mathcal E+3E/2-E')\}\qquad(b\le c).
$$
对任意 $b$ 另有 $\exp(C\mathcal E+E-E'/2)$ 的上界。双交换子的相应强局域性见[压缩估计](compression.md)。
