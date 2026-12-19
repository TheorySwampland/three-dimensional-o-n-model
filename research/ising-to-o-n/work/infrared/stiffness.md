# 相位曲率的零动量极限与正场刚度

## 结论

在三维最近邻铁磁圆自旋上固定 $0<\beta<\infty$。零场取无限体积自由态。令 $j_i(x)=\beta\sin(\theta_x-\theta_{x+e_i})$，使用[电流谱](decay.md)的相位曲率 $K$，即

$$
 K_{ij}(x)=\beta G_\beta(e_i)\mathbf1_{\{i=j,x=0\}}
               -\langle j_i(0)j_j(x)\rangle .
$$

它也等于 Fourier 展开的整数电流协方差。下文证明有 $\rho\in[0,\beta]$ 使

$$
 \boxed{\begin{aligned}
 \widehat K_{ij}(k)&=\rho\left(\delta_{ij}-\frac{k_i k_j}{|k|^2}\right)+o(1),
       && k\to0,\quad k\ne0,\\
 K_{ij}(x)&=\frac{\rho}{4\pi}
           \left(\frac{3 x_i x_j}{|x|^5}-\frac{\delta_{ij}}{|x|^3}\right)
            +o(|x|^{-3}),&& |x|\to\infty .
 \end{aligned}}                                                               \tag{1}
$$

这里 $|\cdot|$ 为欧氏范数，两式的误差都沿任意方向一致。特别是同一直线的两个电流满足
$2\pi t^3 K_{00}(te_0)\to\rho$。此外，使用[平移不变态的中性读数相同](../continuity/state.md)这一结论，有

$$
 \boxed{\displaystyle
 \rho=\lim_{h\downarrow0}\rho_\beta(h),\qquad
 \rho_\beta(h)=\frac{h^2}{2}
          \sum_x x_0^2\langle\sin\theta_0\sin\theta_x\rangle_{\beta,h}.}          \tag{2}
$$

