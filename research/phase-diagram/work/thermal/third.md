# 三阶共同旋转相消后的块和

三维最近邻单位球面，任意有限 $N\ge2$，逆温度在有序集内的任一紧区间。原场 $hT$，自旋 $s=(T,z)$，$z$ 为横向向量。记 $D_b$ 为使 $D_b z_c=\delta_{bc}T$、$D_b T=-z_b$ 的共同转动。沿用原单元[二阶旋转](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)和[不变量估计](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md)。本页的要点是在最后一次求和中直接使用**完整自旋的共同旋转**，不让条件分部里的边界误差传给下一阶。下文为研究推导，待复核。

## 结论

先在边长 $L$ 为二次幂的周期盒，$L^{-2}\le h\le h_0$，$h_0$ 足够小，记概率为 $\mu$，$M=\mu T_i$。以二次幂边长 $n$ 铺成不交的立方块 $B$，置
$$
             x_B=n(\overline T_B-M),\qquad y_B=\sqrt n\,\overline z_B .
$$
对任一边长 $R\ge n$ 的上级二进立方体 $Q$，给每个 $n$ 块取
$$
            F_B=n^{-1}P_B(x_B,y_B),\qquad
            U=\sum_{B\subset Q}|B|F_B .
$$
多项式的次数固定、系数一致有界，可随场、温度、位置和体积变化。若逐块对任意 $1\le j\le3$ 和任意指标都有
$$
                 \mu D_{b_1}\cdots D_{b_j}F_B=0 ,
$$
则对 $1\le p\le3$，
$$
     \boxed{\qquad
               \|U-\mu U\|_p\le C_p R^{3/2}\sqrt n .
        \qquad}                                                      \tag{1}
$$
常数还可依赖分量数、有序紧区间和多项式界。$n=1$ 时这给单点读数在三阶相消后的体积阶方差。[二阶相消的对数](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/logarithm.md)在这里已不需要。对固定 $n,R$，若多项式连同相消条件能经周期逼近传递，则 (1) 也传至正场态及零场定向纯态。后面给出[斜轴的用法](predict.md)和[真实温度导数的用法](ratio.md)。

## 只用完整旋转源的一次估计

下文对 $G_B$ 为 $n^{j/2-1}$ 乘上述变量的有界系数多项式、$0\le j\le3$ 作计算。置
$$
          V=\sum_{B\subset Q}|B| G_B,\qquad
          H_i=\mathcal R_i V ,
$$
$\mathcal R_i$ 为只在 $i$ 点作每个 $D_b$ 的向量。取与 $Q$ 同一嵌套铺砌，$H(C)=\sum_{i\in C}H_i$。对 $q\ge2$ 记
$$
   \mathcal B_q(H)=
       \sum_{l<L}l^{-1/2}
           \left(\sum_{C\in\mathcal B_l}\|H(C)\|_q^2\right)^{1/2}
                   +(h L^3)^{-1/2}\|H(\Lambda)\|_q .
$$
$l$ 只走二次幂，$\Lambda$ 是全图。下证
$$
         \boxed{\quad
             \|V-\mu V\|_p\le C_p\big(n^{j/2}R^{3/2}
                                      +\mathcal B_{q}(H)\big).
               \quad}                                               \tag{2}
$$
这里取 $2\le p\le4$、任一固定 $q>p$，常数可依赖这两阶数。

### 条件量的大小

按[纵向条件符号](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)记
$$
     r_i=|T_i|,\qquad m_i=\mu(T_i\mid z),\qquad
     F=\mu(V\mid z),\qquad a_i=\operatorname{Cov}(V,T_i\mid z),
                  \qquad b_i=m_i\partial_{z_i} F .
$$
对每个固定 $q\ge2$ 有某个 $\kappa>0$ 使
$$
   \begin{aligned}
       \|V-F\|_q&\le C_q n^{j/2}R^{3/2},\\
       \|a_i/r_i\|_q+\|b_i/m_i\|_q
                &\le C_q n^{j/2}e^{-c_q\operatorname{dist}(i,Q)^\kappa}.
   \end{aligned}                                                     \tag{3}
