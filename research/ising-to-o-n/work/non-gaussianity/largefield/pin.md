# 在首次超额图上钉住主模并消去余矩阵

**研究推导，待复核。** 取[首次超额水平](level.md#结论)的全部条件及记号。固定有限 $N\ge3$，三维零场最近邻单位球面在偶周期磁化率端点的偶周期热力学极限，W、可积二荷纪录和磁根共同子列。取该文的充分小固定 $\delta>0$ 及所选 $q_R\to1$。本页另要求
$$
                          (1-q_R)/\tau\longrightarrow\infty .
$$
它允许从现有双层铁磁边里扣掉任意固定倍数的 $\tau vv^{\mathsf T}$，同时保留全部实际竖边。沿任一共同收敛子列，用 $\mathbb Q$ 表 $\mathbb Q_{q_R}$ 及其归一概率极限。令 $\beta=\lim_R\mathbb E_{\mathbb Q}(V^1)^2>0$，本页 $\beta$ 仅作方差。

## 结论

写 $Y_g=\sum_i g_i Y_i$，允许非负窗 $g$ 任意依赖格距，不必受 $v$ 的固定倍数支配。则
$$
 \boxed{\begin{aligned}
          v^{\mathsf T}g=1,\quad \tau g^{\mathsf T}K g\to0
        &\quad\Longrightarrow\quad
                 \eta Y_g-V\to0\quad\text{于所有固定阶均值},\\
           \|\tau A-\beta vv^{\mathsf T}\|_{\rm F}&\to0,\\
                    T-V{V'}^{\mathsf T}&\to0
                                  \quad\text{于所有固定阶均值}.
     \end{aligned}}                                                 \tag{1}
$$
最后一式比前两式多控制一条迹，包括空间微观模式的总和。因此在[联合极限 (2)](level.md#结论)中，$\rho$ 与主项一样只支在 $(u,u,uu^{\mathsf T})$ 上。这里未证明两者在 $u$ 上成比例，也没有排除 $\rho$。

## 对主磁窗施加负平方势

用 $J_R=q_R I+(1-q_R)vv^{\mathsf T}$ 表竖边空间矩阵。先记录两层差的次高斯界
$$
            \mathbb E_{\mathbb Q}e^{h\cdot(M-M')}\le e^{|h|^2/2}
                    \qquad (h\in\mathbb R^N).
$$
给定[带噪声的共同报告](level.md#联合极限)
$H=J_R^{1/2}(Y+Y')+G$ 后两层独立同律，$G$ 为事后独立加上的标准高斯。置 $H_v=\sum_i v_i H_i$，
$L_h=\mathbb E[e^{h\cdot(M-H_v/2)}\mid H]$。由 $H_v=M+M'+G_v$ 知 $\mathbb E L_h^2=e^{|h|^2/2}$，而差的指数矩恰是 $\mathbb E L_hL_{-h}$。用 Cauchy 即得。

固定 $L>0,x\in\mathbb R^N$。在 $\mathbb Q$ 下再乘
$$
      W_{L,x}= \exp\{-L V\cdot V'+Lx\cdot(V+V')-L|x|^2\}
             =\exp\{-L|(V+V')/2-x|^2+L|V-V'|^2/4\}
$$
并归一。此图仍为铁磁，竖边矩阵改成 $J_R-L\tau vv^{\mathsf T}$，实场沿 $x$。由上式的差模式界，固定 $L$ 时 $W_{L,x}$ 的所有固定矩都有统一上界，并且在格距极限中可换成 $e^{-L|V-x|^2}$。已知联合收敛且有更高矩界的变量均可带入。以下称为钉住的图，期望记作 $\langle\cdot\rangle_{L,x}$。极限次序总是先格距再 $L\to\infty$。

记归一极限中的 $V$ 边缘为 $\sigma$。则 $\sigma$ 有密度，在每个紧集上有严格正下界及有限上界。下界用[主项支配 (2)](level.md#结论)和 $\mathcal L(u)^2$ 严格正。为证上界，写
$$
           f_L(x)=(L/\pi)^{N/2}\int e^{-L|y-x|^2}\,d\sigma(y).
$$
$\log f_L$ 是 $|x|^2$ 的凹函数。确实在格点上先扣掉 $L V\cdot V'$，所得零场图上 $V+V'$ 为非负窗的磁读数，对其一轴加场的配分在场强平方上对数凹，由[磁根乘积](../onset/block.md#由零点做一维积分)即得。再减 $L|x|^2$ 及加常数，取格距极限得到断言。

$L\ge1$ 时，在每个固定球内 $f_L$ 有一致正下界。若 $|x|\le C$，在平方半径 $|x|^2$ 和 $(C+2)^2$ 间的四分之一到二分之一段，$f_L$ 至少是常数乘 $\sqrt{f_L(x)}$，只须考虑 $f_L(x)\ge1$。该段对应的圆壳有一致正体积，因而由总积分一得到 $f_L(x)$ 的一致上界。令 $L\to\infty$，这就给出密度结论，特别排除了超额质量在主磁窗上的奇异部分。

因此对几乎处处的 $x$，在钉住的图上先送格距再送 $L\to\infty$ 就可读到给定 $V=x$ 的极限条件律。这里对任一所需的有限维联合极限取可数个有界连续测试及其固定次矩，分别用高斯近似恒等核的 Lebesgue 微分。主项密度严格正，在每个这样的条件律内仍占严格正的质量。

## 正的弱磁窗

先说明对所有 $g\ge0$ 有
$$
              \tau g^{\mathsf T} A g\le
               C\big[(v^{\mathsf T}g)^2+\tau g^{\mathsf T}K g\big].
                                                                    \tag{2}
$$
在右边括号为一的尺度，$\eta Y_g$ 在只加主模耦合的 $\mathbb Q_0$ 下紧。确实按[主模线性化](pressure.md#只在线性化主模时通过临界值)取 $q=s=0$，可先将 $u$ 限在固定紧集，差模式权至多一。在 $u/\eta$ 的单层场下，均值的模至多 $|u|v^{\mathsf T}g/\eta$，由[单弱腿交错 (5)](../arrival/linear.md#一根弱腿的两场亲和度)。各方向方差至多 $C_u g^{\mathsf T}K g$，由[磁核比较 (1)–(2)](../harmonic/strong.md#一张有限图上的比较)，紧集内常数一致。

取回 $\mathbb Q$ 时，除至多 $2\delta+o(1)$ 的概率外，密度由固定常数控制，见[压强的水平](level.md#先取压强的一个水平)。而 $\mathbb Q$ 下的非负单窗 $\eta Y_g^1$ 由 Lee–Yang 四阶上界，有绝对常数的概率超过自身标准差的一半（取绝对值）。故对充分小固定 $\delta$ 有 (2)。还给出右边有界时各固定阶的统一矩界。

在 (1) 第一行条件下，进一步有 $\eta Y_g-V\to0$ 于 $\mathbb Q_0$ 概率。上面的实场中方差乘 $\tau$ 趋零。均值误差用[单弱腿 (5)](../arrival/linear.md#一根弱腿的两场亲和度)得到
$$
       |\eta\mathbb E_{u/\eta}Y_g-u|\le C_u\,\delta_g/\tau,
       \qquad
       \delta_g\le\tau\sqrt{51\tau\,g^{\mathsf T}K g}=o(\tau).
$$
后者正是[平方亏损 (1)](../continuation/decay/one.md#结论)和半正定核的 Cauchy。具体地，$B_v(f,h)$ 记该文 $B_v(f)$ 的极化，则 $\delta_g=B_v(g,v)$，$B_v(v,v)=\tau^2$。故在任何带 $W=\eta Y_g$ 的联合极限中，[主项支配](level.md#联合极限)仍成立，主项位于 $W=V$。这里 $W$ 只记这个磁读数。

钉住 $V=x\ne0$，沿 $x$ 取纵轴。正窗 $W$ 的横向投影 $W_\perp$ 在该条件律下有原点原子。它具有 $O(N-1)$ 对称性，且任一坐标的矩母函数没有虚轴外的零点。确实在格点钉住的图上，只需选横向为[实铁磁图的时间轴](../../continuity/cone-source.md#实铁磁图)，其余实场不限，沿非负窗使用锥定理。单横向读数为对称变量，有 Lee–Yang 根乘积和以其方差为参数的次高斯界。在两次极限中方差都收敛，故可在复紧集上传递，Hurwitz 保留无零区。

对至少二维的旋转不变随机向量，若有上述性质且在原点有原子，就恒等于零。事实上单轴特征函数在实无穷处趋于原点质量，按半径条件化后用非零球面的单坐标分布有密度即可。故其全部实零点只有有限个。次高斯界和全部零点为实给出特征函数是有限多项式乘 $e^{-c t^2}$，用偶性及 Hadamard 分解。实无穷处的严格正极限迫使整个函数恒为一。这一步用到 $N-1\ge2$。

所以条件下 $W_\perp=0$。而钉住图的纵向方差至多为一份横向二阶矩，由[真实场协方差 (1)](../../continuity/real-wick.md#被标记的一条路)逐点使用后以非负权求和。故 $W$ 在给定 $V=x$ 后确定。因主项有正质量，只可能 $W=x$。这证明 (1) 第一行的概率结论，再由 (2) 升到各固定矩。

## 磁核的平方范数

给定 $\epsilon>0$，对所有非负 $g$ 有
$$
       \tau g^{\mathsf T}A g\le
            (\beta+\epsilon)(v^{\mathsf T}g)^2+
                                  C_\epsilon\tau g^{\mathsf T}K g
                                                                    \tag{3}
$$
于充分大的 $R$。若不成立，可归一至 $v^{\mathsf T}g=1$ 并取反例令 $C_\epsilon\to\infty$，由 (2) 必有 $\tau g^{\mathsf T}K g\to0$，与第一行已证结论矛盾。

$A$ 具有非负向量的秩一分解，因为给定第一坐标绝对值及其余坐标后，第一坐标的符号是铁磁 Ising，在全双层图作[符号簇分解](../harmonic/strong.md#两次正分解)再限制回第一层即可。故 (3) 可以与 $\tau A$ 作迹乘积。得到
$$
      \|\tau A\|_{\rm F}^2\le
               (\beta+\epsilon)\tau v^{\mathsf T}A v
            + C_\epsilon\tau\|K\|_{\rm F}\|\tau A\|_{\rm F} .
$$
使用[首次超额图 (1)](level.md#结论)的界和 $\|K\|_{\rm F}=O(1)$，再令 $\epsilon\downarrow0$，即得 (1) 第二行。

## 消去横向的重叠迹

在钉住 $V=x$ 的图中选任一单位横轴 $n$，写
$$
       A^n_{ij}=\langle Y_i^n Y_j^n\rangle_{L,x},\qquad
       C^n_{ij}=\langle Y_i^n {Y'_j}^n\rangle_{L,x},\qquad
       T_n=n^{\mathsf T}Tn .
$$
$A^n,C^n$ 逐项非负，且 $A^n\pm C^n\succeq0$，故 $\|C^n\|_{\rm F}\le\|A^n\|_{\rm F}$。置 $P=I-vv^{\mathsf T}$。每个固定 $L,x$ 满足
$$
                      \|\tau P A^n P\|_{\rm F}\to0 .                 \tag{4}
$$
证明时抽两组独立的钉住图，取两组第一层的横向向量 $Y^n,\widetilde Y^n$。$\tau (Y^n)^{\mathsf T}P\widetilde Y^n$ 在两组**未钉住**的 $\mathbb Q$ 下二次均值趋零，由 (1) 第二行。其四阶乃至各固定阶有界，按[独立图的重叠 (2)](center.md#同一图或两份独立图上的重叠)和主模磁矩界即可。钉住密度的二阶有界，故该读数在两组钉住律下二次均值也趋零。而这最后的二阶矩恰是 (4) 左侧的平方。

在 $L\to\infty$ 时，$\tau v^{\mathsf T}A^n v$ 的格距极限趋于零，因为它读的是已钉住的主磁窗横分量的二阶矩。由半正定性，$\|\tau P A^n v\|^2\le\|\tau P A^n P\|_{\rm F}\,\tau v^{\mathsf T}A^n v$。所以
$$
                         \lim_{L\to\infty}\limsup_R
                                     \tau\|A^n\|_{\rm F}=0 .        \tag{5}
$$

在这一图上取同一横轴的四枚腿，位于 $i,i',j,j'$，撇号为第二层。沿横轴的右半平面稳定性不受实纵场影响，所有奇次矩为零，偶次矩非负，由条件符号图即知。对四枚腿与空表用[偶数交换 (3)](../radiallaw/charge.md#任意标号同时换表)，得到
$$
   \sqrt{\langle Y_i^n{Y'_i}^n Y_j^n{Y'_j}^n\rangle_{L,x}}
          \ \le\ \sqrt{C^n_{ii}C^n_{jj}}+A^n_{ij}+C^n_{ij}.
$$
平方后求和，第一项的平方恰与均值平方抵消。故
$$
       \operatorname{Var}_{L,x} T_n\le
          4\tau\|A^n\|_{\rm F}\langle T_n\rangle_{L,x}
                        +4\tau^2\|A^n\|_{\rm F}^2 .                 \tag{6}
$$
在几乎处处 $x$，钉住两次极限可传递 $T$ 的一、二阶矩。由 (5)–(6)，给定 $V=x$ 的 $T_n$ 必为常数。主项占严格正质量，且 $T_n$ 在主项上为零，故这个常数为零。可以同时对 $x^\perp$ 内任一组正交基使用，先对 $T$ 的固定坐标混合矩选取共同的 Lebesgue 点即可。

## 纵向的重叠迹

令 $e=x/|x|$，$m_i=\langle Y_i^e\rangle_{L,x}$，第二层均值相同。逐对用实际场下的协方差比较，得
$$
        |\langle T_e\rangle_{L,x}-\tau\|m\|^2|
                            \le\langle T_n\rangle_{L,x} .
$$
固定 $L,x$ 时，$\tau\|Pm\|^2\le C_{L,x}\|\tau P A P\|_{\rm op}\to0$，对任意单位空间向量在未钉住的图上用密度和读数的 Cauchy。其余部分 $\tau(v^{\mathsf T}m)^2=\langle V^e\rangle_{L,x}^2$ 在两次极限下趋于 $|x|^2$。结合横向结论，得到
$$
                    \mathbb E[T_e\mid V=x]=|x|^2 .
$$
由[余矩阵的半正定性 (2)](level.md#结论)，这就使整个 $T-VV^{\mathsf T}$ 为零。每个联合聚点都成立，结合小指数矩得 (1) 末行。

因此在本页的尺度下，按任意固定小实数 $z$ 把 $q_R$ 改成 $q_R+z\tau$，压强比仍趋于一。确实倾斜因子为 $e^{z\tau B}$，由 (1) 和小指数矩即可。这里保留了方向和迹的消失，还可能有 $B$ 本身不紧而 $\tau B\to0$，因此不能由此把 $q_R$ 一步移到一。
