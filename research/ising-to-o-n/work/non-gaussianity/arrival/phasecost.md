# 从共线横场的正特征函数到任意角度的能量

**研究推导，待复核。** 用[两轴扭角](../plateau/torsion.md)的平面及极限次序。把该页取整数次角度的下界推广到任意光滑角度。关键是对同一份资料的共线条件配分使用纯虚横场。锥无零保证每一份记录上的特征函数为正，故可以用未给记录时的高斯 Fourier 积分作指数级上界。与实横场的上界合在一起，这就固定了条件协方差。

## 设定与结论

三维最近邻铁磁球面，任意固定有限整数 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，假设 W 和[可积二荷纪录的纯牛顿平台](../plateau/selector.md)。隐藏一对正交实轴，记为 $X,Y$，$\mathbf X_R=(X_R,Y_R)$ 用 $\sqrt2$ 及普通磁窗的单位。给出这两轴合起来的逐点平方半径表 $q$。按
$$
                 \exp(t\mathbf X_R(p)),\qquad
        p\in C_c^\infty(\mathbb R^3;\mathbb R^2),\qquad t>0
$$
乘原律并归一，半径表边缘写作 $\mathbb Q_p$，$p=0$ 时写 $\mathbb Q_0$。给定 $q$ 后两轴用无场条件律 $\pi_0$，加新场 $t z$ 后用 $\pi_z$。置
$$
   \mathcal L=-\Delta/(4\pi),\qquad G(x)=1/|x|,\qquad F=Gp,\qquad P=|F|,\qquad
   A(z)=t^{-2}\log \pi_0\exp(t\mathbf X_R(z)).
$$
假设 $P>0$ 处处成立。用 $\mathcal E(U)=\langle U,\mathcal L U\rangle$ 记 $\dot H^1$ 的能量，向量场时各轴求和。先送热力学极限、格距，最后送 $t\to\infty$，下文在 $\mathbb Q_p$ 下依概率的断言用这些依次的上极限。写 $n_\phi=(\cos\phi,\sin\phi)$。

对任意实的平面向量窗 $z\in C_c^\infty$，有
$$
 \boxed{\quad
       A(z)\ \longrightarrow\
          \sup_{\substack{H\in\dot H^1(\mathbb R^3;\mathbb R^2)\\ |H|=P}}
                \left\{\langle z,H\rangle
                        -\tfrac12\mathcal E(H)+\tfrac12\mathcal E(P)\right\}.
       \quad}                                                       \tag{1}
$$
若 $p$ 在一开半平面中有统一的角度余量，即存在单位向量 $e$ 及 $c>0$ 使 $p\cdot e\ge c|p|$，令
$$
       \mathcal T_F=\{U\in\dot H^1(\mathbb R^3;\mathbb R^2):
                                      U\cdot F=0\ \text{几乎处处}\}.
$$
则对任意实的平面向量窗 $a\in C_c^\infty$ 满足 $|a|\le C_a |p|$，
$$
 \boxed{\quad
   \operatorname{Var}_{\pi_p}\mathbf X_R(a)\ \longrightarrow\
       \sup_{U\in\mathcal T_F}\{2\langle a,U\rangle-\mathcal E(U)\}.
      \quad}                                                        \tag{2}
$$
可极化。右边是把两份独立牛顿场线性预测到径向分量之后的剩余方差，即相应的 Schur 补。这里切空间是对长为 $P$ 的向量场的线性约束；在格点上给定的仍是全部真半径。

## 一份可测的高斯负势

用扭角页的两个结论。其一，$A(p)$ 趋于 $(\mathcal E(P)+\mathcal E(F))/2$，因而
$$
       t^{-2}\log\frac{d\mathbb Q_p}{d\mathbb Q_0}
                                    \longrightarrow\mathcal E(P)/2 .
                                                                    \tag{3}
$$
其二，对任意非负光滑紧支 $h$，$A(h e_1)\to\int hP$。该页还给出 (1) 的上界。

以下固定 $h\ge0$，并要求
$$
                   h\ge\mathcal L P .
$$
这一要求与紧支相容。事实上 $n=F/P$ 光滑，且
$$
                \mathcal L P=n\cdot p-\frac{P}{4\pi}|\nabla n|^2 .