$$
这里需要系数在块长上精确，给出证明。由[两阶旋转 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)，$x_B,y_B$ 的全部固定阶矩有界，$T$ 的一阶旋转均值为零。写 $x_B=\widehat x_B+\xi_B$，其中 $\widehat x_B=\mu(x_B\mid z)$，$\xi_B=n^{-2}\sum_{i\in B}(T_i-m_i)$。

给定 $z$，对 $k\ge2$ 个位置上 $T$ 的条件累积量记为 $c(i_1,\ldots,i_k)$，一阶取 $m_{i_1}$。由[条件累积量的分组](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/window.md#一任意源的块和)，$k\ge2$ 时有
$$
          \|c(i_1,\ldots,i_k)\|_q
                 \le C_{k,q}e^{-c_{k,q}\operatorname{diam}\{i_1,\ldots,i_k\}^\kappa}.
$$
一个 $T_i$ 改为符号 $T_i/r_i$ 时也成立。对任一 $k\ge1$，$\partial_{z_i}c$ 有把 $i$ 加入直径的同样界。说明求导的细节。先在每个矩中求和第 $i$ 个符号，显式 $T_i$ 的乘积改为 $r_i^{2a}$ 或 $r_i^{2a+1}\tanh(r_i H_i)$，$H_i=h+\beta\sum_{j\sim i}T_j$。其关于 $r_i^2$ 的导数一致有界，得分为 $H_i\tanh(r_i H_i)/(2r_i)$，也一致有界。更确切地，给每个 $T_{i_l}$ 加独立源，在对数配分对 $r_i^2$ 求导后再取源偏导，所得是这个得分与各标签的条件累积量，以及同点源先作用在得分上的项。同点源只给一致有界的邻域读数，余下各位置仍作为累积量的标签。跨组累积量用同一分组法，把相隔的两组矩换为乘积后消去，得所需直径界。$\partial_{z_i}$ 仅多一有界因子。

对 $k\ge2$ 个 $\xi_B$，条件累积量的 $q$ 范数因而至多为
$$
       C_q n^{3-2k}
            \exp\left(-c_q\max_{l,l'}\operatorname{dist}
                                    (B_l,B_{l'})^\kappa\right).
$$
一个位置求和付 $n^3$，其余按直径尾可和。特别 $n^{3-2k}\le n^{-k/2}$。在条件累积量中多放一个固定位置的符号时，不必支付 $n^3$。对原条件累积量求 $\partial_{z_i}$ 也只需 $C n^{-2k}$ 乘包含 $i$ 的块直径尾，其中 $k=1$ 对应 $\widehat x_B$。又 $\partial_{z_i}y_B=n^{-5/2}\mathbf1_{i\in B}$ 乘恒等阵。展开 $G_B$ 在 $\widehat x_B,\xi_B,y_B$ 上的多项式，条件矩按累积量分拆，对各项用 Hölder，故 $a_i/r_i$ 及 $\partial_i F$ 每块均至多付
$$
             C n^{2+j/2} n^{-2}
                   e^{-c\operatorname{dist}(i,B)^\kappa}.
$$
求和即得 (3) 第二行。

对 (3) 首行，取偶整数阶 $q$，展开 $V-F$ 的 $q$ 次幂再给定 $z$。每个块多项式因子都已扣掉自身的条件均值，所以只保留该因子至少一枚 $\xi$ 标签与另一因子在同一累积量中的分拆。准确地说，若一个因子的全部标签都在其自身内配完，它的两种中心化选择相消。重复的块按不同因子编号。故至少有 $q$ 枚标签，每个因子最少获得 $n^{-1/2}$ 的因子。以累积量将这些多项式因子连成分组，分组数至多 $q/2$，每组内的块相互距离有可和的拉伸指数尾。按生成树逐个求和，每组至多支付 $C_q(R/n)^3$，因为不交块到固定块的距离尾可和。剩下的 $\widehat x,y$ 的幂用固定阶矩。开 $q$ 次根后为
$$
                   C_q n^{2+j/2} n^{-1/2}(R/n)^{3/2},
$$
正是 (3)。

### 先移到代表点再分部

令 $w_i=\partial_{z_i}\psi$，$\mathcal L$ 为单符号投影算子。设 $A(z)$ 是光滑乘子。用[不读本点的代表](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/representative.md)，置 $u_i=w_{p_i}$。对
$$
                 \mu\sum_i A b_i\cdot w_i
$$
先将 $w$ 换为 $u$。依[带乘子的电阻界 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#二分部测试的乘子)中的起点步骤和 (3)，代价至多
$$
          C_p n^{j/2}R^{3/2}\|A\|_{2p/(p-2)}\|\mathcal L\psi\|_2.
                                                                    \tag{4}
$$
$p=2$ 用无穷范数。对移后项按[完整转动分部 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#一隐去纵向符号后的源)，有
$$
     \mu\sum_i A b_i\cdot u_i
        =\mu\sum_i A H_i\cdot u_i
             +\mu\sum_i A a_i g_i(u)
             +\mu\sum_i a_i u_i\cdot\partial_i A ,
$$
其中 $g_i(u)=\operatorname{div}_i u_i+
                         \beta\sum_{j\sim i}(u_i-u_j)\cdot z_j$。
$H_i$ 在此处读完整自旋。由于代表 $p_i$ 不读 $z_i$，散度只需作用在 $w_{p_i}$ 上。[原不变量证明第二节](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/invariant.md#二移动分部中的测试)对 $a_i g_i(u)$ 的边差、散度两项分别用局部电阻和平方恒等式中的 $M_{i,p_i}|\partial_i w_{p_i}|^2$，此处同样可用。由 (3)，取 $p=2$ 时正是 (4) 的界。$2<p\le4$ 时以 Hölder 给乘子 $2p/(p-2)$ 阶，余下需控制
$$
  \left\|\frac{a_i}{\sqrt{M_{i,p_i}}}\right\|_p
       \le C_p n^{j/2} e^{-c_p\operatorname{dist}(i,Q)^\kappa}.
$$
将左边范数内的量写为 $(a_i/r_i)\sqrt{r_i^2/m_i}\sqrt{m_i/M_{i,p_i}}$，用[代表估计 (1)、(2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/representative.md#结论)。第一、三因子可用任意固定阶，第二因子可用严格小于六的阶数，故有此界。这也是本页只传递有限区间内阶数的原因。

对任意随机向量表 $Z_i$，即使它还读完整自旋，[带权逐级分散](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/weighted.md#二分部测试的乘子)在代表点之后的证明直接给
$$
             \left|\mu\sum_i A Z_i\cdot u_i\right|
               \le C_p \|A\|_{2p/(p-2)}
                      \mathcal B_{q}(Z)\|\mathcal L\psi\|_2.
$$
这里只用确定性地分散各块和，然后 Hölder，不对 $Z$ 求导。将所引估计原用的 $2p$ 换成 $q>p$，只需给代表点之间的电阻平方根以及顶层质量倒数平方根用 $(1/p-1/q)^{-1}$ 阶矩。二者可用任意固定阶。第一项取 $Z=H$ 即可。

为处理末项，先对 $p=2$ 取 $A=1$，它消失。用像稠密性得 (2)。记
$$
       B_*=n^{j/2}R^{3/2}+\mathcal B_{q}(H),\qquad F_0=F-\mu F.
$$
对 $2<p\le4$，取 $\varphi(t)=(t^2+B_*^2)^{p/4}$，$A=\varphi'(F_0)$。则
$$
    \|A\|_{2p/(p-2)}\le C_p(B_*+\|F_0\|_p)^{p/2-1},
          \qquad |\varphi''|\le C_p B_*^{p/2-2}.
$$
末项由分散估计换用乘子 $\varphi''(F_0)$、指数参数 $2$ 和 $Z_i=a_i\partial_i F$。由 (3) 直接加总，
$$
               \mathcal B_4(Z)\le C n^j R^{5/2}\le C B_*^2.
$$
事实上 $l\le R$ 时每级费用至多 $C n^j l R^{3/2}$，用每块 Cauchy 和距离尾平方和。$l>R$ 用全部范数之和 $C n^j R^3$ 再乘 $l^{-1/2}$，顶层用 $hL^3\ge L$。

合用上述各项及真实场投影，按像稠密性有
$$
    \operatorname{Var}\varphi(F_0)
       \le C_p\left[B_*^2(B_*+\|F_0\|_p)^{p-2}+B_*^p\right].
$$
已证的 $p=2$ 情形给 $\|F_0\|_2\le C B_*$。因 $p/2\le2$，有 $(\mu\varphi(F_0))^2\le C B_*^p$，而 $\mu\varphi(F_0)^2\ge\|F_0\|_p^p$。吸收后用 (3) 首行，证明 (2)。

## 分级传递

现在以 $U_j(Q)$ 表示把 (1) 中 $F_B$ 换成 $D_{b_1}\cdots D_{b_j}F_B$ 的和，$0\le j\le4$。每个相应块读数都形如上面的 $G_B$。确实
$$
                   D_b x_B=-\sqrt n\,y_{B,b},\qquad
        D_b y_{B,c}=\delta_{bc}\sqrt n\,(M+x_B/n).
$$
所以每转动一次至多增加因子 $\sqrt n$。对 $j\le3$ 用 (2)。当 $C\subset B$ 的边长 $l\le n$ 时，
$$
    \sum_{i\in C}\mathcal R_i U_j
             =|C|D G_B+|C|\,\nabla_{\overline s_B}G_B
                              \cdot \mathcal R(\overline s_C-\overline s_B).
$$
按转动分量分别书写，$\mathcal R$ 作用在所示向量上是固定线性映射。由两种块变量的矩界，$\|\overline s_C-\overline s_B\|_q\le C_q l^{-1/2}$，而 $\|\nabla_{\overline s_B}G_B\|_q\le C_q n^{j/2}$。故上式的 $q$ 阶范数至多 $C_q n^{j/2} l^{5/2}$，其中 $D G_B$ 用 $C_q n^{(j-1)/2}$。这部分在 (2) 中合计 $C_q n^{(j+1)/2}R^{3/2}$。

$n\le l\le R$ 时，完整转动和恰为 $U_{j+1}(C)$，没有边界误差。超过 $R$ 的块只剩整个 $U_{j+1}(Q)$，其费用由 $R$ 级控制。记 $T_{j,q}(l)$ 为 $U_j(C)$ 的 $q$ 范数上界，取遍所用的转动次序与 $l$ 块。由 (2)，
$$
    \|[U_j(Q)]\|_p\le C_p R^{3/2}\left(
              n^{(j+1)/2}+\sum_{n\le l\le R} l^{-2}T_{j+1,q}(l)
                                   \right),
$$
其中 $[\ ]$ 表示中心化。每次取 $q=p+1/4$，从 $j=0$ 到 $j=3$ 只需将所用的 $p$ 从三提高到 $3+3/4$。$T_{4,q}(l)\le C_q n l^3$ 直接用三角不等式。$j=3,2,1$ 的中心化项就是原项，因此依次得到
$$
 \begin{aligned}
      T_{3,p}(R)&\le C_p n R^{5/2},\\
      T_{2,p}(R)&\le C_p n R^2,\\
      T_{1,p}(R)&\le C_p n R^{3/2}(1+\log(R/n)).
 \end{aligned}
$$
最后 $j=0$ 时，$\sum_{l\ge n} n l^{-1/2}(1+\log(l/n))\le C\sqrt n$，得 (1)。
