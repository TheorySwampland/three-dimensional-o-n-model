# 无序自由态的键流指数率恰为磁质量的两倍

**研究推导，待复核。** 三维最近邻零场余弦 XY，格距一，先取全格自由态。按 $(x,z,t)$ 排坐标，取 $t$ 为转移时间，$x,z$ 为两个空间方向。记
$$
 G(y)=\langle s_0\cdot s_y\rangle,\qquad
 g(n)=G(ne_t),\qquad
 j_i(y)=\beta\sin(\theta_{y+e_i}-\theta_y),\qquad
 m=-\lim_{n\to\infty}\frac{\log g(n)}n .
$$
由[自由态的谱表示与指数衰减](../../../ising-to-o-n/work/infrared/scale.md)，$0<\beta<\beta_\chi$ 时 $0<m<\infty$，$\beta=\beta_\chi$ 时 $m=0$。在 $0<\beta\le\beta_\chi$ 都有 $G(y)\to0$。以下量只在 $n\ge1$ 使用，
$$
 T(n)=\langle j_x(0)j_x(ne_t)\rangle,\qquad
 N(n)=-\langle j_t(0)j_t(ne_t)\rangle .
$$
则
$$
 \boxed{\qquad
   -\lim_{n\to\infty}\frac{\log T(n)}n
   =-\lim_{n\to\infty}\frac{\log N(n)}n=2m .
 \qquad} \tag{1}
$$
两序列均严格正。下证的要点是用长磁弦探测两份独立磁谱，再用折叠正性把谱底传给一条切向键。双散度把这一信息传给法向键。临界法向的等号也直接包含在[已有的格点下界](../../../ising-to-o-n/work/ward/lower.md)中。式 (1) 先固定温度再取远距，未交换格距和远距极限。

## 谱的下限

对过站点时间反射 $\vartheta$，用 $\langle(\vartheta\bar F)H\rangle$ 完备正半空间，记单位真空为 $\Omega$，正自伴一步转移为 $A$，见[格点转移](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)。$T(n)$ 是 $j_x(0)$ 的 $A^n$ 矩，$N(n)$ 是 $j_t(0)$ 的 $A^{n-1}$ 矩。后者因为反射改向且把起点移到 $-e_t$。正测度矩的 $n$ 次根趋于支撑上确界，因此两个指数率存在，暂许为 $+\infty$。

