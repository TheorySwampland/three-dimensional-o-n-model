# 整锥的模偏移在一片光面谱窗上的代价

**研究推导，待复核。** 沿用[终端模共轭](terminal.md)的 W、$H_0=P_u,\ Q_0=P_{y^2}$、标准投影 $s$ 和 $j$。记
$$
       V_t=e^{itK},\quad S_t=e^{itD},\quad
       K_r=A_r K A_r^*,\quad A_r=e^{-irH_0}e^{-iQ_0/r}\quad(r>0).
$$
$V_t$ 是右楔的推进，$S_t$ 为全时空物理伸缩。写 $K_\infty$ 为外过去整锥在 $s\mathcal H$ 的模生成元，归一为 $\Delta^{-it/(2\pi)}$。两份和
$$
                  G=D+K,\qquad B_\infty=D+K_\infty
$$
分别给出 $(u,v,y)\mapsto(e^{2t}u,v,e^t y)$ 的生成元和[整锥模偏移](../atlas/spectrum.md#两个切面的归一)。各自用强交换的联合谱，$B_\infty$ 只在标准部分定义，且与实际平移强交换。记 $L$ 为
$$
        H_0[e^{-itQ_0}w]=H_0[w]+tL[w]+t^2 Q_0[w]
$$
的[实一次项](../modular/oscillator.md#算子域)。写 $\mathcal V=\operatorname{Dom}\sqrt{H_0}\cap\operatorname{Dom}\sqrt{Q_0}$。

## 高相位与整锥偏移

对 $w\in\mathcal V\cap\operatorname{Dom}D\cap\operatorname{Dom}K$，有
$$
 \boxed{\quad
      B_\infty[e^{-itQ_0}w]\ \ge\,
                 G[w]-L[w]-t^{-1}H_0[w]\qquad(t>0).
       \quad}                                                       \tag{1}
$$
左端在标准部分外取正无穷，有限轴的负部在该测试上总可积。若在标准部分，则还有扩展正值的精确式
$$
      B_\infty[e^{-itQ_0}w]-G[w]+L[w]+t^{-1}H_0[w]
            =\int_{1/t}^\infty H_0[A_r^* A_{1/t}w]\,dr              \tag{2}
$$
只要左端按下文约定读取。它同时说明 (1) 仅用整锥极限，不假定点场在新能量域。

为证明，令 $\Delta_r=e^{-2\pi K_r}$。由[递增实空间的图算子](terminal.md#退化部的弱极限)，
$$
        G_r=(1+\Delta_r)^{-1}\uparrow
                   G_\infty=1-s+s(1+\Delta_\infty)^{-1}.
$$
单调性来自实投影的复线性部分。对每个 $\sigma>0$，$(\sigma+\Delta_r)^{-1}=G_r(1+(\sigma-1)G_r)^{-1}$ 也递增至相应极限。因而在 $K_a$ 有绝对一阶矩的输入 $v$ 上，
$$
                K_r[v]\uparrow K_\infty[v]\qquad(r\uparrow\infty,\ r\ge a),
                                                                    \tag{3}
$$
其中左侧有定义时按实际一阶矩读。右端在非标准投影非零时取正无穷。确实从 $\log\Delta_a$ 减去 $\log\Delta_r$ 的预解式积分是非负增量。负部有限也可由 $-\log G_r\le-\log G_a$ 直接看出，$-\log G_r=\log(1+e^{-2\pi K_r})$。对极限可先按正、负的对数变量分别读取，或以 $\log(1+\Delta)-\log(1+\Delta^{-1})$ 分开两个非负项积分。

在 $v\in\mathcal V\cap\operatorname{Dom}|K|^{1/2}$ 时，令 $q_v(r)=Q_0[e^{irH_0}v]$。有
$$
     K_r[v]=K[v]+rH_0[v]-q_v(r)/r,\qquad
                         \partial_r K_r[v]=H_0[A_r^* v].          \tag{4}
$$
前式可用 $e^{itK_r}=A_r A_{r e^t}^* V_t$ 取一次导数，交叉误差见[非零边界点](terminal.md#非零边界点的二次矩比较)。这里 $K_r$ 的绝对一阶矩也有限。具体用
$\int_{\mathbb R}\|(e^{itK_r}-1)v\|^2dt/t^2=2\pi\||K_r|^{1/2}v\|^2$，右侧酉分解里 $V_t$、$H_0$ 平移及 $e^{irH_0}v$ 上的 $Q_0$ 相位各自有有限积分，在零附近两个参数分别作一阶光滑换元。第二式用[锥模割线](focus.md#为什么是割线)的 $q'_v(r)=L[e^{irH_0}v]$ 及相位展开。

取 $a=1/t,\ v=A_a w$。它在 $\mathcal V$，$K_a[v]=K[w]$，且有 $K,D$ 的绝对一阶矩，用上述相同的酉分解及 $S_t$ 的缩放作用。按两份伸缩率，
$$
        D[A_a w]=D[w]+Q_0[w]/a-aH_0[e^{-iQ_0/a}w]
                         =D[w]-L[w]-aH_0[w].
$$
又 $A_a w\in s\mathcal H$ 当且仅当 $e^{-iQ_0/a}w\in s\mathcal H$，在此时 $B_\infty$ 的读数相同。由 (3)–(4) 得
$$
          K_\infty[v]-K_a[v]
           = B_\infty[e^{-iQ_0/a}w]-G[w]+L[w]+aH_0[w].
$$
若 $B_\infty$ 未必有有限一阶矩，先在 $(D,K_\infty)$ 的联合谱上用 $D$ 的绝对一阶矩，即可读右端，只有正部可能无穷。积分 (4) 给 (2)，进而得 (1)。

## 一片开盒上的条件

任选[一片光面开盒](../copy/window.md#局部检验) $O$，要求联合谱投影非零，$p$ 在正紧段，$Q_0$ 有界。只对支在 $O$ 的单位向量
$$
                w\in\operatorname{Dom}H_0\cap
                            \operatorname{Dom}K\cap\operatorname{Dom}D
$$
假设每个 $\epsilon>0$ 有 $C_\epsilon<\infty$ 使
$$
 \boxed{\qquad
      \liminf_{t\to\infty} B_\infty[e^{-itQ_0}w]
                              \le\epsilon\sqrt{H_0[w]}+C_\epsilon .
 \qquad}                                                            \tag{5}
$$
则全阶磁共形。特别若整锥模偏移在该开盒中有统一上界，即足够，不要求下界、整体标准性或对角算子笔的一次项预先设域。尚未从 W 证明 (5)。

由 (1)，(5) 给 $G[w]-L[w]$ 同一上界。右楔模共轭 $J$ 保持所有光面读数、$H_0,Q_0$，与 $V_t,S_t$ 交换，故替换为 $Jw$ 变号，得到绝对值界。先将盒换成紧内盒，在其上可略去 $K,D$ 的单独域要求，只取 $\operatorname{Dom}G\cap\operatorname{Dom}H_0$。确实用小支撑推进平均逼近，支撑仍在原盒，因为各光面读数都按同一比例缩放。$G$ 与推进交换，$H_0$ 按标量缩放，故有共同图收敛，$Q_0$ 在盒上有界保证 $L$ 收敛。平均后有 $K$ 的域，结合 $G$ 即有 $D$ 的域。

于是可用[光向复制的闭条件](../copy/window.md#保持传播范围的平滑)。在紧内盒取固定一枚光滑单位态 $\omega$。给定任意有界 $Q_0$ 及正紧 $p$ 支撑的单位 $\eta\in\operatorname{Dom}G\cap\operatorname{Dom}H_0$，按[同一盒内添上任意多份](../copy/shape.md#同一盒中添上任意多份)的记号，取
$$
                  \omega\otimes\eta_{\delta/n}^{\otimes n}
$$
其中推进将 $\eta$ 的光面读数乘 $\delta/n$，$\delta>0$ 固定足够小。总 $G-L$ 的均值是 $\omega$ 的贡献加 $n(G[\eta]-L[\eta])$，总 $H_0$ 的均值是 $H_0[\omega]+n^2 H_0[\eta]/\delta$。因此除以 $n$ 再依次送 $n\to\infty,\epsilon\downarrow0$，得 $G[\eta]-L[\eta]=0$。按[从物理一次项到角向形式](../copy/shape.md#在单份上和物理伸缩比较)及该文末节，角向一次项恒零，故全阶磁共形。

## 真实磁窗和整锥共轭像的相反线性项

设 $\xi$ 为单位一次磁向量，在 $p,k,m$ 坐标为实光滑紧支，支撑与 $p=0,m=0$ 有正距离。假定
$$
                  \xi\in s\mathcal H,\qquad j\xi\in
                                            \operatorname{Dom}\sqrt{Q_0}.
                                                                    \tag{6}
$$
则[外整锥模偏移的一阶矩](../modulus/sumrule.md#结论) $\gamma_o$ 有限，且
$$
 \boxed{\quad
       \lim_{r\to\infty}
          \frac{q_{j\xi}(r)-r^2H_0[\xi]}r
        =-\lim_{r\to\infty}
          \frac{q_\xi(r)-r^2H_0[\xi]}r
        =\frac{\gamma_o}{2\pi}.
        \quad}                                                       \tag{7}
$$
特别，若 (6) 成立且左边的下极限非正，就有全阶磁共形。若偏移首矩无穷而一次投影落在标准部分，这些磁窗的整锥共轭像都不能有有限光面二次矩。

事实上 $\xi$ 的 $K,D$ 作用均有定义，期望为零，由两份实动量缩放即得。$j$ 在标准部分与这两群交换，故 $j\xi$ 也有同样性质。$j$ 保持 $H_0$ 的谱，而 $\xi$ 的 $Q_0$ 矩由[一次谱序](../atlas/causal.md#三种半径)有限。于是 (3)–(4) 可用于两向量。两者的 $K_\infty$ 负部均可积，又 $j K_\infty j=-K_\infty$，故两者的正部也可积，读数相反。由[联合谱在一次上的压缩](../atlas/spectrum.md#两个切面的归一)，$s$ 在这枚单位向量取满已给整个一次空间取满，$B_\infty[\xi]=\gamma_o/(2\pi)$。代入 (4) 即得 (7)。若 $\gamma_o=0$，详细平衡使偏移全在零，再用[光面贴边的联合律](../atlas/spectrum.md#结论)及内外谱序得共形。

## 一枚磁窗上的衰减条件

取上一节同类的单位 $\xi$，另令其在 $k$ 偶、动量函数非负。此节不设 (6)。只须
$$
             \boxed{\quad \liminf_{t\to\infty}
                              t B_\infty[e^{-itQ_0}\xi]<\infty \quad} \tag{8}
$$
即有全阶磁共形。确实 $J\xi=\xi$，故 $G[\xi]=L[\xi]=0$。令 $b=1/t$，由 (2)
$$
       H_0[\xi]+t B_\infty[e^{-itQ_0}\xi]
              =\int_0^\infty e^r H_0[U_b(r)\xi]\,dr ,
       \qquad U_b(r)=A_{be^r}^* A_b .                              \tag{9}
$$
沿 (8) 的序列，右侧有界。对每个固定 $T$，由[两条实时间轨道的配对](focus.md#两条轨道的配对)将时间反号，$z_b(r)=U_b(r)\xi$ 在 $\mathcal V^*$ 满足
$$
      z_b'=i(L+b e^r H_0)z_b,\qquad
      |\langle z_b(r),z_c(r)\rangle-1|
          \le |b-c|\int_0^T e^s\sqrt{H_0[z_b(s)]H_0[z_c(s)]}\,ds .
$$
$Q_0[z_b]$ 在紧时间段一致有界，由根号位置的 Lipschitz 界及两端相位即得。因此沿此列有一致强极限 $z$ 和 $L^2(\mathcal V)$ 弱极限，满足 $z'=iL z$。与[正向热步](outward.md#等距半群与平均能量取等)配对，得
$$
     D_T^0[\xi]\le\int_0^T e^r H_0[z(r)]\,dr
        \le H_0[\xi]+\liminf_{t\to\infty}t B_\infty[e^{-itQ_0}\xi].
$$
这里质量空间的热步证明用于物理 $H_0,Q_0$，所用相位及切开公式由[精确二次项](../action/speed.md#抛物线)和[根号的有限传播](../modular/oscillator.md#根号的有限传播)给出。也可先按 (9) 和物理纤维分解取几乎处处质量纤维的下极限。于是 $D_\infty^0[\xi]$ 有限，按[单磁纤维](probe.md#在一份质量纤维上取非零迹)得到共形，因该动量窗非负非零，正测度的 $(p,k)$ 上迹非零。

特别，若不共形，则对每枚这样的固定磁窗都有
$t B_\infty[e^{-itQ_0}\xi]\to+\infty$，其中可能包含标准部分之外的无穷值。尚未排除这种增长。
