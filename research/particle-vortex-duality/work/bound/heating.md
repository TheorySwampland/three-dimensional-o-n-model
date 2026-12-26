# 降低逆温后的完整两流二点与谱隙

**条件推导，待复核。** 沿用[同列选择](selection.md)的 $K,b,Y$，给它们添逆温下标。每次先取全格自由态，$R\to\infty$，可令 $0<\beta_R\le\beta_\chi$ 任意变化。两流的主要输入只有
$$
                    \sup_R Y_{R,\beta_\chi}<\infty .                \tag{1}
$$
下文给出非零和短距离幂次时会明确再加的条件。实角流、整数净流及线积分测试 $A_e(h)$ 的约定见[单流与扭转](../current/start.md#扭转响应与角流的区别)。三个坐标可同时置换，以下 $0$ 是所测流向，$1$ 是一根横轴。

## 结论

沿任一满足 (1) 的格距列再取共同子列。对临界及热态都成立
$$
 \begin{aligned}
 R\widehat K_{\beta_R}(p/R)&\longrightarrow F_{\mathrm h}(|p|)\Pi(p),
        &\Pi(p)&=I-pp^{\mathsf T}/|p|^2,\\
 R^4 K_{\beta_R,il}(\lfloor Rx\rfloor)&\longrightarrow
     D_{\mathrm h,il}(x),\\
 F_{\mathrm h}(u)&=a_{\mathrm h} u^2+
        \int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho_{\mathrm h}(M),\\
 D_{\mathrm h,il}(x)&=\int_{[0,\infty)}
     (\partial_i\partial_l-\delta_{il}\Delta)
                  \frac{e^{-M|x|}}{4\pi|x|}\,d\rho_{\mathrm h}(M).
 \end{aligned}                                                      \tag{2}
$$
两种收敛均在离零紧集上一致，测度非负，$\int(1+M^2)^{-1}d\rho_{\mathrm h}<\infty$。记临界量为 $F_{\mathrm c},a_{\mathrm c},\rho_{\mathrm c}$，则
$$
 \boxed{\quad
 0\le F_{\mathrm h}\le F_{\mathrm c},\qquad
 0\le a_{\mathrm h}\le a_{\mathrm c},\qquad
 \rho_{\mathrm h}(\{0\})\le \rho_{\mathrm c}(\{0\}).
 \quad}                                                             \tag{3}
$$
这是乘子序，并未给出各个质量区间上的测度序。对紧支光滑实向量窗 $h,k$，取 $\widehat h(p)=\int e^{-\mathrm i p\cdot x}h(x)dx$，有
$$
 \lim_R \mathbb E_{\beta_R}
     [(n,A(h))(n,A(k))]
   =\int\widehat h(p)^* F_{\mathrm h}(|p|)\Pi(p)\widehat k(p)
                                              \frac{dp}{(2\pi)^3}, \tag{4}
$$
$n$ 是真空整数流。式 (4) 包括接触项。在 $x\ne0$ 实角流二点是 $-D_{\mathrm h}(x)$。另有[单流 Ward](../current/start.md#一条可直接使用的临界列)与磁窗共同的极限。这里用磁窗的临界归一，热态二阶矩按 Ginibre 与临界值比较，固定高阶矩再用逐色 Wick 上界。可再抽子列使磁矩、单流及 (2) 同时收敛。

以下两项各有额外输入。

* 令 $m(\beta)$ 是[原格轴向磁质量](../mass/threshold.md)。若 $\mu=\liminf_R Rm(\beta_R)>0$，则 $\operatorname{supp}\rho_{\mathrm h}\subset[2\mu,\infty)$。完整的零动量斜率有公式 (8)，其高阶版本也成立。
* 在[双向复返列](selection.md#复返时保留流的单位)，若热态在临界归一下一对分离磁窗的协方差有非零极限，则 $a_{\mathrm h}=0$，没有零质量原子，且
$$
 \boxed{\begin{aligned}
 F_{\mathrm h}(u)&=u^{1+o(1)},\qquad
 \rho_{\mathrm h}((0,u])=u^{1+o(1)} &&(u\to\infty),\\
 D_{\mathrm h,00}(t e_0),\ -D_{\mathrm h,11}(t e_0)
                     &= t^{-4+o(1)} &&(t\downarrow0).
 \end{aligned}}                                                     \tag{5}
$$
  特别是实角流在每个固定正距离有非零分离二点。此处没有假定无序侧的温度指数，亦未认定 $\mu$ 是极限磁场的可见质量或 $2\mu$ 恰是实角流极限的谱底。

## 二次型比较给逐温度的紧性

用[实相位的 Rayleigh 单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，对有限支撑测试先在有限自由盒、再取自由极限，得到 $0\preceq K_{\beta_R}\preceq K_{\beta_\chi}$。这是卷积算子的序，对离零连续谱遂逐频率成立。由[临界乘子界 (11)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)和 (1) 得
$$
 R\|\widehat K_{\beta_R}(p/R)\|\le C(1+|p|^2)
                    \quad(p\in[-\pi R,\pi R]^3).                      \tag{6}
$$
对于式 (4)，格边中点权 $R^{-1} h_i((x+e_i/2)/R)$ 与线积分的差是 $O(R^{-3})$，平方和为 $O(R^{-3})$，用 $K_{\beta_R}\preceq \beta_\chi I$ 即可移除。把中点权的 Fourier 和除以 $R^2$，重标动量下在紧集上一致趋于 $\widehat h$，在整个重标立方体内有任意多项式衰减，由逐坐标有限差分求和得到。Parseval 的体积因子为 $R^{-3}$，故乘子恰为 $R\widehat K_{\beta_R}$，(6) 给出支配收敛。

说明为何调温不会破坏 (2) 的位置紧性。任意远距 $s$，谱由临界模型在 $s$ 处的界
$C b_{\beta_\chi}(s)(1+s^2|p|^2)$ 支配。按[同一页 (8) 的平滑证明](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)有
$$
 \sup_{|x|_\infty\ge s,i,l}|K_{\beta_R,il}(x)|
       \le C s^{-3} b_{\beta_\chi}(s).
$$
具体地，只对法、切两个轴值归纳。两端作半径 $\delta s$ 的质量一光滑平均，右边代价 $C_\delta s^{-3}b_{\beta_\chi}(s)$。撤去平均的代价由空带转移给出，至多 $C\delta$ 乘距离 $\lfloor s/8\rfloor$ 的两个热态轴值模之和。转移因子 $\|(1-A)A^k\|\le C/k$ 及[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)只用几何与正收缩。锥常数来自两个有界支撑组的格点差分估计，与温度无关。因 $b_{\beta_\chi}(s/8)\lesssim b_{\beta_\chi}(s)$，取 $\delta$ 小即能归纳。固定起步的常数由 $\beta_R\le\beta_\chi$ 给出。任意方向再作中面反射。将空带乘子换成高次差分，同样保留每阶 $s^{-1}$ 的增益。

因此 $R^4K_{\beta_R}(\lfloor Rx\rfloor)$ 在离零紧集上各阶重标差分有界，大小至多 $C(|x|^{-3}+|x|^{-5})$。按[两端紧性](../../../ising-to-o-n/work/non-gaussianity/angular/peak.md#紧性与旋转)，频率侧内壳在重标频率中作一次光滑卷积，靠 (6) 控制导数，外壳 $s>R$ 的导数代价为 $C_j(s/R)\min(1,(s|p|/R)^{-j})$，离零可和。由此两种紧性都成立，(6) 保证格点极限互为分布傅里叶变换，空间侧此时只认其离零部分。离零实角流保留极向量的反射正性。以上正是[质量分解中的复旋转及接触项论证](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#为何接触二次项不改变转角)所需假设，故极限是旋转协变的横向乘子。

单轴的[Stieltjes 表示 (1)](../../../ising-to-o-n/work/non-gaussianity/contact/profile.md#归一的角流测度)只用横向反射正性和离零连续性，在每个 $\beta_R$ 都适用。令 $x(t)=2-2\cos t,\ x_R=x(1/R)$，写该表示的原格质量平方测度为 $\sigma_{\beta_R}$。将
$$
                 R\,\frac{x_R}{x_R+\lambda}\,d\sigma_{\beta_R}(\lambda)
$$
按 $M=\sqrt{\lambda/x_R}$ 推前，得 $\nu_R$ 于 $[0,\infty]$，总量由 (6) 一致控制。此处没有除以热态的 $Y_{R,\beta_R}$，允许总量消失。取极限 $\nu$，令 $a_{\mathrm h}=\nu(\{\infty\})$，$d\rho_{\mathrm h}=(1+M^2)d\nu$ 在有限处成立。在轴向的积分核为
$$
       \frac{w_R(u)(1+M^2)}{w_R(u)+M^2},\qquad
                         w_R(u)=x(u/R)/x_R .                          \tag{7}
$$
对每个 $u>0$ 一致趋于把 $w_R(u)$ 换成 $u^2$ 的核。这给 (2)。将乘子序分别在 $u\to\infty$ 时除以 $u^2$，以及在 $u\downarrow0$ 时直接取限，得到 (3)。全过程只比较同一个频率的乘子，不比较两条矩阵元的逐点大小。

## 质量下限和零动量斜率

先固定 $0<\beta<\beta_\chi$。沿第 $1$ 轴传递，第 $0$ 方向实键流为切向，其正转移谱由[反号偶部估计 (2)](../mass/threshold.md#谱的下限)支在 $0\le v\le e^{-2m(\beta)}$。这也适用于任意有限个横向平移的线性组合。在另外两个动量取零时仍保留这个支撑。确实以横向大方窗的单位二范数常数权作组合，各正转移矩是对应平面二点的带 Fejér 权和。固定温度下四腿上界给平面绝对可和，故极限就是横向零频矩。支撑的闭条件随正测度极限保留。此时原格 $K$ 绝对可和，零频由守恒而为零。

在构造 $\sigma_\beta$ 时，只有 $0<v<1$ 的转移质量产生非恒定项，$\lambda=(1-v)^2/v\ge4\sinh^2 m(\beta)$，刚才的零频等式排除额外的 $\lambda=0$ 原子。于是当 $\mu>0$ 时，$\nu_R$ 的支撑下端至少为 $2\sinh m(\beta_R)/\sqrt{x_R}$，得所称谱下限。若 $\mu=\infty$，有限处质量全部消失。

任意固定 $r<2\mu$，在 $|u|\le r$ 的复盘上，$w_R(u)\to u^2$ 且 (7) 在允许的质量支撑上一致有界并一致趋近极限核。可逐阶传递 Taylor 系数。特别地，
$$
 \boxed{\quad
 \lim_R\frac1{2R}\sum_{x\in\mathbb Z^3}x_1^2
       \langle j_0(0)j_0(x)\rangle_{\beta_R}
       =a_{\mathrm h}+\int M^{-2}\,d\rho_{\mathrm h}(M).
 \quad}                                                              \tag{8}
$$
左边是 $R\widehat K_{\beta_R,00}(0,u/R,0)$ 的 $u^2$ 系数，常数以[单键约定](../current/start.md)为准。$u^{2l}$ 系数在 $l\ge2$ 时趋于 $(-1)^{l-1}\int M^{-2l}d\rho_{\mathrm h}$。因此若 $a_{\mathrm h}=0$，这些系数精确读取全部两流谱。更具体地，将 $M^{-2}d\rho_{\mathrm h}$ 按 $s=M^{-2}$ 推前，得到紧区间 $[0,(2\mu)^{-2}]$ 上的有限测度，全部多项式矩确定该测度。若 $a_{\mathrm h}\ne0$，把 $a_{\mathrm h}\delta_0$ 并入同一测度即可。这个反演只识别二点响应。

## 一对分离磁窗迫使热流保留高质量谱

现在用[双向复返列](selection.md)的临界估计。由 (3) 已有 $a_{\mathrm h}=0,\ \rho_{\mathrm h}(\{0\})=0$，且 $F_{\mathrm h}(u)\le u^{1+o(1)}$ 于大 $u$。设在 $\Phi_R$ 的临界归一下热态一对分离磁窗的协方差有非零极限。令 $g(l)=G_{\beta_R}(l e_0)$，仍用 $X_R$ 表临界盒和。按支撑的正距离与[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，有某个 $d\in(0,1)$ 使
$$
       g(\lfloor dR\rfloor)\gtrsim X_R/R^3,\qquad
       g(l)\lesssim (R/l)^3 X_R/R^3 \quad(1\le l\le R).
$$
第二式仅用 Ginibre 增边和临界盒和。轴向对数凸性把第一式传到每个固定倍 $CR$，常数可依赖 $C$。

固定 $k\ge0$，令 $r_k=2^{-k}R$，先取 $R\to\infty$。用[实相位下界第一式](../../../ising-to-o-n/work/non-gaussianity/contact/phase.md#结论)，
$$
 Y_{r_k,\beta_R}\gtrsim
       \left[\frac{g(4r_k)}{g(\lfloor r_k/8\rfloor)}\right]^C .           \tag{9}
$$
这里说明调温的一致性。所引证明的六片相位、无源方差及同步移动的复带估计只用 $0<\beta_R\le\beta_\chi$，横向乘子上界在该温度以 $b_{\beta_R}$ 表示。其[单轴到全频的比较 (10)–(11)](../../../ising-to-o-n/work/ward/step.md#从平面绝对和到各向点态上界)只用坐标及面对角反射、离零二阶导数界 $O(\beta_\chi)$ 与正转移。原证明最后吸收网格插值误差时使用的临界格点二点下界，此处可直接由 $g(4r_k)\gtrsim X_R/R^3\gtrsim R^{-2}$ 代替。或者先固定 $k$，按所引裂口估计保留误差 $O_m(r_k^{-m})$，送 $R\to\infty$ 后误差为零。所得极限不等式中的常数与 $k$ 无关。

写 $y_k=\lim_R Y_{r_k,\beta_R}=2^{-k} F_{\mathrm h}(2^k)$，其为正由 (9) 及上述磁界。取 $H=\log_2^+(1/y_k)$，若 $H$ 充分大，按 $b_{\beta_R}$ 不增，有
$$
       y_{k-j}\le 2^{-H/2}\qquad
       (0\le j\le\min\{k,\lfloor H/2\rfloor\}).
$$
且 $y_0>0$ 给 $H\le k+O(1)$，故 $k$ 充分大时可取到 $\lfloor H/2\rfloor$。对每个这样的 $j$ 应用 (9)，取负对数再求和。每个二进轴值下降量最多重计五次，加上取整可直接在 $R$ 是二次幂时忽略。因此
$$
 c H^2 \le C(1+H)+C\limsup_R
              \log\frac{g(r_k/8)}{g(4R)}
          \le C'(1+H+k).
$$
这沿用[共同窗口的累计下降](../../../ising-to-o-n/work/non-gaussianity/contact/window.md#对两端用相位)，只对当前温度的向内半径求和。故 $F_{\mathrm h}(u)\ge c u\exp(-C\sqrt{\log(2+u)})$ 于 $u\ge1$，二进之间用单调性。结合上界得 (5) 的第一项。最后两项由[频率到质量和分离核](selection.md#从频率到质量和分离核)的同一积分估计。特别是 $\mu>0$ 时 (8) 在此列严格为正且有限，而 $\mu=\infty$ 与分离磁窗假设不相容。
