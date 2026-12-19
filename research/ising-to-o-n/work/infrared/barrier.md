# 高斯磁场极限排斥正的剩余刚度

## 结论和输入

固定三维最近邻铁磁 XY 模型。零场取无限体积自由态。设 $s_x=(\cos\theta_x,\sin\theta_x)$，实角流用
$j_{uv}=\beta\det(s_u,s_v)$，格点的体积归一磁场和角流记为

$$
 \Phi_R(f)=R^{-5/2}\sum_x f(x/R)s_x,\qquad
 j_R(a)=R^{-3/2}\sum_{x,i}a_i((x+e_i/2)/R)\,j_{x,x+e_i}.
$$

以下使用坐标 $(t,z)\in\mathbb R\times\mathbb R^2$，$t$ 是第零坐标。以 $\rho$ 表示[相位曲率的零动量系数](stiffness.md)。本页证明在如下三个输入下必有 $\rho=0$。

* 自旋二点 $G(x)=\langle s_0\cdot s_x\rangle\le C/(1+|x|)$，格点各阶自旋有[逐颜色 Wick 上界](../os/cluster.md)。沿所考察序列，$\Phi_R$ 在光滑紧支测试函数上按所有有限阶矩趋于两分量独立的高斯自由场 $\Phi$，单分量协方差 $k(x)=c/(4\pi|x|)$，$c>0$。
* 无接触的角流二点有[空间主项](stiffness.md)，即
  $$
  \langle j_{0,e_i}j_{x,x+e_j}\rangle
  =-\frac{\rho}{4\pi}\left(\frac{3x_i x_j}{|x|^5}
                 -\frac{\delta_{ij}}{|x|^3}\right)+o(|x|^{-3}).
  $$
* 对两个光滑紧支向量场 $a,b$ 和有限个光滑磁窗的多项式 $P$，有[两次角流的解耦](../continuity/decouple.md)
  $$
  \operatorname{Cov}(j_R(a)j_R(b),P(\Phi_R))\longrightarrow0.                \tag{1}
  $$
  实际只在两流支撑互离、且都与磁窗支撑有正距离时需要此式。