$$
故可取支撑足够大的光滑非负包络盖住 $|p|$。令
$$
             V=\frac{h-\mathcal L P}{P}\ge0,\qquad
             V_m=\chi_m V,\qquad G_m=(\mathcal L+V_m)^{-1},
$$
其中 $\chi_m$ 为非负光滑紧支截断，递增至一，$G_m$ 采用 $\dot H^1$ 二次型。则
$$
 \begin{aligned}
      \int V P^2&=\int hP-\mathcal E(P),\\
      G_m(h,h)&\longrightarrow\int hP .
 \end{aligned}                                                       \tag{4}
$$
确实 $P\in\dot H^1$，取在 $m$ 倍球内为一、在 $2m$ 倍球外为零、导数至多 $C/m$ 的截断，使 $\chi_m P\to P$ 于 $\dot H^1$，用 $P\in L^6$ 即可。将它与 $VP=h-\mathcal LP$ 配对给首式。又 $\mu=VP$ 是 $\dot H^{-1}$ 内的正测度，各 $\chi_m\mu$ 的牛顿能量至多 $\|\mu\|_{\dot H^{-1}}^2$。这是因为对任一光滑紧支测试 $u$ 有
$|\langle\chi_m\mu,u\rangle|\le\langle\mu,|u|\rangle\le\|\mu\|_{\dot H^{-1}}\sqrt{\mathcal E(u)}$。
由单调收敛，$\iint G(x-y)d\mu(x)d\mu(y)<\infty$。故各截断在 $\dot H^{-1}$ 中 Cauchy，极限为 $\mu$。于是 $G_m h-P=G_m((1-\chi_m)\mu)\to0$ 于 $\dot H^1$，给次式。

固定 $m$，令
$$
       U_m=\tfrac12\int V_m\big({:}\Phi_1^2{:}+{:}\Phi_2^2{:}\big)
