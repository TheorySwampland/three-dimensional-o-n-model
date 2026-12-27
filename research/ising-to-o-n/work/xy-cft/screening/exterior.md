# 南极测试的一形式提升

**S65，固定共形聚点上的推导，待复核。** 取[双重零频 (5)](zero.md#保球端项)检测维三标量的特殊测试，按[绝对链 (4)–(7)](../operator/dual.md#三维绝对链)把它从加法梯度提升到一般一形式。可直接用球外的一次积分和真场共形速度，保球等变关系成立，横向等式留下一个非零泛函。对一枚根改字给出的一形式，该泛函在缩小后的首项恰是待消去的漂移。以下没有排除其它形式的提升。

## 球外积分

沿用[旋转不变的单点扰动](perturb.md)中的 $H,K,L_a,B,D$，但本页的扰动并非旋转不变。写 $\sigma_0=-1,\ \sigma_i=1$，$p=p(n)=(1,n)$，$|n|=1$，$L_p=\sum_a p_a L_a$。取三维空间标量初级态 $Z$，径向能量为三、范数为一、内部反号为偶。用 $J$ 记在无穷远插入 $Z$。在与单位球壁有正隙的球内读数 $F$ 上定义
$$
 \begin{aligned}
     O(F)&=\int_{B^c}\langle Z(x)F\rangle\,dx,\\
     \mathcal J_a(F)&=2\int_{S^2} p_a(n)\langle Z(n) F\rangle\,dS(n).
 \end{aligned}
$$
$Z$ 在这些式子中均用平直度量。取 $F$ 有某个 $u>1$ 的实矩，所用运动导数满足同样条件。用[球外密度及其导数](../rayleigh/cartan.md#球外点态的记号)，位置在远处时相关为 $O((1+|x|)^{-6})$，积分绝对收敛，常数可依赖内支与球壁的间距。也可全程在圆球面计算，因量纲与积分维数相同。

对任一共形生成元 $X$，以 $\xi_X$ 记欧氏速度。变换 $F$ 后同时换元移动积分域，得
$$
       O(X F)=\int_{S^2} (\xi_X(n)\cdot n)\langle Z(n)F\rangle\,dS(n).
$$
这里域的外法向为 $-n$，积分域是受逆运动作用，故有正号。$O$ 在 $H$ 下不变，且
$$
                     \mathcal J_a(F)=2\sigma_a O(L_a F).            \tag{1}
$$
确实在单位球面上 $\xi_{L_a}=\sigma_a p_a n$。注意 $\xi_{L_p}$ 在其对应的 $n$ 处为零，速度为
$$
             \xi_{L_p}(y)=(n\cdot(y-n))(y-n)-\tfrac12|y-n|^2 n .
$$
它在此处一阶也为零。

在[赤道的平图](../rayleigh/endpoint.md#检测常数等于一枚赤道值)中用 $P=L_0+L_3$ 表法向平移。用[南极测试](zero.md#保球端项)的 $W$。对居中偶部的光滑球内 $F$ 有
$$
 \boxed{\quad
       \ell(F):= Q(PW,P^2F)
                     =\mathcal J_0(F)-\mathcal J_3(F)
                     =-2 O(PF). \quad}                              \tag{2}
$$
确实南极测试分部积分给平图上的
$2\int_{\mathbb R^2}\langle Z^{\rm flat}(z,0)F\rangle\,dz$，到此步无需 $F$ 旋转不变。球面到平图在 $n$ 处的长度倍率为 $(1-n_3)^{-1}$，两维面积与三维点态合并留 $1-n_3$。因此这里的 $\mathcal J_a$ 正是[零化条件 (1)](../operator/dual.md#两个方程)里的四个分量。

## 一形式与横向余项

先用有限和 $A=\sum_j F_j\delta G_j$，各项为严格球内光滑磁窗读数，所用乘积及其运动导数均有某个 $u>1$ 的实矩。用 $A(X)$ 记 $A(\widehat X)$，即 $\sum_j F_j XG_j$。在更一般的核上，以光滑分布配对定义 $A(\widehat X)$ 也可，只要各项的支撑与实矩满足同样条件且链式法则成立。定义
$$
                 \widehat{\mathcal J}_a(A)=2\sigma_a O(A(L_a)).
$$
(1) 给 $\widehat{\mathcal J}_a(\delta F)=\mathcal J_a(F)$。在平图上 $\widehat{\mathcal J}_0-\widehat{\mathcal J}_3$ 是以 $-2\partial_\eta\Phi$ 为速度、用负侧 $Z$ 积分取期望的作用。故按[单点导数的对偶](dual.md#变量代换)，它可形式地记成
$$
     \lambda_{-1-\Delta,\varphi},\qquad
     \varphi=-2\,\partial_\eta\Phi(0,1)
                                    \int_{\eta<0}Z(z,\eta)\,dz\,d\eta .
$$
确实 $V(w,s)$ 在负侧积分中可换元，保留整个积分，将点导数移到 $(w,s)$ 并乘 $s^{1+\Delta}$。此式**只**表示先以窗测试点导数、再做外部点态配对的上述泛函，未将 $\varphi$ 认作有普通矩的随机变量。

用 $\mathscr L_X$ 表一形式上的运动 Lie 导数，即[加法方向 (5)](../operator/dual.md#向加法方向延伸)的约定。则
$$
 \begin{aligned}
   \widehat{\mathcal J}_a(\mathscr L_X A)
       &=\sum_b X_{ab}\widehat{\mathcal J}_b(A)
                               && (X\in\mathfrak h),\\
   \sum_{a=0}^3\widehat{\mathcal J}_a(\mathscr L_{L_a} A)
       &= 2\Theta_Z(A),&
   \Theta_Z(A)&=\int_{S^2}\langle Z(n) A(L_{p(n)})\rangle\,dS(n).
 \end{aligned}                                                       \tag{3}
$$
第一行用
$(\mathscr L_X A)(L)=X(A(L))-A([X,L])$。因 $O$ 在 $H$ 下不变，余下项由
$[X,L_a]=\sum_b X_{ba}L_b$ 及 $\sigma_a X_{ba}=-\sigma_b X_{ab}$ 得到。第二行的括号逐项为零，用 (1) 即得。

$\Theta_Z(\delta F)=0$。因在插入位置 $n$ 处 $L_{p(n)}$ 的速度和散度均为零，保测换元使
$\langle Z(n)L_{p(n)} F\rangle=0$。但对 $F\delta G$，
$$
      \boxed{\quad
       2\Theta_Z(F\delta G)=O\big(G\,C F-F\,C G\big),
              \quad}                                                \tag{4}
$$
$C$ 是[共形 Casimir](../modulus/casimir.md#记号和结论)。确实先用 $\Theta_Z(\delta(FG))=0$ 反对称化。由 (3)，左边为
$$
           O\left(F\sum_a\sigma_a L_a^2G
                         -G\sum_a\sigma_a L_a^2F\right).
$$
而 $\sum_a\sigma_a L_a^2=\sum_i B_i^2-\sum_{i<j} M_{ij}^2-C$，保球方向的二次项因 $O$ 在 $H$ 下不变而相消。

## 非零的一形式

证明在普通磁窗多项式上 $\Theta_Z$ 可非零。固定 $n_0=e_3$，取第一色的光滑非负归一磁窗 $U$ 及 $G$，分别在 $-e_3/2$ 和 $0$ 附近充分小的球内。函数
$a(n)=E[U L_{p(n)}G]$ 在 $n_0$ 附近严格负。事实上将这两枚窗趋向各自的点，在 $y=-e_3/2$ 及 $n=n_0$ 得
$$
    E[\Phi^1(y)L_p\Phi^1(0)]
              =\Delta|y|^{-2\Delta}
                           \left(\frac{n\cdot y}{|y|^2}-1\right).
$$
这里取第一色二点函数的单位为 $|y|^{-2\Delta}$。

令 $x=(1-\epsilon)n_0$，$F=U Z_\epsilon(x)$，后一个因子取半径 $\epsilon/10$ 的[真球面代表](../oddgain/fixed.md#有限带在真球上的矩)，表示 $x$ 处的 $Z$。取 $r=|n-x|$。当 $r$ 小于固定小常数时，
$$
    \langle Z(n) U Z_\epsilon(x) L_p G\rangle
                         = r^{-6}\big(a(n)+O(r^\Delta)\big).          \tag{5}
$$
确实可将 $x,n$ 处代表的半径同时取为 $r/10$，因所配其余读数均在相应球外。每枚四阶范数为 $O(r^{-3})$。将乘积扣去期望 $r^{-6}$，按[径向传播](../multiplication/weak.md#固定带以上的预测)向外预测至固定半径，真空外至少多一幂 $r^\Delta$。在 $r$ 有固定下界的区域，可直接改用固定半径的两个点态代表，积分有界。

使小常数固定得足够小，(5) 主项压住余项，在该区域的积分至多 $-c\epsilon^{-4}$。于是 $\Theta_Z(F\delta G)\ne0$。固定充分小的 $\epsilon$ 后，在严格球内以光滑磁窗多项式逼近 $F$，取四阶即可，因为 $L_pG$ 有一致四阶矩，球面外点在共同余隙下可用二阶代表。多项式稠密性由磁窗生成及固定窗的指数矩得到。故确有光滑测试一形式破坏[横向零式 (6)](../operator/dual.md#向加法方向延伸)。需要内部偶性时，按共同反号平均保持数值。

## 读根的一形式

在[光滑根总差](../modulus/casimir.md#得到真正的势)上，令 $T_c$ 为原点的概率核，$Y_c=\mathcal U h_c$，分为物理半径 $r$ 的局部层。把 $Y_c$ 截到半径 $R$ 得 $Y_{c,R}$。设 $U_s$ 表物理伸缩 $x\mapsto sx$，取 $R=R(s)=\lfloor s^{-1/2}\rfloor$，置
$$
            A_s=\sum_c U_s Y_{c,R}\ \delta(U_s T_c) .
$$
则
$$
          \boxed{\qquad
            \lim_{s\downarrow0}s^{-3}\Theta_Z(A_s)
                         =-\frac{4\pi}3 J(H_{\rm Cas}).
                \qquad}                                            \tag{6}
$$
事实上 $C$ 与伸缩交换。对半径 $r$ 层的任一读数 $M$，当 $s r$ 充分小时
$$
              s^{-3} O(U_s M)
                   = \tfrac{4\pi}3 J(M)
                         +O\big(s(1+r)^4\|M\|_u\big),\qquad u>1.
$$
确实将球外积分反演，量纲三使体积因子相消，换成在单位球内积分反演后的外测密度。提取 $s^3$ 后，读的是反演图上 $s x$ 处的测试，$|x|\le1$。在 $0$ 处取 $J(M)$，一阶导数的一致界由[球外点的换元 (5)](../rayleigh/cartan.md#球外点态的记号)缩放得出。每层的固定次微分和读数乘积仍有略低矩下的全部多项式层权，所以对 (4) 中的 $M$ 可逐层应用并去掉截断。得到 (6) 的左端为
$$
      \frac{2\pi}3\sum_c J\big(T_c C Y_c-Y_c C T_c\big)
              =-\frac{4\pi}3 J(H_{\rm Cas}),
$$
最后正是[单点公式 (6)](../modulus/driftindex.md#只用一枚位置导数的等式)证明中的两槽恒等式。故 (3) 的横向项既不能在任意一形式上直接设为零，也不能仅根据一个读根的一形式在缩小前后仍为局部读数而略去其首项。