此处正场为齐次 $h\sum_x\cos\theta_x$，先在自由图中取热力学极限。右侧是[正场屏蔽刚度](../lee/stiffness.md#正场刚度)。计算 (1) 无须平移不变态的分类。$\beta<\beta_\chi$ 时 $\rho=0$，因为二点指数衰减，且由[方向比较](../os/direction.md)和[同号荷上界](../switch/identity.md)，远距离的 $K$ 也指数衰减，故谱连续且其零值被守恒式消去。在 $\beta=\beta_\chi$ 时，$\rho=0$ 另见[镜像质量层](barrier.md)和[刚度阈值](../continuity/onset.md)。(1) 本身未给出 $|x|^{-4}$ 的衰减。

以下在两点层次推广 [Qiu，§§3.4–3.5](https://arxiv.org/abs/2612.26587) 的复旋转和双镜面论证。那里的空间标量定理不能直接套用到电流。这里反射作用于电流的方向，复旋转的增长估计也要另计两个方向向量。

## 两端紧性

把位置 $x$ 看成两边起点的位移，Fourier 变换中用边中点位移 $x+(e_j-e_i)/2$，与[周期谱约定](current.md)相符。由[空间正则化](decay.md#空间正则化)，$0\le\widehat K\le\beta\mathbf1$，$|K_{ij}(x)|\le C\beta(1+|x|)^{-3}$。先补充两个后果。对 $|x|\asymp R\gg1$，在有限个锥形区域中，每个区域都可选三个整格基方向 $v$，满足

$$
 |\Delta_v^l K_{ij}(x)|\le C_l\beta R^{-3-l}\qquad(l\ge0),                   \tag{3}
$$

这里 $\Delta_v f(x)=f(x+v)-f(x)$。事实上在 $|v\cdot x|\gtrsim R$ 时可取 $v$ 为带适当符号的坐标或两坐标之和。沿该方向的反射正压缩估计中，将 $1-T$ 换成 $(1-T)^l$，其前因子由 $\sup_{0\le u\le1}(1-u)^l u^{cR}\le C_l R^{-l}$ 控制。负向差分相差一个有界平移，不改变界。取绝对值最大的坐标和另两个坐标分别构成三个方向，锥内留固定余量，见前述空间正则化。

对 $0<|k|<1$，谱有连续可微的代表且

$$
 |\nabla\widehat K_{ij}(k)|\le C\beta/|k|.                                    \tag{4}
$$

确实在 $|x|\asymp R$ 的光滑二进分块上再作固定的锥形单位分解，任取一块，都有该锥的一个方向满足 $|k\cdot v|\gtrsim |k|$。单位分解乘 $K$ 的 $l$ 次该方向差分总绝对值为 $O_l(\beta R^{-l})$，再乘位移坐标则为 $O_l(\beta R^{1-l})$。因此分块 Fourier 和的梯度至多为 $C\beta R\min(1,(R|k|)^{-2})$，原和也有去掉因子 $R$ 的同一估计。求和给 (4)，并在任何离开原点的紧环带上局部一致收敛。全程允许齐次正场，因 $\ell^2$ 算子界只需在有场的图上增添一个公共幽灵点，空间反射也仍适用。故 (3)、(4) 的常数与正场大小无关。

任取 $R\to\infty$ 的序列。可抽子列使 $\widehat K(k/R)$ 在 $\mathbb R^3\setminus\{0\}$ 局部一致趋向有界连续矩阵 $M(k)$。其逆 Fourier 变换是分布，离开原点有光滑密度 $B(x)$，且

$$
 R^3K_{ij}(\lfloor R x\rfloor)\longrightarrow B_{ij}(x),\qquad
 |B_{ij}(x)|\le C\beta |x|^{-3} .                                            \tag{5}
$$

说明如下。离开原点用 (3) 的一次差分及整格基给等度连续的分片线性插值，故可再抽子列。对任一 Schwartz 测试，格点核乘位移 $\delta_{(x+(e_j-e_i)/2)/R}$ 后求和，Fourier 变换为 $\widehat K(k/R)$，全空间上的范数界也成立，因为越过基本区间只产生符号的对角共轭。支配收敛给出分布极限，故格点插值的局部极限必为其密度。不同取整和有界格步位移给同一结果。对每个小锥内开集，(3) 同样给沿每个格基的任意阶分布导数局部有界。乘紧支光滑截断后，上述纯方向导数在 $L^2$ 中，因这些方向张成全空间，Fourier 估计给任意阶 Sobolev 正则性。故 $B$ 光滑。

由格点守恒、反射及平移有

$$
 M(k)k=0,\qquad M(k)=M(k)^{\mathsf T}\in\mathbb R^{3\times3}.
$$

实对称性也可由两边的中心反演和互换看出。以下令 $C=-B$，它是实自旋电流的离对角极限。对有符号坐标置换 $U$，$C(Ux)=U C(x)U^{\mathsf T}$。对任一过原点的坐标面或面对角面反射 $\Theta$，在其开正侧有正核

$$
 ((x,u),(y,v))\longmapsto
       (\Theta u)^{\mathsf T} C(y-\Theta x)\,v ,
 \qquad u,v\in\mathbb R^3.                                                   \tag{6}
$$

事实上对有限个标号点，用 $R^{3/2}$ 倍格点电流，格点反射给半正定 Gram 矩阵。反射边的必要起点平移在 (5) 中消失。正负侧始终分离，所以接触项不进入 (6)。

## 法向解析性

在上述任何法向取正交坐标 $(t,y,w)$。对 $t>0$、任意 $y,w$，$C(t,y,w)$ 作为 $t$ 的函数可解析延拓至 $\Re t>0$，满足

$$
 \|C(t,y,w)\|\le C_*\beta(\Re t)^{-3}.                                       \tag{7}
$$

为证，取 (6) 的 Gram 空间。正法向平移在这个空间中给强连续正压缩半群。具体地，对任意步长 $s>0$，对称性由两变量中法向坐标相加得出，正性由两个标号各前进 $s/2$ 给出。对任意有限线性组合的正向平移，反射平方范数由 (5) 有界且对数凸，故平移是压缩。这也保证零向量取商合法。强连续性来自离对角连续性和稠密性。由自伴压缩半群的谱表示可记为 $e^{-tH}$，$H\ge0$。把两个标号各放在离面 $a>0$ 处，切向相差 $(y,w)$，在两者间插入 $e^{-(t-2a)H}$，即得 $\Re t>2a$ 上的延拓。不同 $a$ 的延拓在交叠处一致。取 $a=(\Re t)/4$，两个标号的范数分别为 $O(\sqrt{\beta}\,a^{-3/2})$，即 (7)。延拓在切向参数连续，可用 Gram 向量对于点坐标的连续性直接看出。

## 复旋转

只需考虑 $(t,y)$ 平面内角 $\theta$ 的旋转 $U_\theta$。固定 $w\in\mathbb R$、$u,v\in\mathbb R^3$ 和 $r>0$，置

$$
 Q_r(\theta)=(U_\theta u)^{\mathsf T}
       C(r\cos\theta,r\sin\theta,w)\,(U_\theta v).
$$

目标是证明 $Q_r$ 为常数。先用任意正方差的一维高斯密度 $g$ 平滑对数半径，即取 $Q_g(\theta)=\int_0^\infty Q_r(\theta)g(\log r)\,dr/r$。选择法向与原 $t$ 轴夹角 $\gamma\in(\pi/4)\mathbb Z$，写 $z=\theta-\gamma$。对实角 $\pi/16<z<7\pi/16$，令 $d=r\sin z>0$，空间位移在转过的坐标中写成 $(d\cot z,d,w)$。因此在对应复竖条，使用 (7) 定义

$$
 Q_g(\theta)=\int_0^\infty (U_\theta u)^{\mathsf T}
 C\big(U_\gamma(d\cot z,d,w)\big)(U_\theta v)
       g(\log d-\log\sin z)\,\frac{dd}{d}.                                   \tag{8}
$$

这里 $C$ 的复自变量只在法向，$\log\sin z$ 选实轴上实值的分支。若 $Y=|\Im\theta|$，则该竖条上 $|\sin z|\asymp e^Y$，$\Re\cot z\gtrsim e^{-2Y}$，且 $\Im\log\sin z$ 有界。两个方向向量各付 $O(e^Y)$，故 (8) 由

$$
 C_{g,u,v}\beta e^{2Y+6Y}\int_0^\infty
       d^{-3}e^{-c_g(\log d-Y)^2}\,\frac{dd}{d}
 \le C'_{g,u,v}\beta e^{5Y}
$$

控制。局部一致可积性给全纯性。竖条覆盖复平面，在相交实区间相同，故延拓为整函数。其在实轴上有周期 $\pi/2$，由立方对称给出。将 Fourier 系数的积分路径上移或下移，增长界 $e^{5Y}$ 排除所有 $|l|\ge8$ 的谐波。令高斯密度集中于任意 $\log r$，由实轴上的 (5) 和高斯尾得到 $Q_r$ 只含 $0,\pm4$ 三项。任意平面位移经平面旋转可回到上述位置，方向标号同时回转即可。平面位移为零时由连续性补齐，只要总位移非零。

## 去掉第四谐波

下面给出[双镜面证明](https://arxiv.org/pdf/2612.26587v1#page=15)在带方向两点上的细节。对标号 $A=(x,u)$、$B=(y,v)$ 写 $F(A,B)=u^{\mathsf T}C(y-x)v$。旋转与反射均同时作用于两个坐标，即位置和方向。取 $t>0$ 侧任意两个标号 $A,B$，令 $\Theta$ 为 $t$ 的反射。选小区间 $I$ 使两个标号的旋转 $U_s A,U_s B$ 在 $s\in I$ 时仍位于此侧。由 (6)，对于 $\gamma=0,\pi/4$，以下均是正核

$$
 F(U_\gamma\Theta U_s A,U_\gamma U_t B),\qquad s,t\in I,
$$

这里 $A,B$ 也可独立选取。相应 Gram 向量记为 $v_\gamma(A,s)$，取
$V_A(s)=2^{-1/2}(v_0(A,s),v_{\pi/4}(A,s))$，
$S=\operatorname{diag}(1,-1)$。设 $b=(s+t)/2$、$d=(t-s)/2$。由 $\Theta U_s=U_{-s}\Theta$，两标号同时转角 $\gamma+d$ 以前是 $(\Theta U_b A,U_b B)$。取两核平均正好消掉两个第四谐波，故 $\langle V_A(s),V_B(t)\rangle$ 仅依赖 $s+t$ 并且光滑。取半差则正好留下第四谐波。

这里用到的 Hankel 向量延拓可直接证明。若 $\langle V(s),V(t)\rangle=\phi(s+t)$ 且 $\phi$ 光滑，则差商归纳给 $\|V^{(k)}(a)\|^2=\phi^{(2k)}(2a)\ge0$。取 $[a-d_0,a+d_0]\subset I$，对 $\phi(2a\pm d_0)$ 作对称 Taylor 展开，偶阶导数均非负，故

$$
 \|V^{(k)}(a)\|^2\le (2k)!\,d_0^{-2k}\sup_{|h|\le d_0}\phi(2a+h).
$$

在紧子区间一致成立。因此 Taylor 级数给半径一致为正的局部全纯向量，在实轴上由 Taylor 余项收敛到原向量。对小的纯虚平移，内积的双 Taylor 展开使 $\langle V(s+\mathrm iY),V(t+\mathrm iY)\rangle=\phi(s+t)$。反复作同样的延拓即可到达整个竖条，并有 $\|V(\mathrm iY)\|=\|V(0)\|$。例如每一步可在原开区间每点用半径与该点到端点距离成固定比例的圆盘，内积恒等式保证向上重复时无需再缩小靠近零处的半径。

对固定 $A,B$ 令 $s=-u,t=u$。则 $\langle V_A(-u), S V_B(u)\rangle$ 是 $c_4e^{4\mathrm i u}+c_{-4}e^{-4\mathrm i u}$，其中 $c_{\pm4}$ 是 $F(\Theta A,B)$ 同转动的第四谐波系数。用 $\langle V_A(-\bar z),S V_B(z)\rangle$ 解析延拓，在纯虚轴上范数有界，故 $c_4=c_{-4}=0$。任何有非零 $t$ 位移的两点可经平移、交换写成这种配置，零 $t$ 位移取连续极限。对三个坐标平面重复，得 $B(Ux)=U B(x) U^{\mathsf T}$，$U\in O(3)$。

## 系数与全序列

$M$ 与各旋转后的 Fourier 核之差在位置空间只可能支于原点。因二者有界，这个差的 Fourier 表达只能是常矩阵。由零场守恒，二者都湮灭向量 $k$，所以常矩阵为零。这里的守恒是 $M(k)k=0$，来自[格点梯度恒等式](decay.md#空间正则化)。因而

$$
 M(k)=\kappa(|k|)\left(\mathbf1-\frac{k k^{\mathsf T}}{|k|^2}\right).
$$

[横向单调性](decay.md#一条直线足够)给出 $\rho=\lim_{p\downarrow0}\widehat K_{00}(0,p,p)$ 存在。该节所用的沿时间连续的代表与 (4) 的联合连续代表在非零横向频率上几乎处处相同，故逐坐标单调性也适用于联合连续代表。对固定非零 $k=(0,p,p)$，$\widehat K_{00}(k/R)\to\rho$，所以 $\kappa$ 恒为 $\rho$。所有子列有同一分布和同一离对角极限。取逆 Fourier 变换，在非零位移上得到 $\rho\partial_i\partial_j(1/(4\pi|x|))$。由紧环带上的局部一致收敛，(1) 对所有方向成立。

## 与正场的对接

记 $K^{(h)}$ 为齐次场 $h>0$ 的内部边相位曲率。它的定义沿用第一节的 $K$，只将期望换为有场的自旋期望。它有连续谱。事实上给定全体 $\cos\theta_x$ 后，$\sin\theta_x$ 的符号服从零场铁磁 Ising 模型，故任意两点符号乘积的条件期望非负。展开两条实电流可得

$$
 |\langle j_i(0)j_j(x)\rangle_h|
 \le \beta^2\sum_{a\in\{0,e_i\},\,b\in\{x,x+e_j\}} T_h(a,b),
 \qquad T_h(a,b)=\langle\sin\theta_a\sin\theta_b\rangle_h.
$$

此式先在自由有限图成立，再取热力学极限。由[正场横向指数衰减](../lee/screen.md#正场统一衰减)，右端可和。正场 Ward 等式即把内部边的梯度相位搬到外场方向上，对频率 $k=(s,0,0)$ 给出

$$
 (2-2\cos s)\widehat K^{(h)}_{00}(s,0,0)
 =hM(h)-h^2\widehat T_h(s,0,0).
$$

其中 $h\widehat T_h(0)=M(h)$。令 $s\to0$ 即得 $\widehat K^{(h)}_{00}(0)=\rho_\beta(h)$。

在[相位 Rayleigh 单调性](../lee/phase/rayleigh.md)中把正场作为新增幽灵边，得 $K^{(h)}\succeq K$。另一方面，正场的横向单调性与零场证明相同。所以对 $p>0$ 小有

$$
 \rho\le \rho_\beta(h)\le \widehat K^{(h)}_{00}(0,p,p).
$$

左边先用逐频率半正定比较，再令 $p\downarrow0$。固定 $p>0$ 时，右端在 $h\downarrow0$ 趋于零场相应值。为此，任何有场热力学态沿 $h\downarrow0$ 的局部极限都是平移不变的零场 Gibbs 态，由[平移不变态分类](../continuity/state.md)知其所有内部电流对与能量均值与自由态相同。因此 $K^{(h)}$ 的每个格点系数收敛。由 (4) 及一致有界性，在离零集的紧环带上收敛局部一致。最后令 $p\downarrow0$，得到 (2)。

特别地，在 $\beta_\chi\le\beta\le\beta_m$，若[正场横向质量](../lee/screen.md#屏蔽判据)沿某列满足 $m_T(h)^2/(h M(h))\to\infty$，则[正场刚度上界](../lee/stiffness.md#正场刚度)已给出 $\rho=0$，于是所有离对角的电流关联均为 $o(|x|^{-3})$。此条件比用正场屏蔽证明三次化学势压强所需的量级弱。

## 消失主项后的标度形状

若已知 $0<\alpha<2$ 且 $\|\widehat K(k)\|\lesssim |k|^\alpha$，同一证明给出如下进一步结论。任意趋于无穷的 $R$ 序列有子列，使 $R^\alpha\widehat K(k/R)$ 在离原点紧集上局部一致收敛到

$$
 \kappa(|k|)\left(\mathbf1-\frac{kk^{\mathsf T}}{|k|^2}\right),
 \qquad 0\le\kappa(r)\le C r^\alpha .
$$

这里不要求 $\kappa$ 为幂函数。位置空间 $R^{3+\alpha}K_{ij}(\lfloor Rx\rfloor)$ 在离原点紧集上也局部一致收敛至对应逆 Fourier 分布的光滑部分。

为核对推广，先用[谱与点态衰减](decay.md)取得 $|K(x)|\lesssim (1+|x|)^{-3-\alpha}$，在 (3) 的反射估计中把三次幂换成 $3+\alpha$。证明离零紧性时，若 $\alpha\ge1$，(4) 的梯度求和在小壳须保留中心反演带来的消去。格点上的
$K_{ij}(x)=K_{ij}(-x+e_i-e_j)$，按边中点位移的模作二进分块，每个壳都中心对称。小壳 $L\le |k|^{-1}$ 的谱梯度用 $|\sin(k\cdot x)|\lesssim |k| L$ 得到 $O(|k| L^{2-\alpha})$，大壳如 (4) 得 $O(L^{1-\alpha}(L|k|)^{-2})$。于是梯度界为 $O(|k|^{\alpha-1})$。缩放后的谱在全空间以 $C|k|^\alpha$ 控制，可对 Schwartz 测试取极限。

法向延拓在 (7) 中的指数成为 $3+\alpha$，复角增长率由 $5$ 变成 $5+\alpha<8$，所以双镜面仍消掉全部非常数谐波。剩余位置接触项对应至多一次的矩阵多项式，由中心反演为偶且在原点趋零而消失。

特别地，若有[正弦模方差上界](sharpness/amplification.md)，可取 $\alpha=1$。若所取尺度还满足[平方泡图的统一比较](square.md)，由该文 (9) 得 $\kappa(\sqrt2)>0$。极限的离对角部分也非零，否则整个谱是至多一次的偶多项式，与其在原点为零且在该半径非零矛盾。这里只是两点结论，尚未由此构造与磁场共同收敛的局域流。

实际上同一组条件还给单线的精确量级。在有统一谱上界 $\|\widehat K(k)\|\lesssim |k|$ 的条件下，对所有充分大的 $B_R\le C_* D_R$ 的尺度有

$$
 c(C_*)R^{-4}\le K_{00}(R e_0)\le C R^{-4}.
$$

否则选子列使左侧的归一值趋零。极限核在 $e_0$ 的 $00$ 分量为零，故 (6) 中取位置 $e_0/2$、方向 $e_0$ 的向量范数为零。它与正侧任意其他标号的配对全为零，因而 $B_{0j}(t,y,w)=0$ 对所有 $t>1/2$ 和任意 $j,y,w$。法向解析性延拓到 $t>0$，再以坐标反射和置换知整个离对角核为零，与上面的非退化性矛盾。
