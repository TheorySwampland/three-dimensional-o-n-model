# 镜面线性预测的损失与逆谱的逐坐标曲率

**研究推导，待复核。** 考察 [Guochen Wang，2612.02303v2，§§5–8](https://hexagonmath.org/pdf/2612.02303v2) 的 Ising 路线。下文对球面模型只用一个固定正窗。允许二点有纯接触极限，允许法向频率积分发散，不需要先证明该文 (5.8) 的严格超线性增长。一个额外的结论是在逐尺度趋于牛顿核的分支上也能计入线性预测的损失。这部分只用二点。最后用局部旋转把损失精确写成原图的反对称截断四点之和。三、四分量还能在固定物理厚度的带内平均，见 (15)–(16)。

## 结论

在 [本轮单位](../README.md) 的三维零场最近邻铁磁单位球面模型中，固定有限 $N\ge3$。取偶周期点积磁化率 $\chi_L$ 的端点
$$
 \beta_*=\inf\{\beta>0:\sup_{L\ge4,\ L\ {\rm even}}\chi_L(\beta)=\infty\}
$$
及该点的周期热力学极限 $\nu$，用[端点构造](../../../continuity/endpoint.md)和[选态唯一性](../../../continuity/sphere.md)。不涉及自发磁化起点。取 $S_x=\sqrt2\,s_x^1$，$G(x)=\nu(S_0S_x)$ 与复坐标 $z=s^1+\mathrm i s^2$ 的 $\nu(z_0\bar z_x)$ 相同。令
$$
 X_R=\sum_{[-R,R]^3\cap\mathbb Z^3}G(x),\qquad
 U_R=\frac1{\sqrt{R^3 X_R}}\sum_{n\in\mathbb Z,\,y\in\mathbb Z^2}
             b(n/R)c(y/R)S_{(n,y)} .
$$
固定非零非负 $b\in C_c^\infty((1,2))$，$c\in C_c^\infty(\{|y|<1/100\})$。小支撑只为使横向 Fourier 变换在后面一个固定频盒上远离零。记 $\theta$ 为 $n\mapsto -n$，$P$ 为给定 $n=0$ 整层真自旋的条件期望，$L$ 为投到该层所有单点坐标闭线性张成的正交投影。写
$$
 D_R=\|(P-L)U_R\|_2^2=
 \langle U_R,\theta U_R\rangle-\|LU_R\|_2^2 .
 \tag{1}
$$
等式来自[整层 Markov 性](../../../ising-ii/plane.md)，两侧给定平面后独立同律。由内部对称，线性部分只要第一色。

取 $R_j=2^j$。有以下结论，均不用四点满足 Wick 等式的反设 W。

* 若 $D_{R_j}\to0$，则按 $X_{R_j}$ 定标的位移测度收敛到单位立方体质量为一的牛顿核，$X_{2R_j}/X_{R_j}\to4$。并且对所有 $n>m$ 充分大，
  $$
   \left|\log\frac{X_{R_n}/R_n^2}{X_{R_m}/R_m^2}\right|
       \le C+C\sum_{j=m}^n D_{R_j}.                         \tag{2}
  $$
* 因而用仓内[一般分量的红外消失](../alternative.md)及[三、四分量的严格幂](../../summable/strict.md)分别得到
  $$
   \boxed{\displaystyle
    \sum_{j\ge1}D_{R_j}=\infty\quad(N\ge3),\qquad
    \limsup_{j\to\infty}D_{R_j}>0\quad(N=3,4).}                \tag{3}
  $$
  第二个推论对任一 $\liminf_j\log X_{R_j}/\log R_j<2$ 的情形都成立。第一条若损失不趋零则直接成立，若趋零则用 (2) 和 $X_R/R^2\to0$。

这和[用整个过去线性预测的秩](../../spectrum/rank.md)有两点区别。这里观测的自旋仅在一层，且只用一个源。换来的是对一般分量的结论，不要求没有纯接触子列或已经知道幂指数。若 W 成立，[真平面的条件律](../../positive/mirror.md)允许 $PU_R$ 的高斯极限携带额外信息，不能据此令 $D_R\to0$。

## 一个正窗排除混合质量

采用 Fourier 规范 $d^*p=dp/(2\pi)^d$。用[离轴谱的条件一维分解和比较](../../../infrared/sharpness/extension.md#条件一维谱)于 $S$，其前提由[端点构造](../../../continuity/endpoint.md)满足。记格点谱密度为 $\widehat G$。在中心周期 $[-\pi R,\pi R]^3$ 写
$$
      W_R(p)=\widehat G(p/R)/X_R,\qquad
      W_R(p)\lesssim 1+|p|^{-2}.                             \tag{4}
$$
上界由坐标单调、轴谱 $F(1/R)\asymp X_R$ 和 $t^2F(t)$ 不减得到。对所有坐标不为零的紧集，比值界
$f(\omega',q)\le f(\omega,q)\le(\omega'/\omega)^2f(\omega',q)$，$0<\omega\le\omega'<\pi$，给出局部等度连续。在任意二点收敛子列上，(4) 在该开集局部一致收敛到
$$
 W(p)=\phi(|p|^2),\qquad
 \phi(v)=a+\int_{[0,\infty)}\frac{\mu(d\lambda)}{v+\lambda},
 \quad a\ge0,\qquad \int\frac{\mu(d\lambda)}{1+\lambda}<\infty .
 \tag{5}
$$

说明此处不要求格点 XY 的单调性。位移测度 $X_R^{-1}\sum_xG(x)\delta_{x/R}$ 在紧集有界，尾部多项式增长由 $X_T/T^2\lesssim X_R/R^2$ 于 $T\ge R$ 给出。它的极限就是定标协方差的位移测度，空间旋转不变由端点结果给出。测度极限先对卷积测试识别，再用近似恒等核。Fourier 一侧用 (4) 和光滑窗离散变换的任意幂衰减识别。正八分区中取任意固定一对横频 $k$，法向一维谱分解说明 $W_R(s,k)$ 作为 $v=2R^2(1-\cos(s/R))$ 的函数是常数及 $(v+\lambda)^{-1}$ 的正混合。该说法对几乎所有 $k$ 成立即可，取可数个尺度的共同满测集。用 $v=1$ 处的一致界对核 $(1+\lambda)/(v+\lambda)$ 在紧化区间 $[0,\infty]$ 取极限，$\lambda=\infty$ 时核取一。于是 $\phi(s^2+|k|^2)$ 是 $s^2$ 的 Stieltjes 函数。再取这样的 $k\to0$，同一论证给 (5)。这也给出[质量谱表示](../../spectrum/rank.md#从格点轴谱到质量谱)在这里的直接证明。位移极限为
$$
       C(dx)=a\delta_0(dx)+\frac{dx}{4\pi |x|}
                    \int e^{-\sqrt\lambda |x|}\mu(d\lambda).
$$
单位立方体 $[-1,1]^3$ 的边界无质量，所以 $C([-1,1]^3)=1$。

写 $b_R^\wedge(s)=R^{-1}\sum_n b(n/R)e^{-\mathrm i ns/R}$，
$c_R^\wedge(k)=R^{-2}\sum_y c(y/R)e^{-\mathrm i y\cdot k/R}$。投影到平面由逐横频投到法向常数给出，因三角多项式在有限边缘谱测度的平方可积空间稠密。故
$$
  \|LU_R\|^2=\int |c_R^\wedge(k)|^2
    \frac{\big|\int W_R(s,k)b_R^\wedge(s)d^*s\big|^2}
         {\int W_R(s,k)d^*s}\,d^*k,                             \tag{6}
$$
各积分在相应的中心周期。分子内部对几乎每个 $k$ 收敛，分母只用 Fatou 下界。外层由 Cauchy–Schwarz 受 $\int W_R(s,k)|b_R^\wedge(s)c_R^\wedge(k)|^2d^*s$ 支配，后者由 (4) 和离散分部求和有共同可积上界。

记 $s_\lambda=(|k|^2+\lambda)^{1/2}$，$m_k(d\lambda)=\mu(d\lambda)/(2s_\lambda)$，
$B(s)=\int b(t)e^{-st}dt$。因 $b$ 远离零，接触项在分子和镜像协方差中都消失。法向 Fourier 反演和 (1)、(6) 给
$$
 \liminf D_R\ \ge\int|\widehat c(k)|^2\left[
  \int B(s_\lambda)^2\,dm_k-
    \frac{(\int B(s_\lambda)\,dm_k)^2}{K(k)}\right]d^*k,\qquad
 K(k)=\int_{\mathbb R} W(s,k)\,d^*s.                           \tag{7}
$$
这里 $K=\infty$ 时商取零，包括 $a>0$。$a=0$ 时 $K$ 等于 $m_k$ 总质量，允许无穷。式中涉及 $B$ 的积分在 $k\ne0$ 收敛，亦可先截断质量谱再用 (4) 对极限的上界。

若 $\mu\ne0$，则 $B$ 严格正且严格递减，(7) 在 $K=\infty$ 或谱有至少两种质量时严格正。故 $D_R\to0$ 的子列仅可能有两类极限，纯接触，或不带接触的一种 Yukawa 质量（含零质量）。此处只要 (6) 的上极限，不需证明平面迹没有短距附加噪声。

## 排除整列上的接触和正质量

设 $D_{R_j}\to0$。令 $H_R=\sum_xG(x)e^{-|x|^2/(2R^2)}\asymp X_R$，$r_j=H_{2R_j}/H_{R_j}$。沿任一上述收敛子列，$r_j,r_{j+1}$ 的极限是 $H(2)/H(1),H(4)/H(2)$，其中 $H(t)=\int e^{-|x|^2/(2t^2)}C(dx)$。纯接触给 $(1,1)$，牛顿核给 $(4,4)$。单个质量 $m>0$ 时
$$
 H(t)=\text{常数}\ t^2\int_0^\infty u e^{-u^2/2-mtu}\,du.
$$
在归一后的被积密度下，分部积分得对数斜率 $2-mt\,E u=E u^2$，其对 $\log t$ 的导数为 $-mt\,\operatorname{Cov}(u^2,u)<0$。故两个比都在 $(1,4)$，后者严格更小。

这说明 $\limsup(r_{j+1}-r_j)\le0$，且在 $(1,4)$ 内任一紧区间上差的上极限严格负。若上下极限不同，取两者之间的水平，会有无穷多次向上越过，越过时步长趋零，与严格负矛盾。因此 $r_j$ 收敛到 $1$ 或 $4$。前者违反 $H_R\gtrsim X_R\gtrsim R$，故只能是 $4$。现在全部子列都趋向同一牛顿核，$X_{2R_j}/X_{R_j}\to4$。这是[相邻放大判据](../../../large-charge/positiveobstacle.md)在有单质量分类后的一种用法。

## 用预测损失控制逆谱的单坐标二阶导

继续假设 $D_{R_j}\to0$。以下 $R$ 均为二进半径。对 $x=(x_1,x_2,x_3)$ 写
$$
  \omega_R(x_i)=\arccos(1-x_i/(2R^2)),\quad
  F_R(x)=\widehat G(\omega_R(x_1),\omega_R(x_2),\omega_R(x_3))/X_R,
       \qquad h_R(x)=1/F_R(x).
$$
在 $[1/2,17]^3$ 上有一致收敛 $F_R(x)\to c_* /(x_1+x_2+x_3)$，其中 $c_*>0$。取 $I=[1,16]$。本节证明
$$
     \sum_{i=1}^3\int_{I^3}|\partial_i^2 h_R(x)|\,dx\le C D_R .
                                                               \tag{8}
$$
二阶导只要求在几乎每条坐标线上取通常导数。

固定 $k=(R\omega_R(x_2),R\omega_R(x_3))$。格点法向相关的横频 $k/R$ 切片，在距离 $n$ 的核为 $\int u^{|n|}\,d\pi_{k/R}(u)$，$\pi_{k/R}$ 为 $[0,1)$ 上有限正测度。即[条件一维谱](../../../infrared/sharpness/extension.md#条件一维谱)中把横向边缘密度也乘入测度。以下 $\pi$ 只需对几乎处处的横频使用。置
$$
 \begin{aligned}
 M(du)&=(R/X_R)\pi_{k/R}(du),\qquad
 B_R(u)=R^{-1}\sum_{n>0} b(n/R)u^n,\\
 A(u)&=\frac{1-u^2}{R[(1-u)^2+u x_1/R^2]},\qquad
 \xi(u)=\frac{u}{R^2(1-u)^2+u x_1}.
 \end{aligned}
$$
$M$ 依赖 $R,k$。由 (1) 的两项分别在横频展开，
$$
 D_R=\int_{[-\pi R,\pi R]^2}|c_R^\wedge(k)|^2
      \inf_{d\in\mathbb R}\int |B_R(u)-d|^2 M(du)\,d^*k .         \tag{9}
$$
确实镜像项的两层间距为 $n+n'$，给 $B_R^2$，向面上线性投影扣除常数分量。幂次由横向测度换元 $R^{-2}$、两窗求和 $R^6$ 以及单位 $(R^3X_R)^{-1}$ 给出。

对 $x_1$ 的 Poisson 核表示恰为 $F_R=\int A\,dM$。令 $d\eta=A\,dM/F_R$，这是概率测度。因 $A'=-\xi A,\ \xi'=-\xi^2$，有
$$
      \partial_1^2 h_R=-2h_R\operatorname{Var}_\eta\xi .          \tag{10}
$$
在稍大的盒上 $\xi\le2$，故 $|\partial_1^l F_R|\le l!2^l F_R$。用差商先固定步长再缩小，得到 $I^3$ 上一、二阶导也一致收敛（略去横频零测例外）。因此
$$
 E_\eta \xi=-\partial_1 F_R/F_R\longrightarrow (x_1+x_2+x_3)^{-1},
 \qquad E_\eta \xi^2=\partial_1^2 F_R/(2F_R)
             \longrightarrow (x_1+x_2+x_3)^{-2}
$$
均一致成立。写 $E=-R\log u$，允许取无穷。由于
$$
        \xi=\big[x_1+2R^2(\cosh(E/R)-1)\big]^{-1},
$$
有固定 $0<a_0<a_1<\infty$ 使 $J=\{a_0\le E\le a_1\}$ 的 $\eta$ 质量至少 $1/2$。例如先让 $2R^2(\cosh(E/R)-1)$ 落入 $[1,40]$，其余部分上 $\xi$ 与上述极限均值一致隔开，因为 $2\le x_2+x_3\le32$。

对任意 $u'$ 满足 $E'\in[a_0,a_1]$ 及任意 $u$，有
$$
        |\xi(u)-\xi(u')|\le C|B_R(u)-B_R(u')|.                     \tag{11}
$$
在 $[a_0/2,2a_1]$ 内按 $E$ 求导，左侧函数导数一致有界，右侧的 $B_R(e^{-E/R})$ 的负导数一致有正下界，因其一致趋于 $\int t b(t)e^{-Et}dt>0$。在此区间外用单调性和两端留下的间隔。于是用 $\eta$ 独立抽两次，第二次限制在 $J$ 并归一，得
$$
 \operatorname{Var}_\eta\xi
 \le\frac{\iint_{u'\in J}|\xi(u)-\xi(u')|^2\,d\eta(u)d\eta(u')}{\eta(J)}
 \le C\inf_d\int|B_R-d|^2\,dM .
$$
最后用 $d\eta/dM\le C$，因为 $F_R$ 一致远离零，$A$ 在 $u\le1/2$ 有界，另一半由 $2R(1-u)/[R^2(1-u)^2+1/2]$ 控制。此处无须 $M$ 总质量一致有界。

在所取横频范围 $|c_R^\wedge(k)|$ 一致远离零，且 $(x_2,x_3)\mapsto k$ 的 Jacobian 一致有正上下界。由 (9)–(11) 得到 (8) 的第一项。坐标置换不变性给另两项，仍用同一窗的 $D_R$。

## 三个坐标一起比较相邻频盒

记 $T_i$ 为 $I$ 上对第 $i$ 变量投影到一次多项式（含常数）的 $L^2$ 正交投影。这是有界核积分算子，故在 $L^1$ 上有界。在一条线上减去左端点一次 Taylor 多项式再积分余项，得到 $\|(1-T_i)h_R\|_1\le C\|\partial_i^2 h_R\|_1$。由 (8) 和逐项相减，
$$
      q_R=T_1T_2T_3 h_R,\qquad
      \|q_R-h_R\|_{L^1(I^3)}\le C D_R.
$$
$q_R$ 对每个坐标分别为仿射函数。允许混合二次和三次项。记 $l_R$ 为其中单项式 $x_1$ 的系数。由 $h_R$ 一致收敛，$l_R\to 1/c_*>0$。在重叠的 $x\in[1,4]^3$ 上格点频率完全相同，故
$$
 h_{2R}(4x)=\frac{X_{2R}}{X_R}h_R(x),\qquad
 \left|4l_{2R}-\frac{X_{2R}}{X_R}l_R\right|
                  \le C(D_R+D_{2R}).                            \tag{12}
$$
第二式先对两个多项式的差取 $L^1([1,4]^3)$，再用固定有限维空间中系数泛函有界。于是
$$
 \log\frac{X_{2R}}{4X_R}
       =\log l_{2R}-\log l_R+O(D_R+D_{2R}).
$$
逐层相加给 (2)。这里使用格点变量 $2R^2(1-\cos\omega)$，比较频盒时没有离散化余项。

## 只需一项切口积分

给出一个有限图等式，把 (3) 放回 Wang 所用的切口。取偶周期盒边长 $L>8R$，此节用 $\mathcal L_t$ 表示线性投影。令 $\Pi$ 为 $n=0,L/2$ 的两整层，$\mathcal E$ 为所有从 $\Pi$ 跨到相邻层的边。将 $\mathcal E$ 的耦合从零增至 $\beta$，即取 $t\beta$，$0\le t\le1$，其余边固定为 $\beta$。$\mathcal L_t$ 投到 $\Pi$ 上全部真自旋坐标的线性张成。$U_R$ 的单位始终用全格临界 $X_R$。置
$$
   V_t=(1-\mathcal L_t)U_R,\qquad
   I_{R,\beta,L}=\beta\int_0^1
     \sum_{\{u,v\}\in\mathcal E}\sum_{i=1}^N
        \kappa_{4,t}(V_t,\theta V_t,s_u^i,s_v^i)\,dt .            \tag{13}
$$
则
$$
 \boxed{\quad I_{R,\beta,L}=\langle V_1,\theta V_1\rangle_1,\qquad
      D_R=\lim_{\beta\uparrow\beta_*}\lim_{L\to\infty}
                            I_{R,\beta,L}.\quad}                   \tag{14}
$$
内限可取偶周期热力学子列。

有限维协方差正定，由满支撑即知。$t=0$ 时两半及两层相互分离，两窗回归系数为零。求 $\langle V_t,\theta V_t\rangle_t$ 的导数，回归系数的导数乘镜像残差的项均由正交性消掉。剩下每条边给 $\beta\operatorname{Cov}_t(V_t\theta V_t,s_u\cdot s_v)$。该边一端在 $\Pi$，故两种交叉二点配对均为零，正好是 (13) 的被积项。这一步也说明没有把一般分量的迹协方差换成同色协方差。积分本身非负，由 $t=1$ 给定两层后的条件独立同律得到。

说明 (14) 的极限。固定 $0<\beta<\beta_*$，周期点积磁化率一致有界。在充分大但固定的半径范围 $[M,2M]$ 内平均壳和，对每个充分大周期盒可找到一个半径使[切面收缩](../../../continuity/cut.md#切面)的系数小于 $1/2$。平移重复该切面，给出按周期距离的一致指数衰减。因而取局部收敛子列后，$t=1$ 的协方差核在中心周期延零时按 $\ell^1$ 收敛。两层间的横向卷积块算子范数趋零，另一侧远层和固定窗的交叉向量也趋零。每个全格或周期格自旋线性组合的方差至少为系数平方和的固定正倍数，因为给定一种奇偶类，另一类各点独立，条件密度对均匀球面测度一致有正下界，再互换两类。故可用横向离散 Fourier 变换逐频求两层的逆，其逆一致有界。固定 $R$ 后连续核的 Riemann 和给出热力学极限，结果是 (1) 的镜像项减去 (6)，其中谱换成该 $\beta$ 的热力学谱，单位仍用端点 $X_R$。

再送 $\beta\uparrow\beta_*$。由[端点选态](../../../continuity/sphere.md)局部极限唯一。周期红外界过热力学极限给出谱密度 $\lesssim |p|^{-2}$，在这一段温度上一致。坐标比值界和弱收敛给离开各坐标平面的局部一致收敛，故固定 $R$ 的 (6) 分子内部及分母对几乎处处的横频收敛。外层用同一个 Cauchy–Schwarz 上界即可。这证明 (14)，没有对积分内部的改图宣称任何无限体积一致性。

## 与 Ising 论证的差异和缺口

Wang 的 [§5，Lemma 5.1](https://hexagonmath.org/pdf/2612.02303v2#page=17) 用 Ising 在任意实外场下的 [Ding–Song–Sun 协方差比较](https://arxiv.org/abs/2107.09243) 控制精确线性回归的变分值。§§6–7 借助两流分量的删除和半空间内带噪声的观测，从另一侧控制该值。特别是 (7.6) 的删除平均恰为一列与一行的乘积，(7.7) 还控制删除涨落，二者合用于 Proposition 7.3。§8 再用两边的比较推出 (8.7) 的残差解耦和 (8.8) 的单衰减率。该稿自述由 AI 生成且未经人工核验。这里没有把其 Ising 结论用作球面模型的定理。

在球面模型，切边微分含全色求和。即使证明了对变号窗的纵横差有符号，[交叉配对控制](../../../continuity/cut.md#两个交叉配对)也没有给出这个和的所需符号，见[迹协方差与回归](../../../os/regression.md)。另一方面，直接把两流删点换成读取一条球面开链，会改变访问处的剩余半径，[原有迁移分析](../../../ising-i/transfer.md)中同样的问题仍在。式 (13) 只合并了两边的需求，尚未给出估计。

具体而言，若能由 W 推出 (14) 右端在 $R=2^j$ 时趋于零，则 (3) 已能在三、四分量中给出矛盾。对一般分量，W 下若能证同一极限趋零，且在 $X_{2R}/X_R\to4$ 时其前 $n$ 项之和为
$$
     o\!\left(\log(R_n^2/X_{R_n})\right),
$$
也会矛盾。后一要求可直接由可和上界替代。仅有定标的原图四点 Wick 分解，并不控制相邻边、依赖 $t$ 的回归余项及整段改图；(13) 也没有把短距插入移成固定宏观窗。因此 (3) 是对预测和改图四点积分的结论，尚未否定 W。

## 去掉改图，改用原图一层上的角流

事实上可以完全免去 (13) 中沿 $t$ 的改图。下面所有四点都在**未削弱的原图**，代价是边上的两色反对称组合。先在同一有限环面工作，$0\le w<R$ 为整数，$\Pi_w$ 为 $\Pi$ 向两侧各加 $w$ 层所得的带。令 $\mathcal L^{[w]}$ 为带上线性投影，$U_R^a$ 用 $\sqrt2\,s^a$ 代替 $S$，记
$$
     V^a=(1-\mathcal L^{[w]})U_R^a,\qquad
     D^{[w]}_{R,\beta,L}=\langle V^1,\theta V^1\rangle.
$$
取实函数 $\alpha$ 在正半边 $0<n<L/2$ 的带外等于一，在负半边的带外等于零，带内可任取。只要求每条 $\alpha$ 值不同的边至少有一端在带内，此处自动成立。每条无向边任取定向 $u\to v$，则
$$
 \boxed{\displaystyle
 D^{[w]}_{R,\beta,L}
 = \beta\sum_{u\to v}(\alpha_v-\alpha_u)
 \left[
   \kappa_4(V^1,\theta V^2,s_u^2,s_v^1)
  -\kappa_4(V^1,\theta V^2,s_u^1,s_v^2)
 \right].}                                                    \tag{15}
$$
确实，对 $\langle V^1\theta V^2\rangle$ 作逐点球面换元，生成元取 $\dot s_x^1=\alpha_x s_x^2$、$\dot s_x^2=-\alpha_x s_x^1$。回归系数视为固定。两残差的导数中来自带内的线性组合与另一残差正交，剩下 $\langle U_R^2,\theta V^2\rangle=D^{[w]}_{R,\beta,L}$。权重对数的导数是
$\beta\sum_{u\to v}(\alpha_v-\alpha_u)(s_u^1s_v^2-s_u^2s_v^1)$。
把这一项移到另一边，含带内端点和任意残差的二点配对为零，两残差本身颜色也不同，故恰得 (15)。

取 $w=0$，$\alpha=\mathbf1_{0<n<L/2}$。由 (14)，(15) 右边先送周期盒再送 $\beta\uparrow\beta_*$ 就得到 (3) 中的 $D_R$。这个次序规定了无限层求和的意义。特别地，(3) 给出原图上特殊截断四点和的不可和性。若固定 $R,w$，同样的极限给出全格带上的 $D_R^{[w]}$，这时只须把上节横向 Fourier 变换中的标量块换成 $2w+1$ 阶矩阵。温度极限时逐横频的逆仍一致有界，投影交叉项由两窗相同的全方差密度支配。对 $w>0$ 可取 $\alpha$ 沿每个带均匀过渡，等价于平均 $2w$ 张切面。

## 可以在固定比例的带内平均

还有一项定性加强。在 $\liminf_j\log X_{R_j}/\log R_j<2$ 时，存在 $\delta_0>0$、$d>0$ 和同一列二进半径 $R\to\infty$，使
$$
          \inf_{0\le w\le\delta_0 R} D_R^{[w]}\ \ge\ d .
                                                               \tag{16}
$$
所以对三、四分量，(15) 右边可对正比例多层平均后保留正底。注意 (16) 是协方差下界，未将带上线性投影误认作给定整带的条件期望。

由前面相邻放大的证明，必有一条收敛子列，其极限既非纯接触也非不带接触的单质量。否则整个二进列都是牛顿极限，增长指数为二。固定这条子列，(7) 右端是严格正数 $d_*$。我们证明任意 $w/R\to0$ 时 $\liminf D_R^{[w]}\ge d_*$，由反证选列即得 (16)。

写 $Z_R$ 为 $U_R$ 投到 $|n|\le w$ 的线性投影。根据闭包定义，可在均方中以 $o(1)$ 误差换成带内有限和
$$
       (R^3 X_R)^{-1/2}\sum_x a_R(x)S_x,\qquad
       A_R(p)=R^{-3}\sum_x a_R(x)e^{-\mathrm i p\cdot x/R}.
$$
于是 $\int W_R|A_R|^2d^*p$ 有界。在全中心周期上几乎处处有 $W_R(p)\gtrsim(1+|p|^2)^{-1}$，低频用[端点谱下界](../../../continuity/endpoint.md#方差单位和场)，其余由奇偶类方差下界及 $X_R\lesssim R^2$。将 $A_R$ 在中心周期外延零，取 $L^2((1+|p|^2)^{-1}d^*p)$ 弱极限 $A$。它的逆变换属于 $H^{-1}$，且支在 $n=0$ 的连续平面。确实，用周期延拓的 $A_R$ 取逆变换就给离散权测度，支在收缩带中。周期外配任一 Schwartz 测试的误差趋零，因为中心周期上 $\|A_R\|_2=O(R)$，把测试的任意幂衰减对非零周期求和即可。

因此 $A(s,k)=a_0(k)$ 与 $s$ 无关。为直接说明，取任意平面方向紧支光滑函数与逆变换配对，得一维支在原点的 $H^{-1}$ 分布。这样的分布仅为 $\delta_0$ 的倍数，因为其 Fourier 变换为多项式，带权平方可积禁止正次数。再让平面测试任取即可。

用离开坐标平面的紧集上 $W_R\to W$ 的一致性和弱下半连续，
$$
 \int K(k)|a_0(k)|^2 d^*k\ \le\ \liminf\|Z_R\|_2^2.
$$
另一方面，$\|Z_R\|_2^2=\langle Z_R,U_R\rangle$ 和 $\langle Z_R,\theta U_R\rangle$ 都趋于
$$
    J=\int \overline{a_0(k)}\widehat c(k)
                   \left(\int B(s_\lambda)\,dm_k\right)d^*k .
$$
先在上述紧集用弱收敛，再由 (4)、光滑窗和 Cauchy–Schwarz 去掉截断。两个极限相同由法向反射对称。若 $K=\infty$，则 $a_0=0$。其余情形由 Cauchy–Schwarz 和 $\int K|a_0|^2\le J$ 得
$$
        J\le\int|\widehat c(k)|^2
               \frac{(\int B(s_\lambda)\,dm_k)^2}{K(k)}\,d^*k .
$$
这恰是 (7) 扣去的量。因 $D_R^{[w]}=\langle U_R,\theta U_R\rangle-\langle Z_R,\theta U_R\rangle$，在实现下极限的子列使用上述论证就得到所称下界。

(15) 免去了改图问题，(16) 允许在固定物理厚度内分摊角流。不过每条边的两个插入仍相距一个格距，回归源也随格距变化。即使固定光滑窗的全部四点已经 Wick 分解，仍不能直接按分布收敛把 (15) 右边置零。还需要对这种相邻反对称插入与带内回归读数的联合估计。

## 固定两个光滑窗时的相邻插入

若只要求保留原图的截断四点信号，可以连回归都去掉。付出的代价是二点配对只在极限中消失。以下在端点全格直接计算。取 $f(t,y)=b(t)c(y)$、$g=\theta f$，记 $U_R^a(f),U_R^a(g)$ 为本文的两个标准窗。取实光滑紧支 $\alpha$，在 $\operatorname{supp} f$ 邻域等于一，在 $\operatorname{supp}g$ 邻域等于零。定义
$$
 T_R(u,v)=
 \kappa_4(U_R^1(f),U_R^2(g),s_u^2,s_v^1)
 -\kappa_4(U_R^1(f),U_R^2(g),s_u^1,s_v^2).
$$
它对 $u,v$ 反对称。写 $\alpha_x=\alpha(x/R)$，有
$$
 \boxed{\quad
   \beta_*\sum_{u\to v}(\alpha_v-\alpha_u)T_R(u,v)
     = \langle U_R^1(f),U_R^1(g)\rangle+O(X_R/R^2).
       \quad}                                                     \tag{17}
$$
确实重复 (15) 的换元，$\alpha$ 支撑有限，可直接用 Gibbs 条件律。对 $h=f,g$ 写
$$
  p_h(u)=\langle U_R^1(h),s_u^1\rangle
        =(2R^3 X_R)^{-1/2}\sum_x h(x/R)G(x-u).
$$
在 $\alpha$ 所在固定倍数盒中，这至多为 $C\sqrt{X_R/R^3}$，相邻差至多为此量乘 $C/R$，只需把差分移到光滑 $h$ 上。需扣掉的 Wick 项为
$p_f(v)p_g(u)-p_f(u)p_g(v)$，绝对值至多 $C X_R/R^4$。再乘 $O(R^{-1})$ 并求和得到 (17)。

取 $X_R/R$ 的[上纪录列](../README.md)，抽出共同极限。极限无接触且非零，(5) 给出两个正窗的严格正镜像协方差。$X_R/R^2\to0$，故 (17) 右边一致有正底。特别地，对相邻点把两枚点插入按方差单位的密度定标，写 $\mathcal T_R=(R^3/X_R)T_R$。取 $\mathcal A_R$ 为连接 $\alpha$ 不同值的无向边集，则
$$
 \frac1{R^3}\sum_{\{u,v\}\in\mathcal A_R}
        \frac{|\mathcal T_R(u,v)-\mathcal T_R(u,u)|}{1/R}
               \ \gtrsim\ \frac{R^2}{X_R}\ \longrightarrow\infty .
                                                                  \tag{18}
$$
这组边离两窗都有正比例的间距。(18) 排除了把远离两窗的光滑性直接延到另两枚插入相撞时的一致一阶差商界。它既没有把相邻点分开到宏观距离，也没有控制用两份光滑窗替换这两个点后的下界。信号仍可能全部集中在相对位移趋零之处，与[宏观对角消去](../../../os/contact.md)不冲突。
