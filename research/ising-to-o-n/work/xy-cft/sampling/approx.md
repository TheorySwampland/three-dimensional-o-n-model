# 在共形运动导数下逼近任意加法一形式

**固定共形聚点上的推导，待复核。** 采用[逐阶消矩的局部替代](../relative/difference.md#先取三阶奇测试)和[加法一形式与运动](../operator/dual.md#向加法方向延伸)。在真场上，可以用趋于零的函数的加法微分逼近任意一枚光滑局部一形式，同时控制两者的任意固定阶共形运动导数。这使得保球临界项在[单点加法导数](../screening/dual.md)的普通实矩下能通过减一个局部外微分变成指数小。尚未同时控制核变量的普通空间导数。最后给出这个区别的一个直接检验。

## 逼近的范数

$d_\Phi$ 为对真磁场 $\Phi$ 加确定光滑扰动的外微分，$\delta_x F$ 为 $d_\Phi F$ 的两色密度。若 $a$ 是加法一形式，记
$$
          \|a\|_{*,p}=\sup_x\|a(x)\|_{L^p},\qquad
                    a(v)=\int a(x)\cdot v(x)\,dx .
$$
$U_g F=F(\Phi^g)$，$X F$ 是共形群生成元在真场上的导数。对加法一形式取相应的拉回
$(U_g a)_\Phi(v)=a_{\Phi^g}(v^g)$，以 $\mathscr L_X$ 表生成元。于是
$$
                d_\Phi X F=\mathscr L_X d_\Phi F .
$$
密度变换在原支撑上只需移动 $x$，乘确定的长度倍率幂，并对随机变量作保测运动。在固定有界开球 $D$ 内，对紧内支读数取足够小的共形运动，这些操作在 $\|\cdot\|_{*,p}$ 下有一致上界。

设 $a$ 为有限和
$$
           a=\sum_j a_j d_\Phi\Phi(f_j),\qquad
                          f_j\in C_c^\infty(D,\mathbb R^2).
$$
$a_j$ 为紧内支的光滑磁窗函数，系数及各固定阶导数至多多项式增长。允许另取共形群一小块上的光滑卷积以及紧群平均，要求支撑有共同余隙。任给 $1<p<\infty$、非负整数 $m$，则存在同类光滑函数 $F_n$，支撑限于任意预先指定的略宽紧内区，使
$$
 \boxed{\quad
        \sum_{|I|\le m}\left(
             \|X_I F_n\|_p+
             \|d_\Phi X_I F_n-\mathscr L_I a\|_{*,p}
                       \right)\longrightarrow 0 .
         \quad}                                                     \tag{1}
$$
$I$ 为固定基上的生成元词，含空词，$X_I$ 和 $\mathscr L_I$ 各按同一次序相乘。可按内部共同反号取所需奇偶性。

## 加法导数的尺度平均

先逼近一枚实色窗。取[消矩奇测试](../relative/difference.md#先取三阶奇测试) $V$，对该色的最低磁投影为一，使用有限个零均值光滑窗，有界且各阶窗导数有界。例如取该处的正弦积并归一。写 $D_\epsilon:x\mapsto\epsilon x$，
$$
       Y_\epsilon(f)=\epsilon^{-\Delta}\int f(y)
                              U_{\tau_y D_\epsilon} V\,dy .
$$
有 $\|Y_\epsilon(f)-\Phi(f)\|_2\le C_f\epsilon^\eta$，$\eta>0$。事实上将 $V$ 换成它减去一枚单位质量的光滑磁窗，所得读数的相关函数由
$C(1+|y|)^{-2(\Delta+\eta)}$ 上盖，其中 $2(\Delta+\eta)<3$。这是同一消矩替代所用的分离球估计。按 $\epsilon$ 换元并作两次积分即得二阶界。减去的普通磁窗只带来 $f$ 的逼近单位误差，二阶范数为 $O_f(\epsilon)$。

令 $B$ 为两色向量，
$$
           B=\int U_{\tau_{-w}}\,\delta_w V\,dw .
$$
这是有界的偶读数。由平移保测及每枚原窗的零均值，$EB=0$。在 $Y_\epsilon$ 的导数中换 $y=x-\epsilon w$，得
$$
 \begin{aligned}
     \delta_x Y_\epsilon(f)
        &= U_{\tau_xD_\epsilon}
              \int f(x-\epsilon w) U_{\tau_{-w}}\,\delta_w V\,dw\\
        &= f(x) U_{\tau_xD_\epsilon} B+O_f(\epsilon) .
 \end{aligned}                                                       \tag{2}
$$
因 $V$ 只读固定支撑且窗导数有界，误差逐样本一致。$B$ 满足[小帽上盖](../screening/boost.md#小帽代价)，因为 $\delta_w V$ 只多一个定值窗核和有界光滑因子，积分在固定紧集内。故
$$
                 |E[B\cdot U_{D_{e^{-t}}}B]|
                             \le C e^{-2\Delta |t|} .
$$

取 $Y^{(n)}$ 为 $j=n+1,\ldots,2n$ 时 $Y_{e^{-j}}(f)$ 的算术平均。在每个固定 $x$，(2) 主项的均方为 $O_f(1/n)$，因同心伸缩只用刚给的衰减。由一致有界性，对任意 $p<\infty$ 有
$$
       \|Y^{(n)}-\Phi(f)\|_2\le C_f e^{-\eta n},\qquad
       \|d_\Phi Y^{(n)}\|_{*,p}
                        \le C_{p,f} n^{-\min(1/2,1/p)}.             \tag{3}
$$
取 $\chi$ 为光滑有界实函数，零附近为恒等，导数有界，令
$$
                    R_n(f)=\chi\big(\Phi(f)-Y^{(n)}\big).
$$
则 $R_n(f)$ 在每个固定有限矩中指数趋零，$d_\Phi R_n(f)$ 在 $\|\cdot\|_{*,p}$ 中趋于 $d_\Phi\Phi(f)$，误差同 (3) 第二式。确实 $\chi'$ 不等于一的概率指数小且核有一致上界。每个 $n$ 固定时，位置积分可先用有限 Riemann 和逼近，读数及加法核在需要的范数下连续。可以取 $\chi$ 奇。两色相加即可处理两色窗。

对 $a=\sum a_j d_\Phi\Phi(f_j)$ 取 $G_n=\sum a_j R_n(f_j)$。对每个固定有限矩，首项 $\sum (d_\Phi a_j)R_n(f_j)$ 由 Hölder 趋零，从而有 (1) 的 $m=0$ 情形。含紧参数平均的 $a$ 可先用有限和逼近。

为保留运动导数，在共形群取支在单位附近的光滑逼近单位 $\kappa_\delta$，用左 Haar 测度作
$$
             F_{n,\delta}=\int\kappa_\delta(g) U_g G_n\,dg .
$$
任何固定阶运动导数都可转给光滑核。在固定 $\delta$ 下，$X_I F_{n,\delta}$ 趋零，$d_\Phi X_I F_{n,\delta}$ 趋于 $\mathscr L_I(\kappa_\delta*a)$。再送 $\delta$ 到零，由原 $a$ 的光滑性得 (1)，取对角列即可。需要有限柱时，在转导数以前用足够细的有限求积，同时对有限组导数逼近。所有支撑留在 $D$ 内。此步所得是给定阶数的逼近，不是对整列给出任意阶联合上盖。

## 对四形式取一个局部三形式

取[光滑四形式](../rayleigh/cartan.md#读数和支撑)的原始输入，尚未做紧群投影。用 $\widetilde A$ 表真磁场上的加法四形式，$A$ 表把群运动的真场速度 $\widehat X$ 代入各槽后的李代数四形式。所有窗支在 $B_{1/4}$，以下可用 $D=B_{1/2}$。写 $d$ 为李代数外微分。经[去旋转投影](../rayleigh/motion.md#三形式的相对投影)令 $\gamma=\mathcal P_4 A$。设 $g$ 为[保球临界输入](../rayleigh/direction.md#外微分的两个来源)的线性操作，$P=L_0+L_3$ 是赤道平图的法向平移。

则存在 $p>1$，对任意预先指定的有限阶 $m$，有一份相对三形式 $\beta$，系数为球内光滑真场读数，令 $R=\gamma-d\beta$，满足
$$
 \boxed{\begin{aligned}
      \sum_{|I|\le m}\|X_I\beta\|_p
       +\sum_{|I|\le m}\|d_\Phi X_I R\|_{*,p}&\le C e^{-cN},\\
      \|Z_{g(R)}\|_p+
                \|\Lambda_{P^2g(R)}(x_*)\|_p&\le C e^{-cN},\\
                        J(R(\xi))&=J(\gamma(\xi)).
 \end{aligned}}                                                      \tag{4}
$$
$Z_F$ 是[单点对偶 (4)](../screening/dual.md#两枚移位伸缩导数)前的读数，$\Lambda_F$ 是[加法积分](../screening/point.md#上半空间测试)，$x_*=(0,0,1)$。上述范数逐个固定基分量求和。$\beta$ 及 $R$ 的窗数和核变量导数没有多项式上盖。可以要求第一行中的 $\beta$ 本身比任意预定正数还小。

为证，置
$$
     a(X_1,X_2,X_3)(v)
                  =\widetilde A(v,\widehat X_1,\widehat X_2,\widehat X_3).
$$
由[加法方向的恒等式 (5)](../operator/dual.md#向加法方向延伸)有
$$
                  d_\Phi A=(d_\Phi\widetilde A)^\flat+
                                       d_{\mathfrak g,\mathscr L}a ,
                                                                    \tag{5}
$$
左侧指对已插入运动的系数求加法微分，$\flat$ 指首槽留作加法方向，余槽代入真场速度。末项按一形式的拉回作用取李代数外微分。此式计入加法方向与运动速度的括号，故不能把 $\mathscr L$ 误作只对随机系数作用的导数。

对任意所需固定阶 $l$，有
$$
       \sum_{|I|\le l}
         \|\mathscr L_I(d_\Phi\widetilde A)^\flat\|_{*,p}
                                             \le C_l e^{-cN}.       \tag{6}
$$
使用[有孔表的五次上盖 (1)](../comparison/star.md#量词和结论)的无孔情形就够了。事实上 $d_\Phi\widetilde A$ 是把同一 $\delta w$ 按字母概率平均并插入五次概率微分。其中四次给运动导数，一次留在单格光滑窗的加法导数密度上。后者及固定次运动变化在每个 $x$ 只多付 $N$ 的固定幂。明确地，在真实条件积律中，每次主动微分只将一格的概率换成导数，再除以原概率。单格有固定正底，作用在窗上的微分和其支撑的共形系数至多为多项式，显式磁窗有任意固定高矩。余下用 $\delta w$ 的真实 $L^s$ 界及 Hölder，取 $1<p<s$。即使把所有位置求和，也只增加固定幂。

现在将 (1) 用于 $a$ 的每个分量，按固定有序基交错延伸，得到三形式 $\pi$。可将误差及 $\pi$ 的运动导数各取到任意预定的小量。由 (5) 有
$$
       d_\Phi(A-d\pi)
         =(d_\Phi\widetilde A)^\flat
                            +d_{\mathfrak g,\mathscr L}(a-d_\Phi\pi).
$$
故对左端再取任何所需的有限次运动导数，仍有 (6) 一类的上盖。取 $\beta=\mathcal P_3\pi$，由[三形式的投影 (1)](../rayleigh/motion.md#三形式的相对投影)有
$R=\mathcal P_4(A-d\pi)$。投影只用固定矩阵、紧旋转和有限阶运动导数，先在 (1)、(6) 多留足够阶数，就得 (4) 首行。若要将 $\gamma$ 居中，常数项的加法导数为零，无影响。

第二行直接利用 $\|d_\Phi g(R)\|_{*,p}$ 和 $\|d_\Phi P^2g(R)\|_{*,p}$。在赤道平图中全部支撑在正侧的同一固定紧集内。对 $Z$ 用[对偶的换元 (1)](../screening/dual.md#变量代换)，对 $\Lambda$ 在固定 $x_*$ 处也只有一段紧参数域。积分只用保测及 Minkowski。末行用[李代数边界 (4)](../weakform/tetrahedron.md#读数和转移公式)，因为 $\xi=D\wedge P_1\wedge P_2\wedge P_3$ 是对应特征的循环。

(1) 也给一个抽象提升。若[绝对链计算 (1)](../operator/dual.md#两个方程)中的 $\mathcal J_a$ 对每个紧内支子域均有
$$
               |\mathcal J_a(F)|\le C_D\|d_\Phi F\|_{*,p},
$$
则在梯度上定义的一形式泛函按 (1) 唯一连续延伸到本页的一形式。由 (1) 中的一阶运动逼近，梯度上的两条转移律也随之延伸，因而满足[加法提升 (6)](../operator/dual.md#向加法方向延伸)。
例如 $\ell=\lambda_{-1-\Delta,\psi}$、$\psi\in L^{p/(p-1)}$ 时，若 $\ell$ 消去全部相对三形式外微分的临界输入，则由[四分量的公式 (3)](../operator/dual.md#四个分量)可将 $\mathcal J_a$ 全部写成 $\ell$ 在紧旋转上的有界加权平均。上界由定义即得。

## 运动导数和核变量导数的区别

一般不能在 (1) 中再要求加法核的 $x$ 导数到任意固定高阶也逼近。取非零实色窗 $f$，$a=d_\Phi\Phi(f)$，取平移 $X=P_j$ 使 $\partial_j f$ 非零。若有共同紧支，且 $\delta_x F_n-f(x)$ 连同足够多阶普通空间导数在本页的范数中趋零，就有
$$
          P_j F_n=\int\delta_x F_n\cdot\partial_j\Phi(x)\,dx
                         \longrightarrow -\Phi(\partial_j f)
$$
于任一较低实矩。此式只将磁分布按光滑随机窗测试。具体可放进固定立方体后取 Fourier 级数，由每阶分部给系数的 $L^p$ 衰减，再用二点及 Wick 对磁 Fourier 系数的固定高矩界，绝对求和即可。极限有严格正的二阶范数，与 (1) 的 $P_j F_n\to0$ 矛盾。

所以 (4) 虽然同时给出运动微分和单点加法微分的小量，仍不能在[切断法向平移 (4)](../screening/point.md#切断法向平移)中直接与 $\partial_3\Phi$ 配对。缺少的是该处所用的空间正则性，未由 (4) 消去维三系数。