在 $\beta=\beta_\chi$，若 $\rho>0$，则由[折叠平面和](plane.md#对零动量刚度的后果)有 $\liminf rG(r e_0)>0$。由[磁场红外二分](../os/vector/infrared.md)，第一项此时自动成立。因此以上推导及其引用的研究证明一并成立时，可排除临界点的正刚度，包括磁场仍有原归一化高斯自由场极限的情形。这个结论没有排除 $\rho=0$ 而原归一化磁场仍为非零高斯自由场。也没有给出临界刚度趋零的一次幂速率。

核心是将反射正性的角流配对不等式乘以一种非负的镜像权。这个权在极限中只改变远离两流的一道区域内的高斯质量项，不改变两流的归一化配对。以下给出两种选权。采用两角之和可使角变分作用于权的项在格点上精确为零。采用点积也可行，须另控该项。各步都先在固定物理区域中缩小格距，再调连续测试，不交换这两个极限。

## 折叠以及带权变分

在格点上取反射 $\vartheta(t,z)=(1-t,z)$，以 $t\ge1$ 为正侧，记 $s_x^+=s_x,\ s_x^-=s_{\vartheta x}$，以及

$$
 U_x=(s_x^++s_x^-)/2,\qquad
 V_x=-J(s_x^+-s_x^-)/2,\qquad J(u_1,u_2)=(-u_2,u_1).
$$

镜面键 $b=(\vartheta x,x)$ 取从负侧到正侧的方向，故 $j_b=2\beta U_x\cdot V_x$。先在对称有限自由盒工作。记

$$
 r_y=s_y^+\cdot s_y^-=2|U_y|^2-1,\qquad
 \mathcal D=\tfrac12\sum_{y\text{ 正侧}}
       (\partial_{\theta_y}-\partial_{\theta_{\vartheta y}}).
$$

令 $W$ 是任意有限个 $U_y,V_y$ 的坐标平方的非负有界光滑函数。由[折叠坐标的正性](../ising-iii/current.md#有限盒中的正性与总和)，对两端均在正侧的 $e=(x,x')$，

$$
 \langle j_b(U_x\cdot V_{x'})W\rangle\ge0,\qquad
 \langle j_b(V_x\cdot U_{x'})W\rangle\ge0.
$$

确实在独立先验下，$U,V$ 是同一个圆方向 $n$ 分别乘固定长度及另一个独立公平符号 $\epsilon$。给定所有 $|U|,|n_1|,|n_2|$ 后，两坐标的符号和 $\epsilon$ 仍为独立公平符号，各点独立。边指数按坐标幂展开后，所有相关单项式均有非负积分。权 $W$ 在此条件下是非负常数，不要求作正系数幂展开。尤其允许 $W$ 取为以下读数的非负光滑函数，

$$
 b_y=\cos(\theta_y+\theta_{\vartheta y})
 = (U_y^1)^2-(U_y^2)^2+(V_y^1)^2-(V_y^2)^2,\qquad \mathcal D b_y=0 .
$$

$W$ 对镜像不变，$j_b$ 反号，而 $j_e$ 的镜像奇部是 $\beta(U_x\cdot V_{x'}-V_x\cdot U_{x'})$。所以

$$
 |\langle j_b j_e W\rangle|\le\beta\langle j_b O_e W\rangle,\qquad
 O_e=U_x\cdot V_{x'}+V_x\cdot U_{x'} .
$$

记 $D_e=\mathcal D O_e$，直接展开得

$$
 \begin{aligned}
 O_e&=\tfrac12\{\det(s_x^-,s_{x'}^+)+\det(s_{x'}^-,s_x^+)\},\\
 D_e&=\tfrac12\{s_x^-\cdot s_{x'}^+ + s_{x'}^-\cdot s_x^+\}.
 \end{aligned}                                                              \tag{2}
$$

事实上 $\mathcal D U=-V/2,\ \mathcal D V=U/2$，$\mathcal D r_y=-\det(s_y^-,s_y^+)$。若 Gibbs 密度为 $e^H/Z$，则 $\mathcal D H=-\sum_b j_b$。故对镜面键求和的上界为
$\beta\langle D_e W+O_e\mathcal D W\rangle$。

取光滑非负非零 $a$ 支在以 $(2,0,0)$ 为中心、半径 $1/8$ 的球中，取 $0\le\xi\le1$ 光滑非零，支在横向半径 $1/8$ 内。令 $e$ 取正时间方向，以 $x_e$ 记边中点，定义

$$
 A_R=j_R(a e_0),\quad
 B_R=R^{-1/2}\sum_z \xi(z/R)j_{(0,z),(1,z)},\quad
 (O_R,D_R)=R^{-2}\sum_e a(x_e/R)(O_e,D_e).
$$

用有限盒的非负性先将 $B_R$ 中的权放大至全镜面的一，再作上面的分部积分。取无限体积自由极限，对于固定 $R$ 右侧仅需局部读数。得到

$$
 \boxed{\displaystyle
 |\langle B_R A_R W\rangle|
    \le\beta\,\langle D_R W+O_R\mathcal D W\rangle .}                         \tag{3}
$$

不需要假定无限镜面的和绝对收敛。稍后取 $W$ 只依赖于物理位置在 $a$ 支撑外面、与之分离的一圈镜像对。

## 镜面层的精确替换

不假设 $B_R$ 的二阶矩有界。取实光滑函数 $l$，在原点附近为一，支于 $(-1/2,1/2)$。令
$\phi_R(t,z)=\mathbf1_{t\ge1}l(t/R)\xi(z/R)$。对于不依赖 $|t|\le R/2+2$ 内自旋的任意有界光滑观测 $P$，格点角变分给
$\langle\sum_e\nabla_e\phi_R\, j_e\,P\rangle=0$，此处差分为终点减起点。故在 (3) 左侧以及去掉 $W$ 的同一配对中，可以将 $B_R$ 精确换成

$$
 \widetilde B_R=-R^{-1/2}
   \sum_e (\nabla_e\phi_R-\mathbf1_{e\text{ 穿镜面}}\xi(z_e/R))\,j_e .       \tag{4}
$$

括号内的跳跃被完全减掉。按 $j_R$ 的归一化，剩下的测试一致有界，支于固定紧集，除零层附近外收敛到 $-\mathbf1_{t>0}\nabla(l(t)\xi(z))$。其离散 $L^2$ 范数采用每格 $R^{-3}$ 的体积权，可由同一薄带内的光滑紧支测试以任意精度逼近。

这里用到对任意实格点边系数 $f_e$ 的次高斯界

$$
 \langle e^{\sum f_e j_e}\rangle\le
       \exp\left(\tfrac\beta2\sum f_e^2\right).                               \tag{5}
$$

的确，每边把 $\beta\cos u+\beta f_e\sin u$ 写成强度 $\beta\sqrt{1+f_e^2}$ 的实相位余弦。去掉相位只增大配分，见整数流展开；强度增量至多 $\beta f_e^2/2$。因此光滑替换在任意固定有限阶矩中成立，且 $\|A_R\widetilde B_R\|_2$ 一致有界。由 (1) 得到：若 $W_R$ 一致有界，且能在 $L^2$ 意义下先取 $R$ 的上极限、再由固定有限个远处磁窗的多项式以任意精度逼近，则

$$
 \langle B_R A_R W_R\rangle
 -\langle B_R A_R\rangle\langle W_R\rangle \longrightarrow0.                   \tag{6}
$$

最后，由角流二点的空间主项，

$$
 \lim_{R\to\infty}\langle B_R A_R\rangle=-\rho\,c_{a,\xi},
\quad
 c_{a,\xi}=\frac1{4\pi}\int
 a(t,y)\xi(z)\frac{2t^2-|y-z|^2}{(t^2+|y-z|^2)^{5/2}}\,dt\,d^2y\,d^2z>0 .
                                                                                \tag{7}
$$

支撑条件使被积核严格为正，且两组边不可能重合。

## 镜像二次积的极限

以下在连续半空间使用反射 $\theta(t,z)=(-t,z)$。令 $X(y)=\Phi(y)$、$Y(y)=\Phi(\theta y)$，在离镜面有正距离的开正半空间定义

$$
 D(y)=Y(y)\cdot X(y),\qquad O(y)=\det(Y(y),X(y)).
$$

二者按在 $y$ 上积分的二次高斯变量理解，可分别先平滑两因子再以 $L^2$ 取极限。因为同侧核为 $k(y-y')$，平方在三维局部可积，异侧核 $k(y-\theta y')$ 在所用紧集对上有界。定义格点泛函

$$
 D_R^0(f)=R^{-2}\sum_{y\text{ 正侧}} f(y/R) r_y,\qquad
 O_R^0(f)=R^{-2}\sum_{y\text{ 正侧}} f(y/R)\det(s_y^-,s_y^+).
$$

对任意固定光滑紧支测试取有限个上述泛函，连同 (2) 的 $D_R,O_R$ 及普通磁窗，有

$$
 (D_R^0(f),O_R^0(f),D_R,O_R)\ \longrightarrow\
 (D(f),O(f),D(a),O(a)).                                                     \tag{8}
$$

这里包括按分布和全部固定阶混合矩的收敛，且每个格点二次积都可由原磁窗的二次多项式在任意固定 $L^p$ 中按 (6) 的次序逼近。对紧支区域只要求离镜面有正距离，(6) 中要逼近的 $W_R$ 另要求与两流分离。

**逐点读数。** 说明从普通磁窗到 (8) 的必要步骤。对 $m$ 个互异物理点，若它们沿三个方向

$$
 v=e_0,\ e_0+e_1,\ e_0+e_2
$$

的各个投影均两两不等，则 $R^{m/2}$ 倍的格点自旋 $m$ 点函数，在这些位置附近局部一致收敛到高斯矩密度，允许有界格步的位置扰动。为证，对每个 $v$ 将点按投影排好。任取两组相邻投影之间的一刀，平移右侧整组一步 $v$，有

$$
 |\Delta_{\rm 右组,v}\langle\prod_{\ell=1}^m s_{x_\ell}^{i_\ell}\rangle|
            \le C_m R^{-m/2-1}.                                             \tag{9}
$$

常数允许依赖当前物理位置的最小投影间隙。具体地，在间隙中心附近取过格点的法向镜面，将两侧各向内移 $l\asymp R$ 步 $v$，步数取足够小的固定比例，仍留出正比例的间隙。对折后的两组乘积分别记为 $F,G$，沿正法向取[反射正压缩](decay.md#空间正则化) $T$。原配对为 $(F,T^{2l}G)$，差分插入 $T-1$ 用 $\|(1-T)T^{2l}\|\le C/l$。每个反射平方范数都只含相互间距 $\gtrsim R$ 的点，故 Wick 和点态上界给 $\|F\|\lesssim R^{-m_-/2}$、$\|G\|\lesssim R^{-m_+/2}$，其中 $m_\pm$ 是两组点数。于是有 (9)。

两次这样的组平移相减可只移动一个点，整组平移用平移不变性。三个法向组成整格基，故得所需等度连续性。局部极限由普通磁窗的矩唯一确定。每一个镜像对的两个投影在上述任意一个方向都是不同的，多个独立积分位置之间的平局只占零测集。这就足够用于下述积分，无需对所有特殊共面点配置宣称逐点结论。

**积分和逼近。** 展开镜像二次积的乘积，其两条腿在正负半空间各一，允许任一腿有有界个位格步平移。对固定阶数，Wick 每项的缩放后二点因子受 $C/|x-y|$ 控制，跨半空间的因子受常数控制。把每个二次积的两腿归入同一个积分变量后，各变量之间的图度数至多二。每一条边的核在紧集上有统一的 Hilbert–Schmidt 界。链用算子范数和端点常函数范数，圈用两个 Hilbert–Schmidt 范数和其余算子范数即可估计，二重边也允许。因此可逐项积分。更直接地，把格点和写成分片常数积分，带有界偏移的缩放因子由 $CR/(1+|\lfloor Rx\rfloor-\lfloor Ry\rfloor|)$ 的常数倍控制，继而由 $C'/|x-y|$ 控制。混入普通磁窗时，对应变量度数仅为一。支配收敛及 (9) 给出全部所述混合矩的极限。

将二次积的两个因子分别在物理尺度 $\epsilon$ 平滑，并用有限 Riemann 和逼近连续测试。固定平滑和求和参数后即为有限磁窗二次多项式。对格点原变量与此多项式之差，任意固定正偶阶矩的极限等于高斯一侧同样差的矩，由刚证的混合矩收敛。高斯二次积的平滑逼近在 $L^2$ 中收敛，因局部平方可积核的平移在 $L^2$ 中连续。高斯有限阶混沌的高阶矩亦随之收敛，可直接由 Wick 展开中有限个 Hilbert–Schmidt 核的收缩得到。这证明所需的任意有限阶逼近，并用普通磁窗的联合分布收敛得到 (8)，无需假设任意多项式由其矩确定。

## 从允许的权恢复两侧质量

令 $v\ge0$ 光滑，支在以 $(2,0,0)$ 为中心、内半径 $1/4$、外半径 $3/4$ 的球壳内，在半径 $[3/8,5/8]$ 上严格为正。这一支撑和它的镜像均与 $A_R$ 和 (4) 的支撑保持固定物理间隙。定义

$$
 S(v)=\int v(y)\big(:|X(y)|^2:+:|Y(y)|^2:\big)\,dy .
$$

正规序表示扣除平滑后的自收缩再取极限。下面同时恢复 $S(v)$ 和它对相对角变分为零的事实。这个步骤借鉴[由重叠恢复 Wick 平方](../dimer-hit/square.md)的局部乘积；此处两个半空间并不独立，而且有两个磁分量。

取光滑非负的单位质量近似恒等核 $\eta_\epsilon(y)=\epsilon^{-3}\eta(y/\epsilon)$，$\eta$ 支在单位球，对应的 $D,O$ 平滑记为 $D_\epsilon,O_\epsilon$。另外设 $B=Y^1 X^1-Y^2 X^2$，其平滑记为 $B_\epsilon$，格点近似为 $R^{-2}\sum_y f(y/R)b_y$。它同样满足 (8) 的联合收敛及多项式逼近，因其中每项仍恰有一正一负两条镜像腿。令
$$
 L_\epsilon=\iint \eta_\epsilon(x)\eta_\epsilon(y)k(x-y)\,dx\,dy
            = L_1/\epsilon,
$$
以及
$$
 S_\epsilon=\frac1{L_\epsilon}\int v(y)
       [D_\epsilon(y)^2-\mathbb E D_\epsilon(y)^2]\,dy,
 \qquad
 Z_\epsilon=-\frac{2}{L_\epsilon}\int v(y) D_\epsilon(y) O_\epsilon(y)\,dy .
$$

上式给出点积选权。更简便的两角和选权用 $B_\epsilon$ 替换 $S_\epsilon$ 定义中的 $D_\epsilon$，并取 $Z_\epsilon=0$。两套定义均满足下式。

有

$$
 S_\epsilon\ \longrightarrow\ S(v),\qquad
 Z_\epsilon\ \longrightarrow\ 0\qquad\text{于 }L^2.                          \tag{10}
$$

在高斯 Wick 展开中，零阶项已从第一式扣掉，第二式由内部反射为零。只收缩一对时，两侧之间的收缩核一致有界，除以 $L_\epsilon$ 后在 $L^2$ 中趋零。这些余下二阶项的范数一致有界，因为两条跨越两个积分位置的二点因子的乘积可以在位置积分中用 Cauchy–Schwarz，平移后的 $|x|^{-1}$ 核在固定紧集上有统一 $L^2$ 界。若收缩的是同侧的一对，所得权 $k(x-y)\eta_\epsilon(x)\eta_\epsilon(y)/L_\epsilon$ 质量一并集中到零，另一侧留下的二阶项按前面的平移连续性收敛。对 $S_\epsilon$ 这两项恰为两侧的正规序平方，系数各一。对 $Z_\epsilon$ 留下的是反对称矩阵与同一侧自旋二次积的收缩，因此为零。

对两角和选权，同侧收缩的两个颜色符号必相同，乘积仍为一，故所得 $S(v)$ 完全相同。剩余四阶项的平方范数只含四对跨过两个中心 $y,y'$ 的收缩。在 $|y-y'|\ge4\epsilon$ 时其核绝对值至多 $C|y-y'|^{-4}$。在更小距离时按 $\epsilon$ 放缩，绝对值至多 $C\epsilon^{-4}$。后一界在平滑变量上积分后成立，理由是四个平滑变量各出现两次，奇异因子的图仍由链、圈组成，单位球上 $|x-y|^{-1}$ 的 Hilbert–Schmidt 界统一适用。故平方范数至多
$$
 C L_\epsilon^{-2}\left(\epsilon^{-4}\epsilon^3+
              \int_{4\epsilon}^C r^{-4}r^2\,dr\right)=O(\epsilon).
$$
这证明 (10)，并可用相同的有限阶混沌界提高到任一固定有限阶矩。

取非负光滑有界函数 $\psi$，一阶和二阶导数有界。为在格点上使用它，将 $S_\epsilon$ 的积分先用有限个正权 Riemann 和逼近，平滑 $D_\epsilon(y)$ 替换成 $D_R^0(\eta_\epsilon(y-\cdot))$，两角和选权同样替换 $B_\epsilon$，扣除的常数仍取高斯读数。记所得变量 $S_{R,\epsilon,N}$，其中 $N$ 表示积分网格的细化。则 $W_R=\psi(S_{R,\epsilon,N})$ 只依赖允许的坐标平方，且

$$
 \mathcal D W_R=\psi'(S_{R,\epsilon,N})\,Z_{R,\epsilon,N},
$$

$Z_{R,\epsilon,N}$ 恰由 $Z_\epsilon$ 作同样的平滑读数替换和求和，因为 $\mathcal D D_R^0(f)=-O_R^0(f)$，两角和选权则 $\mathcal D b_y=0$。取 $\epsilon$ 足够小，使上述局域支撑条件始终成立。

固定 $\epsilon,N$ 时，(8) 保证 $W_R$ 可用有限个磁窗的多项式按 (6) 的要求逼近。为详述最后一步，先将 $S_{R,\epsilon,N}$ 中的每个二次积用有限个磁窗逼近。多项式乘积用 (8) 的高阶矩逼近和 Hölder，随后 $\psi$ 用有界导数。对得到的有限维有界连续函数，用多项式在极限高斯向量的 $L^2$ 中逼近。退化时先限制到支撑子空间。多项式在高斯 $L^2$ 中稠密，例如若某个 $L^2$ 函数正交于所有多项式，其乘高斯密度的 Fourier 变换为整函数且在零点全部导数消失。固定最后这个多项式后，由有限维分布收敛和高阶矩一致有界，格点误差二次矩收敛到极限二次矩。因此 (6) 确实适用，不必把 $\psi$ 本身展开成正系数多项式。

把 $W_R$ 代入 (3)，依次令 $R\to\infty$、$N\to\infty$。左侧用 (6)、(7)，右侧用 (8) 和一致可积性，得
$$
 \rho c_{a,\xi}\,\mathbb E\psi(S_\epsilon)
 \ \le\ \beta\,\mathbb E\big[D(a)\psi(S_\epsilon)
                     + O(a)\psi'(S_\epsilon)Z_\epsilon\big].
$$

固定平滑下 Riemann 和的极限在所有有限阶矩中成立，因高斯平滑变量连续依赖中心且紧集上各阶矩有界。最后由 (10) 及 $\psi'$ 有界，第二项趋零，故

$$
 \boxed{\quad
 \rho c_{a,\xi}\,\mathbb E\psi(S(v))
 \ \le\ \beta\,\mathbb E[D(a)\psi(S(v))].
 \quad}                                                                       \tag{11}
$$

这里既利用了格点的非负权，也利用了权的角变分。若仅在高斯极限知道 $S(v)$ 对独立旋转不变，并不能直接删去 (3) 的最后一项。

## 高斯质量层截断传播

在全空间定义 $V(y)=v(y)+v(\theta y)$，其中 $v$ 在正半空间以外延拓为零。则 $S(v)=\sum_{i=1}^2:((\Phi^i)^2):(V)$。对每个固定 $\lambda>0$，$e^{-\lambda S(v)}$ 有全部正阶矩，且按此权归一化后两个磁分量仍为独立的高斯场，协方差是

$$
 G_\lambda=(-c^{-1}\Delta+2\lambda V)^{-1}.                                \tag{12}
$$

为说明无穷体积中的含义，令 $G=(-c^{-1}\Delta)^{-1}$，取 $A=\sqrt V G\sqrt V$ 为 $L^2$ 上的非负 Hilbert–Schmidt 算子。对任一分量，正规序平方可在其本征基中写成 $\sum_\ell \sigma_\ell(Z_\ell^2-1)$，其中 $\sigma_\ell$ 为本征值，$Z_\ell$ 为独立标准正态。级数在 $L^2$ 中收敛，每个有限截断的参数 $\gamma>0$ 的负指数矩为
$\prod_\ell e^{\gamma\sigma_\ell}(1+2\gamma\sigma_\ell)^{-1/2}$，对固定 $\gamma$ 一致有界，因为 $\sum\sigma_\ell^2<\infty$。同时使用更大的 $\gamma$ 可传递极限。有限维高斯积分给出协方差
$$
 G-2\lambda G\sqrt V(1+2\lambda A)^{-1}\sqrt V G ,
$$
对紧支光滑测试取极限即 (12)，也可直接代入分布方程验证。可见 (11) 中可取 $\psi(s)=e^{-\lambda s}$，例如先乘从 $s\le-M-1$ 的零到 $s\ge-M$ 的一的光滑截断，再令 $M\to\infty$，右侧用 $D(a)\in L^2$ 和指数二阶矩。

令 $\mathbb E_\lambda$ 表示归一化后的期望。证明
$$
 \mathbb E_\lambda D(a)\longrightarrow0\qquad(\lambda\to\infty).             \tag{13}
$$

取球对称光滑概率密度 $q$，支在半径 $1/32$ 内，记 $q_y=q(\cdot-y)$。对 $y$ 在 $a$ 支撑上，$q_y$ 和 $q_{\theta y}$ 分别在左右两个壳的内球中。均值性质给

$$
 \mathbb E_\lambda D(a)=2\int a(y)\langle q_y,G_\lambda q_{\theta y}\rangle\,dy.
$$

确实 (12) 的核在上述两内球的乘积中对两变量分别调和，这也可对显式的两项逐项用 Newton 核的均值性质。选更小的球对称平滑得到完全相同的右端；平滑二次积在原律下的 $L^2$ 收敛和权的二阶矩保证等式传到 $D(a)$。

对固定 $y$，$u_\lambda=G_\lambda q_{\theta y}$ 在齐次能量空间 $\dot H^1(\mathbb R^3)$ 满足
$$
 c^{-1}\|\nabla u_\lambda\|_2^2+2\lambda\int V u_\lambda^2
   =\langle q_{\theta y},u_\lambda\rangle
   \le C_q\|\nabla u_\lambda\|_2 .
$$
最后由 Sobolev 不等式。故任意弱子列极限在 $V>0$ 的区域为零。取一个支在正侧球内的光滑截断，在内球为一，梯度位于 $V>0$ 的完整球壳中。对极限函数乘这个截断的平方作为弱方程的测试，势项中测试函数乘 $V$ 处处为零，右侧也为零。由弱收敛可知极限函数在该截断为一处的梯度为零，且在截断的过渡带本身为零，故内球中为零。于是 $\langle q_y,G_\lambda q_{\theta y}\rangle\to0$。能量界与 $y$ 无关，支配收敛得 (13)。

将 (11) 的指数权版本除以权的期望，再令 $\lambda\to\infty$，得 $\rho c_{a,\xi}\le0$。由 (7) 及 $\rho\ge0$，即得 $\rho=0$。
