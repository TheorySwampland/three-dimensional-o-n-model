# 把圆柱上的初始时间按离边界的距离选取

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，采用[有序磁窗的真实割线假设 (1)](../cofinal/ordered.md#圆柱径向隙)和[固定光滑初态的变分](../cofinal/retarded.md)。本页在该公式已经适用的磁场上工作。维三实标量初级写为 $A$，要求内部不变且 $\lambda_A=0$。时间坐标为共形圆柱实时间，$D=D_{\rm p}$，$\Lambda=1+D$，$Y_A(s,x)=e^{isD}Y(A,x)e^{-isD}$，$x\in S^2$。$\|\xi\|_j=\|\Lambda^j\xi\|$。在同一张区域表中用一份初始时间分布，允许各份磁窗有不同、任意小的边界余量。

## 片和目标

取圆柱零面上的开片 $P$。其边界属于一份固定闭集 $\Gamma$，由有限条有限长分段光滑弧及有限点组成。要求 $P\cap\Gamma=\varnothing$。在实际用途中可以取一份有隙条件信息的各互不相交槽边缘的并，不能再放入横穿某槽内部的其它切线。片的圆柱发展为
$$
             \mathcal O(P)=\{(t,n): n\in P,\quad
                              |t|<\operatorname{dist}(n,P^c)\}.
$$
磁窗光滑紧支在这份开发展中，允许只用[原磁门](../cofinal/duet.md#唯一计费的操作)所需的紧内小双锥。所有距离为圆球角距。若有多片，则各槽可以共用满足上述条件的 $\Gamma$。记
$$
              d(x)=\operatorname{dist}(x,\Gamma),\qquad
                  a_k=2^{-k}\quad(k\ge0).
$$
存在一列 $x$ 依赖的光滑实时间概率核 $\chi_{[k]}(s,x)$，其支撑满足
$$
                   |s|\le c(d(x)+a_k),\qquad c<1/8 .
$$
取 $D^{-1}$ 在真空上为零，以 $dn$ 表球面积元。置
$$
     v_k=\int_{S^2}\!\int_{\mathbb R}
             \chi_{[k]}(s,x)e^{isD}D^{-1}Y(A,x)\Omega\,ds\,dx .
$$
对 $j\ge0$，$0<\beta<1$，有
$$
  \boxed{\begin{aligned}
      \|v_k\|_j &\le C_{\Gamma,j} a_k^{-j-1/2},\\
      v_k&\longrightarrow v_\Gamma
                         \text{ 于 }\mathcal H_{-1/2-\beta}.
  \end{aligned}}                                                     \tag{1}
$$
这些向量均在 $A$ 所生子表示或其相应完备化中。对磁窗 $F=Y_\sigma(f)$，存在从共同光滑域到自身的对称变化 $\dot F_\Gamma$，与片外的光滑卷积对易。对每一固定非负整数 $j$ 有有限整数 $B$ 使
$$
      \boxed{\qquad
            \|\dot F_\Gamma\xi\|_j
                       \le C_j\|f\|_{C^B}\|\xi\|_B .
             \qquad}                                                \tag{2}
$$
重要的是常数和阶数不要求 $f$ 的支撑离片边界有共同正余量。

对任一固定磁窗词或[可用 Gevrey 窗的有限酉门](../cofinal/series.md#含一枚修正时的公式) $W$，按乘积和指数的变分法则定义 $\dot W_\Gamma$。有
$$
 \boxed{\quad
    \lim_i\frac{\omega_{Q_i}(W)-\omega_{P_i}(W)}{b_i}
        =\langle v_\Gamma,W\Omega\rangle
               +\langle\Omega,Wv_\Gamma\rangle
               +\langle\Omega,\dot W_\Gamma\Omega\rangle .
      \quad}                                                        \tag{3}
$$
第二项用 $W^*\Omega$ 的光滑性读取。更强的是对给定有限表和充分大的 $k$，可以把 (3) 中的 $v_\Gamma$ 换成 $v_k$ 而不改等式。这里 $k$ 的这一下限可以依赖有限表。没有将 $v_\Gamma$ 同负阶梯度直接作 Hilbert 内积。

## 时间核与局部交换子

取非负 $\chi\in C_c^\infty((-1,1))$，积分为一。令 $\chi_k(s)=(\gamma a_k)^{-1}\chi(s/(\gamma a_k))$，$\gamma>0$ 充分小。选光滑实函数 $r_0=1,\ 0\le r_{k+1}\le r_k$，$k\ge1$ 时 $r_k$ 在 $d\le a_k$ 为一、在 $d\ge 2a_k$ 为零，且 $\|r_k\|_{C^l}\le C_l a_k^{-l}$。可对 $d\le 3a_k/2$ 的指标作半径 $a_k/4$ 的光滑正平均，旋转群上的小核即可。令
$$
          \chi_{[k]}=\sum_{l<k}(r_l-r_{l+1})\chi_l+r_k\chi_k .
$$
每处只给总质量一。$r_l-r_{l+1}$ 非零处 $d\ge a_{l+1}$，故有规定的支撑。令 $g_l(s)=\int_s^\infty\chi_l(t)\,dt$，定义
$$
    B_l=\int r_{l+1}(x)[g_{l+1}(s)-g_l(s)]Y_A(s,x)\,ds\,dx .
$$
它是光滑实窗，支在 $d(x)\le a_l,\ |s|\le\gamma a_l$。按 Fourier 约定 $\widehat f(u)=\int e^{ius}f(s)\,ds$ 有
$$
                   v_{l+1}-v_l=i B_l\Omega .
                                                                    \tag{4}
$$
事实上 $\partial_s(g_{l+1}-g_l)=-(\chi_{l+1}-\chi_l)$，两份核的差在频率零为零，而维三标量在真空上没有零分量。

将[固定初态的变化 (1)](../cofinal/retarded.md#公式)从 $\chi_0$ 起逐次改为
$$
         \dot F_{[k]}=\dot F_{\chi_0}
                                +i\sum_{l<k}[B_l,F] .
                                                                    \tag{5}
$$
这恰为在原公式中把 $g_{\chi_0}(s)$ 改为 $\int_s^\infty\chi_{[k]}(u,x)\,du$，$x$ 是维三场的位置。核差已是光滑紧支，正则化时在场的时间变量卷积，再送参数到零即可。对每个有限 $k$，(3) 的右边取 $v_k$ 及 (5) 与原来的固定初态等式相同。确实单步在整词上增加 $i[B_l,W]$，与 (4) 的两份向量项精确相消。对门指数也如此，沿[酉演化的共同光滑域](../comparison/gate.md#沿酉演化传播)求导并积分即给交换子等式。所有操作仅用光滑域上的实对称性，未对 $B_l$ 的自伴扩张作选择。

设 $\rho=\inf_{\operatorname{supp} f}(\operatorname{dist}(n,P^c)-|t|)>0$。若 $2a_l<\rho$，$B_l$ 的窗与 $f$ 类空。因为 $\operatorname{dist}(n,\Gamma)=\operatorname{dist}(n,P^c)$，有
$$
       \operatorname{dist}(n,x)\ge |t|+\rho-a_l > |t-s| .
$$
所以 (5) 对充分大的 $k$ 准确稳定。记其稳定值为 $\dot F_\Gamma$。

为证该值在 $\mathcal O(P)$ 内局部，取 $a_k$ 远小于 $\rho$。对 (5) 合并后的场对作[原先的时间正则化](../cofinal/retarded.md#单窗的图阶与局域性)，将维三场的实际时间改为 $s'=s+u$，$|u|<\eta$，$\eta\ll\rho$。类空处的交换子为零，故只需考虑
$\operatorname{dist}(n,x)\le |t-s'|$。剩下的两种情况如下。

* 若 $|s|>c(d(x)+a_k)$，则系数非零要求 $s$ 介于零与 $t$ 之间。于是
$\operatorname{dist}(x,P^c)\ge\rho+|s|-\eta$，仍留正的时间余量。
* 若 $|s|\le c(d(x)+a_k)$，由三角不等式有
$$
                    (1+c)d(x)\ge\rho-c a_k-\eta .
$$
且 $x$ 必在 $P$ 内。否则从 $n$ 到 $x$ 的测地段先穿过 $\partial P$，长度至少 $|t|+\rho+d(x)$，与上界 $|t|+c(d(x)+a_k)+\eta$ 矛盾。因此 $\operatorname{dist}(x,P^c)-|s'|\ge (1-c)d(x)-c a_k-\eta$，仍有 $\rho$ 固定倍数余量。

以上不等式允许在类空边界外多留一小圈，再取光滑截止。故正则化后的变化可在 $\mathcal O(P)$ 的一个紧内区读出，同补片中的群光滑卷积对易。送 $\eta\downarrow0$ 后保留该性质。这一步只要求保留整个槽的发展，不要求在同一枚原磁窗的小双锥中实现变化。

## 窗的图阶无边界倒数

由[单位球面能带界 (4)](../copy/cylinder.md#球面和正半径)，任何固定整数 $j\ge0$，对所用标签 $u=A,\sigma$ 有某个 $M=M(j)$ 使
$$
       \|Y_u(g)\xi\|_j\le C_j\|g\|_{C^M}\|\xi\|_M
$$
于一份固定紧时间段。具体在单位带对之间以能带中心差为整数频率，提出后相位的各阶导数至多为固定常数，时间上分部积分任意次，再对各带作平方和。故 $B_l$ 在所需的任一固定对图阶中至多多付 $C a_l^{-M}$，$M$ 可依赖目标阶。对 $\dot F_{\chi_0}$ 直接用[原有图界 (4)](../cofinal/retarded.md#单窗的图阶与局域性)，此处 $\gamma$ 固定。

在 $[B_l,F]$ 中可将 $f$ 换成它在
$\operatorname{dist}(n,P^c)-|t|\le 4a_l$ 上的光滑截取。截取函数在该差不超过 $2a_l$ 时为一，$j$ 阶导数上界 $C_j a_l^{-j}$，用 Lipschitz 距离函数的光滑局部平均即可。未取的部分与 $B_l$ 的支撑类空，所以由[局域性](../copy/covariant.md#共同域和局部代数)此替换精确。记截下的窗为 $f_l$。因 $f$ 的零延拓在发展边界上连同全部导数为零，任给 $p,q$ 有
$$
                    \|f_l\|_{C^p}
                        \le C_{p,q}a_l^q\|f\|_{C^{2p+q}}.
$$
在球面坐标不动时沿时间向近侧边缘走到 $|t|=\operatorname{dist}(n,P^c)$，对截取前的每份导数使用 Taylor 公式即可。乘过截止的各次导数可同时支付。故可用足够大的固定 $q$ 吸收两种次序的场乘积损耗，再多留 $a_l$ 作求和。得到 (2)。同理，若需任意固定次幂 $a_k^q$ 的图余量，只须增大窗导数阶。

于是对[任一有限的局部门列](../cofinal/retarded.md#一份局部等距列的代价)，其变化 $b=\dot V_{\rm out}\Omega$ 在此分配下满足
$$
                   \|b\|_j\le C_j p_L(1+p_L)^L,\qquad
                      p_L=\sum_{\rm 门}\|f\|_{C^L}.
                                                                    \tag{6}
$$
存在所需的有限 $L$。确实 (2) 可张量辅助恒等，在门的积分式前后套用[任意有限次试验的图阶界](../comparison/gate.md#沿酉演化传播)，再逐门相加即得。此处不再付一份由全表最小支撑余量给出的负幂。由真实槽局域性及等距列恒等式的微分，$b$ 也满足[只在补片上检验 (1)](../selection/lift.md#允许的变化)，故[单槽上界 (2)](../selection/lift.md#允许的变化)及该文 (5) 可直接用。为避免除以 $\|b\|$，对辅助分量的约化态取图阶矩后再乘回 $\|b\|^2$，不超过 $\|b\|_4^2$ 乘所需固定常数。特别固定几何、固定横截宽度下，一槽的误差上盖可取
$$
                  C (1+p_L)^L
                          \sqrt{\varepsilon\log(e/\varepsilon)}
$$
增大 $L$ 后成立。这里 $\varepsilon$ 及给定槽的附加精度按所引单槽估计选择。本页未证明门费满足这一误差趋零所需的增长率。

## 球面局部积分的精确能带次数

证明 (1)。记 $P_j=\mathbf1_{\{3+j\}}(D)$，$j\ge0$。对球面函数 $f$ 有
$$
     \left\|P_j\int_{S^2} f(x)Y(A,x)\Omega\,dx\right\|^2
                               \le C (1+j)^3\|f\|_2^2 .
                                                                    \tag{7}
$$
由[球面标量两点式](../secant/cylinderpulse.md#圆柱频率)，左侧的核除去 $\|A\|^2$ 为 $C_j^3(x\cdot y)$，这里
$$
        (1-2zt+z^2)^{-3}=\sum_{j\ge0}z^j C_j^3(t).
$$
在 $t=\cos\theta$，将左侧分为 $(1-ze^{i\theta})^{-3}$ 及其共轭系数的幂级数，得 $|C_j^3|\le C(j+1)^5$。另一面，由两次 $t$ 导数有
$$
        C_j^3(\cos\theta)=\frac18
             \left(\frac1{\sin\theta}\partial_\theta\right)^2
                        \frac{\sin((j+3)\theta)}{\sin\theta}.
$$
故在 $(j+1)\sin\theta\ge1$ 上有 $|C_j^3|\le C(j+1)^2/\sin^3\theta$。两区按 $\sin\theta\,d\theta$ 积分均至多 $C(j+1)^3$。用 Schur 估计得到 (7)。这里不需要逐个角频求维数。

因 $\Gamma$ 的固定有限条弧有有限长度，$\|r_{l+1}\|_2^2\le C_\Gamma a_l$。而 $g_{l+1}-g_l$ 是同一光滑紧支函数以 $a_l$ 为单位的缩放，故由 (7)，
$$
         \|P_j B_l\Omega\|^2
                 \le C_{\Gamma,N} a_l^3(1+j)^3(1+j a_l)^{-N}.
$$
给定 $u>-2$，乘 $(4+j)^{2u}$ 取充分大的 $N$ 相加，得
$$
                 \|B_l\Omega\|_u\le C_{\Gamma,u} a_l^{-1/2-u}.
                                                                    \tag{8}
$$
在 $u\ge0$ 用 (4) 自粗到细相加，$u=-1/2-\beta$ 时尾从 $l=k$ 开始至多 $C a_k^\beta$，这证明 (1)。常数至多随覆盖总长度与弧数的平方根增加，加固定常数即可。在任何固定磁门表中，$W\Omega,W^*\Omega$ 在所有正图阶内，故可将 (4)、(5) 的逐级相消传到 $v_\Gamma$。因 (5) 已经稳定，(3) 在所有更细的 $k$ 上逐次准确成立。

这份初始标记一般只在负阶空间中有界。固定仪器对应的真空对数若由有限磁门矩阵拉回，作用真空后在所有正图阶中，故 (3) 确定其实际插入。对一列逐渐精细的仪器，仅凭[真实负阶梯度极限](prefix.md#检测精度)不能将二者直接配对。尤其需要核对沿收窄区域的联合极限。