$$
为两份无场牛顿场的 Wick 平方积分。存在只读 $q$ 的实数 $U_{m,R}$，在无场律上与固定磁窗一起趋于 $U_m$。确实用[单块平方的条件均值](../thickness/square.md#总平方半径为一时)，先在每个固定平滑度取磁场的平方，再对给定 $q$ 求条件均值，平滑度足够慢趋零即可。这一步需要平面外至少一根实轴。同一逼近在任意固定 $t$ 的实磁倾斜后成立，由磁指数矩和 Hölder 即可。尤其
$$
        U_{m,R}/t^2\longrightarrow \tfrac12\int V_m P^2
                                    \qquad\text{在 }\mathbb Q_p .
                                                                    \tag{5}
$$
因为高斯场在旧倾斜下的均值是 $tF$，中心场仍是两份独立的无场牛顿场。

若 $k$ 是实的或纯虚的纵横两轴光滑紧支源，亦允许一轴为实而另一轴纯虚，则在双线性延拓的记号中
$$
 \mathbb E_{\rm G}\exp\big(-U_m+t\Phi(k)\big)
               =C_m\exp\left(\tfrac12t^2 G_m(k,k)\right),\qquad
                       0<C_m<\infty .                              \tag{6}
$$
其中向量核逐轴相加。具体地，$V_m^{1/2}G V_m^{1/2}$ 的核平方可积，按对应的白噪声二次型正算子对角化。每份 Wick 半平方为 $\frac12\sum_l\lambda_l(\xi_l^2-1)$，$\lambda_l\ge0$，$\sum_l\lambda_l^2<\infty$，$\xi_l$ 独立标准正态。负指数的任意固定正次矩都有限，因为单份乘积的对数是 $\frac12\sum_l(a\lambda_l-\log(1+a\lambda_l))$，$a>0$。有限和高斯积分再取极限，协方差按二次型求逆给 $G_m$。复参数可用同一高斯积分或解析延拓。

将 (6) 用在格点比较时，对每个固定的 $m,t$ 及有限列所需的 $k$，先取一个足够大的有限 $M=M(m,t)\ge1$，令
$$
               R_{m,t}(q)=\min\{\exp(-U_{m,R}),M\}.
$$
将高斯积分中的 $\exp(-U_m)$ 同样截断，给各个 (6) 带来的绝对误差可取至多右边模长的一半。随后取格距极限，左侧格点的截断积分趋于相应的高斯截断积分。另一方面，(5) 给出
$$
           t^{-2}\log R_{m,t}(q)
                    \longrightarrow-\tfrac12\int V_m P^2 .
$$
这一步不要求格点未截断指数可积性的一致界，也不交换特征函数与一个尚无速度的误差。

## 共线源的条件横向二点

取实窗 $a$，$|a|\le C h$，写 $e_2$ 为第二轴。在 $\mathbb Q_p$ 下有
$$
 \boxed{\quad
     \pi_{h e_1}\big[Y_R(a)^2\big]\longrightarrow
                         \lim_m G_m(a,a) .
    \quad}                                                          \tag{7}
$$
此处 $Y_R(a)$ 是第二轴磁窗，没有乘场强。右侧极限由算子单调性存在。特别是原先抽到半径的场 $p$ 无需共线。

先取 $k=h e_1+z a e_2$，$z$ 属于 $|z|<1/(2C)$ 内的实轴或虚轴。每个有限条件圆周图都满足
$$
                      \pi_0\exp(t\mathbf X_R(k))>0 .
$$
纯虚横场时由 $Y$ 整体反号知为实，且[锥无零](../../continuity/cone-source.md#实铁磁图)给出不为零。对 $h=0$ 的点先加小正场再送零，用 Hurwitz 和 $z=0$ 处正值即可。各点半径可计入边和源。特别 $\log$ 按 $z=0$ 处实值解析延拓时，在这两段上仍为实值。

因此由 (6) 和截断，在先热力学及格距极限下，
$$
 \limsup_R \mathbb E_{\mathbb Q_p}
       \left[\frac{d\mathbb Q_0}{d\mathbb Q_p}
                    R_{m,t}\exp(t^2 A(k))\right]
       \le 2 C_m \exp\left(\tfrac{t^2}2
                             [G_m(h,h)+z^2 G_m(a,a)]\right).
$$
按非负量作 Markov 比较，结合 (3)、(5)，得到在 $\mathbb Q_p$ 下依概率的上界
$$
     A(k)\ \le\
       \tfrac12[\mathcal E(P)+\int V_mP^2+G_m(h,h)+z^2G_m(a,a)]
                 +o(1).
$$
先固定 $m$ 取上极限，随后送 $m$，由 (4) 消去常数项，故
$$
             A(k)-A(h e_1)\le \tfrac12 z^2\lim_m G_m(a,a)+o(1).
                                                                    \tag{8}
$$
纯虚 $z$ 时右侧二次项为负。在 (8) 中的每个 $z$ 上可以各选一份截断参数，因为要估的 $A$ 本身不含该参数。

说明如何比较二次系数。和[改变纵场的正规族](../plateau/turn.md#配分的解析界)一样，$A(k)$ 在小圆盘上全纯，在每个紧子圆盘上的一致范数有全部固定阶矩上极限。确实其实部由取实部以后的实源对数积分上控，再用凸性放大到有限个固定实源的最大值。对实源 $u$，
$$
       \mathbb E_{\mathbb Q_p}\exp[t^2(A(u)-A(p))]
                              =\frac{Z(tu)}{Z(tp)}
$$
是两个实际磁配分之比。固定 $t$ 的格距极限为 $\exp[t^2(G(u,u)-G(p,p))/2]$。$A(p)$ 本身非负，其上尾也有同样类型的界，因为按 $\mathbb Q_p$ 计算 $\exp(t^2 A(p))$ 的平均可由 $Z(2tp)/Z(tp)$ 上控。故实部上界有全部固定阶矩上极限，基点值非负且为实，内点估计给出所需全纯界。用有限个线性源参数时可在从基点出发的复直线上作相同估计。

$Y$ 反号保证展开为偶式，$z^2$ 系数是 (7) 左边的一半。实 $z$ 及纯虚 $z$ 分别给出此系数的上界和下界，因 $O(|z|^4)$ 的系数依概率有界，按次序再取 $|z|\downarrow0$ 就得到 (7)。同样的正规族估计和共线压强极限还给出
$$
             t^{-1}\pi_{h e_1} X_R(b)\longrightarrow\int bP
                             \qquad(|b|\le C'h).
                                                                    \tag{9}
$$
对实参数在零附近使用 $h+u b\ge0$ 的结论即可。

## 从小角到有限角

对任何光滑实角 $\phi$，设
$$
             J(\phi)=\frac1{8\pi}\int P^2|\nabla\phi|^2<\infty .
$$
则
$$
                A(h n_\phi)\ \ge\ \int hP-J(\phi)-o(1) .           \tag{10}
$$
仍要求 $h\ge\mathcal L P,\ h\ge0$。先在 $h$ 的紧支上用小实数 $\delta$ 展开 $h n_{\delta\phi}$。由 (7)–(9)，在依概率的意义下有
$$
 \begin{aligned}
        A(h n_{\delta\phi})-A(h e_1)
           =\tfrac12\delta^2
               \left[\lim_m G_m(h\phi,h\phi)-\int hP\phi^2\right]
                    +O_{\Pr}(|\delta|^3)+o(1) .
 \end{aligned}                                                       \tag{11}
$$
具体可在 $h e_1+\delta h\phi e_2-\frac12\delta^2 h\phi^2 e_1$ 上使用有限维的全纯估计。剩余源除以 $|\delta|^3$ 后由 $C_\phi h$ 逐点上控。对每个固定 $\delta$ 只在余项这一方向再用一次实凸性，以正负一处的上界和实源中心处非负性控制内部斜率。由 (8) 后面的配分比估计，先送格距后的上界常数可只依赖余项的普通磁范数上界，故 $O_{\Pr}$ 的紧性对 $\delta\downarrow0$ 一致。此处 $o(1)$ 先固定 $\delta$ 取极限。

对 $G_m$ 的变分式试 $P\phi$。可先把 $\phi$ 截成有界光滑角，令其在 $\operatorname{supp}h$ 上不变，截断函数导数模至多一，$J$ 不增。于是 $P\phi\in\dot H^1$，而且
$$
 \begin{aligned}
   G_m(h\phi,h\phi)
      &\ge 2\int hP\phi^2-\mathcal E(P\phi)-\int VP^2\phi^2\\
      &=\int hP\phi^2-2J(\phi) .
 \end{aligned}
$$
末式用 $(\mathcal L+V)P=h$ 与 $P\phi^2$ 配对，紧支截断如 (4)，若截了角则最后一行用下界。故 (11) 的角价格二次系数至多 $J(\phi)$。

在每份记录上，令 $L(\phi)=A(h e_1)-A(h n_\phi)$。则
$$
                       L(2\phi)\le4 L(\phi).                         \tag{12}
$$
这里可直接用扭角页的双角计算。写 $Z_q(\phi)$ 为相应的平面角配分，把单点场也看成通向固定角零的边，差角取 $\phi_i$。两份角作和差代换，得到
$Z_q(\phi+\psi)Z_q(\phi-\psi)$ 是关于 $\phi,\psi$ 的半正定核。确实每一条边给出两个相同实余弦的乘积再乘非负数后取指数。取 $\psi=0$ 作 Cauchy 得 $Z_q(\phi)^4\le Z_q(2\phi)Z_q(0)^3$，即 (12)。先在 (11) 取固定 $\delta=2^{-k}$，用 (12) 放大 $k$ 次，再送 $k\to\infty$，得到 (10)。

## 锁定整份方向

取任意实光滑紧支平面源 $z$。取 $w\ge0$ 光滑紧支，盖住 $|p|+|z|$。对 $\lambda\ge1$ 令
$$
                        a(\lambda)=A(\lambda w n_\phi),\qquad
                                  M=\int wP .
$$
按 (10) 及扭角上界，
$$
         \lambda M-J(\phi)-o(1)\ \le\ a(\lambda)
                                      \ \le\lambda M+o(1).
                                                                    \tag{13}
$$
上界用 $|\nabla |H||\le|\nabla H|$。对每个固定 $\lambda$，用凸性和 $a(L)$ 的上界，先取 $L>\lambda$ 再令 $L\to\infty$，得
$$
                    a'(\lambda)\le M+o(1).
$$
这一步使下面的线性扣项无固定的角价格损耗。

为估计 $z$ 方向的斜率，对任意 $d>0$ 用
$$
    \partial_z A(\lambda w n_\phi)\ge
        \frac{a(\lambda)-A(\lambda w n_\phi-d z)}d .
$$
后项仍可由 $\int P|\lambda w n_\phi-d z|+o(1)$ 上控。取 $\lambda>2d$，由 $|z|\le w$ 及 (13)，有
$$
       \partial_z A(\lambda w n_\phi)\ge
              \int z\cdot(P n_\phi)-J(\phi)/d-CdM/\lambda-o(1).
$$
最后用凸性，
$$
       A(z)\ge a(\lambda)-\lambda a'(\lambda)
                                      +\partial_z A(\lambda w n_\phi).
$$
按次序取 $\lambda\to\infty$、$d\to\infty$ 得
$$
                   A(z)\ge\langle z,P n_\phi\rangle-J(\phi)-o(1).
                                                                    \tag{14}
$$
所有大参数都只需在格距与大场极限之前按指定精度固定。

说明任意 $|H|=P$ 的准许场都可在 (14) 中逼近。令 $n=H/P$，则 $n\in H^1_{\rm loc}(\mathbb R^3;S^1)$。它有全局实角 $\phi\in H^1_{\rm loc}$。事实上 $j=n_1\nabla n_2-n_2\nabla n_1$ 的分布旋度为 $2\nabla n_1\times\nabla n_2=0$，乘积公式可直接平滑后取 $L^1_{\rm loc}$ 极限，而两根梯度几乎处处线性相关。把 $j$ 平滑后在球上取势，减掉单位球的平均，用 Poincaré 不等式在逐个大球上取极限，得到 $\nabla\phi=j$。于是 $(n_1+\mathrm i n_2)e^{-\mathrm i\phi}$ 的弱梯度为零，改一常数即得 $n=n_\phi$。

此时 $2J(\phi)=\mathcal E(H)-\mathcal E(P)$。先把 $\phi$ 截在 $[-L,L]$，再对固定 $L$ 乘大球截断。后一误差中的额外能量由
$C L^2 m^{-2}\int_{m<|x|<2m} P^2=o_m(1)$
控制。最后在紧区光滑逼近，按此顺序可使能量和 $\langle z,Pn_\phi\rangle$ 同时逼近。故 (14) 给出 (1) 的下界。取上确界时只要一列确定的角。

## 原先非共线场的二阶响应

在 (1) 的右边用 $p=\mathcal L F$ 配方。将 $z=p+u a$ 所得值减去 $z=p$ 处的值及 $u\langle a,F\rangle$，余下的是
$$
        \sup_{|H|=P}\{\ u\langle a,H-F\rangle
                                      -\tfrac12\mathcal E(H-F)\ \}.
                                                                    \tag{15}
$$
除以 $u^2$ 令非零实数 $u\to0$，此式趋于 (2) 右侧的一半。为看上界，取距上确界 $o(u^2)$ 的一列，$U=(H-F)/u$ 的能量有界，由对偶 Cauchy 和可选 $H=F$ 即得。取弱极限，因 $2F\cdot U=-u|U|^2$，局部 $L^2$ 有界保证极限属于 $\mathcal T_F$。用能量下半连续性。反过来，写 $F^\perp=(-F_2,F_1)$，任一 $U\in\mathcal T_F$ 都可由光滑紧支的 $\psi F^\perp$ 在能量范数中逼近。先乘大球截断，再在紧区用 $U\cdot F^\perp/P^2$ 的光滑逼近，因为 $P$ 在每个紧区有正下界。取 $H$ 为逐位置把 $F$ 转过角 $u\psi$，就得相应下界。

在统一角度余量及 $|a|\le C_a|p|$ 下，$A(p+u a)$ 在固定复圆盘内有全纯分支，条件图的锥无零用纵轴 $e$，如 (8) 后的估计仍有正规族紧性及全部固定阶矩上极限。由 (1) 对有理实数 $u$ 逐个收敛，任一子列全纯极限在该实区间上都等于 (1) 的确定值。该值连续，例如用 (15) 及有界能量近优解即可。故全纯极限唯一，二阶导数也依概率收敛，给出 (2)。上述全部固定阶矩界和插值把 (1)、(2)、(7) 的收敛也提升到每个固定有限次平均范数。

特别是 $\pi_p$ 下减去各自条件均值的受控磁窗有联合条件高斯极限，协方差用 (2) 极化。事实上 $k\ge3$ 阶条件累积量等于 $A$ 的相应 $k$ 阶导数乘 $t^{2-k}$，在每个固定有限次平均范数中都趋零。再由矩与累积量的关系及高斯矩确定性即可。这里没有将随机的条件均值的二阶涨落舍去；沿径向本来就会有来自给定资料的涨落。