轴向谱给 $g(n)\le e^{-mn}$，由坐标压缩 $G(y)\le e^{-m|y|_\infty}$。取正半空间任意有限格点的自旋多项式 $P$ 并减去均值。由[全阶跨组配对 (1)](../../../ising-to-o-n/work/os/cluster.md#结论)，
$$
 0\le (P,A^nP)\le C_P e^{-mn}.
$$
若 $P$ 在全体自旋反号下为偶，右侧可换为 $C_P e^{-2mn}$，因为至少有两条跨组配对。由稠密性和谱投影，在真空正交补、其中的反号偶部上分别有
$$
 \boxed{\quad \|A\|_{\Omega^\perp}=e^{-m},\qquad
              \|A\|_{\Omega^\perp,\mathrm{even}}\le e^{-2m}.\quad} \tag{2}
$$
第一式的下界由单自旋给出。第二式适用于两类键流。下文将使第二式也取等，且可把该空间缩至内部 $O(2)$ 的行列式表示。这与[有限柱的中性隙严格不等式](../../../ising-to-o-n/work/large-charge/strict.md)相容。

## 一条固定长弦与一条键的比较

对 $L\in\mathbb Z_{\ge0}$ 令
$$
 F_L(t)=\sin(\theta_{(L+1,0,t)}-\theta_{(-L,0,t)}),\qquad
 C_L(n)=\langle F_L(0) F_L(n)\rangle .
$$
这里 $C_0(n)=T(n)/\beta^2$。对每个固定 $L$，
$$
  \lim_{n\to\infty} C_L(n)^{1/n}
       \le \lim_{n\to\infty} C_0(n)^{1/n}=:r .                    \tag{3}
$$
证明不需要弦长方向的热力学估计。先取关于 $x=1/2$ 对称的有限自由盒，包含下文两条横向路径。对右半每站 $y$ 及其镜像 $y^*$，按[单键旋转流的折叠](../../../ising-to-o-n/work/ising-iii/current.md#有限盒中的正性与总和)写
$$
 U_y=(s_y+s_{y^*})/2,\qquad V_y=-J(s_y-s_{y^*})/2,\qquad
 F_L(t)=2 U_{(L+1,0,t)}\cdot V_{(L+1,0,t)} .
$$
其中 $J$ 为正九十度旋转。单点先验可取 $U=\sqrt a\,v,\ V=\epsilon\sqrt{1-a}\,v$，$a\sim\mathrm{Beta}(1/2,1/2)$、均匀圆方向 $v$ 和公平号 $\epsilon$ 独立。$x=1$ 的站还乘同站因子 $e^{\beta(2a-1)}$。其余权按每条右侧边、每个颜色、$U,V$ 两类分别展开 $e^{2\beta W_y^c W_{y'}^c}$。所有单点单项式积分非负。

在 $C_L(n)$ 的一项中固定两个点积各自所用的颜色。于 $t=0,n$ 分别从 $(1,0,t)$ 到 $(L+1,0,t)$ 走直路。把该项改为 $C_0(n)$ 的一项，外腿颜色不动，每条路上每条边将该颜色的 $U$ 和 $V$ 次数各加一。固定颜色标签后可逆减回，故没有重复计数。两远端的单项式不变，路上其余每站多乘
$$
               (U^c)^2(V^c)^2=a(1-a)v_c^4 .
$$
若本站原总次数为 $d$ 且积分非零，积分比至少为 $c_\beta(4+d)^{-4}$。确实，令原 $U,V$ 次数为 $p,q$，两种颜色次数为 $d_1,d_2$，均为偶数。去掉站因子后，两个比值分别为
$$
 \frac{(p+1)(q+1)}{(d+2)(d+4)},\qquad
 \frac{(d_c+1)(d_c+3)}{(d+2)(d+4)} .
$$
放回站因子至多损失 $e^{-2\beta}$ 的乘数。每次增加一条边幂另付 $2\beta/(k+1)$，$k$ 是该类原次数。

在两条路所有站相邻的全部边幂都不超过 $n$ 时，$d\le24n+2$，故归一权的比至少为 $c_{\beta,L}(1+n)^{-12L}$。对其余项，在原和里限制某一指定幂 $k>n$，把其它所有幂求回指数，再取模。除以原配分，因 $|F_L|\le1$、$|W^c|\le1$，损失至多 $e^{2\beta}\sum_{k>n}(2\beta)^k/k!$。有限并集与非负性给出
$$
 C_L(n)\le C_{\beta,L}(1+n)^{12L} C_0(n)
             + C_{\beta,L}\sum_{k>n}(2\beta)^k/k! .
$$
这在自由盒耗尽后仍成立。尾和的 $n$ 次根趋零，$C_L$ 又是正转移矩，故有 (3)。

## 从弦的无限分离得到阈值

由 (3) 和 $C_L(0)\le1$，对所有 $L,n\ge1$ 有 $C_L(n)\le r^n$，其中已不含路径代价。**先固定 $n$，再令 $L\to\infty$**。展开两正弦，以左侧两自旋和右侧两自旋为两组。跨组配对含趋于零的 $G$，同侧二点为 $\delta_{ab}g(n)/2$，故
$$
 \tfrac12 g(n)^2=\lim_{L\to\infty} C_L(n)\le r^n .
$$
让 $n\to\infty$ 即得 $e^{-2m}\le r$。结合 (2) 证明切向等号。这一证明没有对 $L$ 随格距趋于无穷时的单键谱权给出下界。

## 双散度与法向分量

若 $m>0$，设 $D_{ij}(y)=\langle j_i(0)j_j(y)\rangle$，$\Delta_i$ 为中心二差。对任意 $n\ge2$ 有
$$
 \Delta_x \sum_{z\in\mathbb Z}D_{xx}(x,z,n)
     =\Delta_t \sum_{z\in\mathbb Z}D_{tt}(x,z,n).                 \tag{4}
$$
事实上令
$$
 K_{ij}(y)=\delta_{ij}\mathbf1_{y=0}\,\beta
               \langle s_0\cdot s_{e_i}\rangle-D_{ij}(y).
$$
它是加实键相位时的负对数配分 Hessian。梯度相位经角变量代换消失，故两槽各有一次散度为零。对第二坐标求和后，分别对第二槽固定 $i=x$、第一槽固定 $j=t$ 使用散度，两式的非对角项同为 $K_{xt}$ 的一阶差。再沿 $x$、$t$ 分别补另一槽差分，消去混合项，因两槽作用在位移上的差分相反，便得 $\Delta_x\sum_z K_{xx}=\Delta_t\sum_z K_{tt}$。这也可先对有限支撑相位求导，再取自由极限。$n\ge2$ 时接触项消失。上述求和均由
$$
              |D_{ii}(y)|\le C_\beta e^{-2m(|y|_\infty-1)}
$$
保证，所用的仍是跨组配对。

令 $f_n(x)=\sum_z D_{xx}(x,z,n)$。同缝折叠正性给 $T(n)\le f_n(0)$。因 $f_n$ 指数减小，$\Delta_x|x|=2\mathbf1_{x=0}$ 与 (4) 给
$$
 T(n)\le \tfrac12\sum_{x,z}|x|\,\Delta_t D_{tt}(x,z,n).
$$
对所有横向位移有 $|D_{tt}(x,z,k)|\le N(k)$，由正转移的 $A^{k-1}$ 内积及横移酉性。设法向指数率大于 $2m$，取 $\lambda>2m$ 严格小于该率。上和在 $|x|,|z|\le2n$ 内至多为 $C_{\lambda,\beta} n^3 e^{-\lambda n}$，盒外至多为 $C_\beta (1+n)^3 e^{-4mn}$。这与切向指数率等于 $2m$ 矛盾。临界时直接用[法向下界 (1)](../../../ising-to-o-n/work/ward/lower.md#结论)和 $N(n)\le\beta^2$。两种指数率均有限，由正转移矩表示即得各 $n\ge1$ 严格正。

## 沿格距列保留的方向

取任意 $R\to\infty$ 和 $0<\beta_R<\beta_\chi$，写 $R m(\beta_R)\to\mu>0$。由 (2)，任意两个正时间的反号偶、零均值局部读数 $B_R,D_R$ 满足
$$
 |(B_R,A_R^{\lfloor Ru\rfloor}D_R)|
 \le e^{-2m(\beta_R)\lfloor Ru\rfloor}\|B_R\|\,\|D_R\|,\qquad u\ge0. \tag{5}
$$
此处范数是反射范数。只需两端各留一段固定正物理空带后该范数有界，即可把额外间隔 $u$ 的 $e^{-2\mu u}$ 上界传给任一共同聚点。取 $B_R=D_R$ 时更有相对于初值的同一不等式。例如只要 $R^4 T_R(\lfloor dR\rfloor)$、$R^4 N_R(\lfloor dR\rfloor)$ 对给定 $d>0$ 有界，后续同方向的分离流不再付格距幂损失。对任何实 $u\ge0$ 直接用正测度矩，指数因子由两整数距离的差决定，法向少一格的平移相消。

因此有限温度的恰当比较量是有质量磁场的单荷率与中性流率，二者在原格的比例是 $1:2$。在连续极限，若只有 (5)，最慢部分的谱权仍可能消失，故只能断言所保留的中性率至少为 $2\mu$。另要比较的是物理磁场本身的可见率。
