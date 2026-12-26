# 一套双半径试验恢复每个半径的割线预算

**条件定理，研究推导待复核。** 在[原格角输运](../selection/transport.md)中一开始选定下面这套物理试验。对于[整段平静](past.md#整段取等与纯不动场)的任意根列，在条带缺额局部有界时，移动割线以局部测度弱收敛读出同一完整条带率。无须先有圆盘平衡、排除零角原子、完整直臂上界或磁场唯一性。与 [Ising II 的正核预算](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Lattice/Inner/Saturation/Budget.lean)不同，本页只用紧支试验，反演时只向未来移动。尚未得到逆向的物理试验行。

## 读数与结论

在自由 XY 的 $\beta_\chi$，设 $s_j\to\infty$，$v_j\downarrow0$，用[输运的 $F_v,X,G_v$](../selection/transport.md#读数)，写
$$
       F_j(t)=F_{v_j}(s_j+t),\qquad X_j(t)=X(s_j+t).
$$
下述推导实际只用
$$
       G_{v_j}(s_j+\cdot)\longrightarrow0
                           \quad\text{于 }L^1_{\rm loc}(\mathbb R).     \tag{1}
$$
这由[端点选择 (2)](../selection/endpoint.md#三项条件与选择)及[整段平静 (1)](past.md#整段取等与纯不动场)推出，取 $v_j=v_{k_j}$。确实在任何固定紧段上，$b(G_{v_j}+d_{k_j})$ 非负且至多为 $M'_{k_j}+e_{k_j}$，积分即得。这里使用未另减导数的角势。只有峰值处一次导数趋零时没有使用 (1)。

取任意 $b_j\ge1$，假定 $X_j/b_j$ 在每个紧区间上一致有界。允许取 $b_j=1$，这只要求条带缺额在该列每个固定倍率上有界。由递减凸性及[条带紧性](../modular/selection.md#真实磁场取列)，可设 $X_j/b_j\to X_*$ 局部一致。对下面预选的试验，有
$$
   \boxed{\qquad b_j^{-1}F_j(t)\,dt\ \rightharpoonup\ X_*(t)\,dt
                     \quad\text{局部弱收敛}.\qquad}                   \tag{2}
$$
故 $b_j^{-1}(F_j-X_j)\,dt$ 沿原列局部弱趋零，即使没有预选条带的收敛子列也成立。这里 $b_j$ 与前文中的探针单位无关。高峰时的归一化结论本身不能给有限的磁场预算。

## 三档半径

记 $d=\log(21/10)$。从下表选一对对数标签，先不加平滑。

| $(\xi,\zeta)$ | $(e^\xi,e^\zeta)$ | 概率 |
| --- | --- | --- |
| $(d,0)$ | $(2.1,1)$ | $103/128$ |
| $(2d,d)$ | $(4.41,2.1)$ | $7/128$ |
| $(2d,0)$ | $(4.41,1)$ | $18/128$ |

三组都在 [LoopRange](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Selection/PotentialRange.lean) 的内部。即两半径 $x,y$ 及半差 $(x-y)/2$ 都在 $(1/4,6)$，$2y/(x-y)\in(1/2,2)$。故允许两个标签各自独立加相同分布的小扰动，时间窗也可有任意小的紧支撑。需要上述范围对实际中心成立时，将三个扰动支撑同时缩小。

写 $T_hf(t)=f(t+h)$，按此约定平移测度和分布。取 $K_\nu=\int T_h\,d\nu(h)$。令 $\omega$ 为两个标签各自所加扰动的共同分布，$\varphi$ 为原时间窗。则对任意一变量读数 $f$，
$$
      [\Sigma f]_t=\mathcal A f(t),\qquad
      \mathcal A=K_{\varphi(h)dh} K_\omega
                         (11+5T_d)^2/128 .                           \tag{3}
$$
两标签边缘之和在 $0,d,2d$ 处的原子权恰为 $(121,110,25)/128$。重要的是 $5e^d=10.5<11$。若只用两档等权的两个标签，反周期有号函数就能被两标签之和消去。

$\varphi(h)dh$ 和 $\omega$ 均可取如下光滑概率。给定正数列 $l_i$ 且 $\sum_i l_i$ 充分小，用
$$
             d\nu_i(h)=c_i e^{-2h}\mathbf1_{[0,l_i]}(h)\,dh
$$
的无限卷积，$c_i$ 使总质量为一。独立有界随机变量求和给出紧支概率。前 $N$ 项的 Fourier 变换为 $O_N((1+|\tau|)^{-N})$，余项模至多一，故有 $C_c^\infty$ 密度。两处卷积的数列不必相同。只需 $C^1$ 时可取三次卷积。

## 只往未来的反演

对局部有限有号测度 $\sigma$ 考虑增长条件
$$
      |\sigma|([t,t+1])\le C e^t \qquad(t\ge0).                       \tag{4}
$$
负时间不设统一界。紧支平均或有限平移仍保持此条件。以下演算全在分布意义下进行。

* 若 $(11+5T_d)\sigma=0$，则 $\sigma=(-5/11)^nT_{nd}\sigma$。对每个固定紧支试验，右侧为 $O((10.5/11)^n)$，故 $\sigma=0$。
* 若 $K_{\nu_i}\sigma=0$，则由分部积分
  $$
       (2-\partial_t)K_{\nu_i}\sigma
                  =c_i(1-e^{-2l_i}T_{l_i})\sigma .
  $$
  同样迭代得 $\sigma=0$，这次的比例为 $e^{-l_i}$。故无限卷积也单射。若其输出为零，依次去掉任意有限个初因子，剩下的卷积仍为零。尾卷积支撑缩到零，故输出分布收敛到 $\sigma$。

因而 (3) 在 (4) 的测度类上单射。这里没有对随格距变化的误差作无界反演。

## 正性先给紧性

由 $X(t)=e^t[s_*-s(2e^t)]$ 和括号内非负递减，$X_j(t)/b_j\le e^t X_j(0)/b_j$ 于 $t\ge0$，故 $X_*$ 满足同一上界。由 (1) 和 (3)，
$$
             \mathcal A(F_j/b_j)\longrightarrow\mathcal A X_*
                                      \quad\text{于 } L^1_{\rm loc}.
$$
$\mathcal A$ 是总质量二、支撑在某 $[0,C_0]$ 内的正平移平均。故
$$
        2\int_t^{t+1}F_j(u)/b_j\,du
        \le \int_{t-C_0}^{t+1}\mathcal A(F_j/b_j)(u)\,du .
$$
右边在 $t$ 的每个紧区间上一致有界，故可取局部测度弱极限 $\mu$。紧支卷积通过极限给 $\mathcal A\mu=(\mathcal A X_*)dt$。对 $\mu$ 本身用上式，左端改为 $2\mu([t,t+1])$，右端改为 $\mathcal A\mu([t-C_0,t+1])$。于是 $\mu$ 也满足 (4)。反演得到 $\mu=X_*dt$，证明 (2)。

## 每个半径的有限磁读数

本节取 $b_j=1$，并在同一格距 $e^{-s_j}$ 上保留[磁圆盘的有限试验](../modular/contact.md)所需的强实现。对该处所定义的 $q$，有
$$
    \boxed{\qquad q(r;u,v)\le \min(u,v)\,X_*(\log r)/r
                          \qquad(r,u,v>0).\qquad}                   \tag{5}
$$
确实给定 $t=\log r$，由 (2) 在 $t$ 的每个开邻域取区间均值，利用右端连续性选 $t_j\to t$，$\limsup_j F_j(t_j)\le X_*(t)$。设 $r_j=e^{t_j}$，$N_j=e^{s_j}$。该处 (2) 的上界是
$$
  E_{N_jr_j}(N_ju)+E_{N_jr_j}(N_jv)-E_{N_jr_j}(N_j(u+v)).
$$
$E$ 递增，故上式不超过 $E_{N_jr_j}(N_j\min(u,v))$。由凹性，当 $v_jr_j\le\min(u,v)$ 时后者至多为 $\min(u,v) F_j(t_j)/r_j$。这给出 (5)。可以对每个半径分开选半径列，未更换场律或条带的收敛列。同样证明适用于任何由上述三项之和在**移动半径**下给下极限界的读数。

(5) 不预设极限接触满足两次切分的链式公式。若已在同一可用网络上有该公式和有限试验的完整性，则 (5) 给出 [ArmLaw](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/SweepArm.lean) 所需的全部线性上界。当前格点下界的负项是外部磁代数的对易代数，故这最后一步仍有取等识别问题。
