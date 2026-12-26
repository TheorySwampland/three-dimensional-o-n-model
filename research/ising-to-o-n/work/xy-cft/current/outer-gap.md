# 漏一块盒外区域的预测与普通桥首次出盒

**条件定理，研究推导待复核。** 取三维最近邻 XY 在 $\beta_\chi$ 零场自由态的磁高斯列，采用[完整盒外预测 (2)](outer-local.md)的假设。写
$$
       C(x)=2c(x),\qquad D_R=R^3 X_R,\qquad f_R(i)=f(i/R).
$$
$C$ 是点积核的定标极限，$G$ 仍指全格点积二点。本页也适用于另有途径给出同一盒外预测的无接触磁高斯列。用[已有的逆核分解](../../non-gaussianity/branch/short.md#非局域项的严格符号)，若磁质量谱不止一点，以下各式均成立。

取有界坐标开长方体 $B$ 及任意非零 $0\le f\in C_c^\infty(B)$，$B_R$ 是其原格自由图。

* 从全部盒外格点中漏掉任意一只开球 $U\Subset\mathbb R^3\setminus\bar B$。存在 $\delta>0$，使充分大 $R$ 时
$$
    \inf_{\operatorname{supp} h\ \subseteq\ (B_R\cup U_R)^c}
                   G(f_R-h,f_R-h)
               \ \ge\ G_{B_R}(f_R,f_R)+\delta D_R .                 \tag{1}
$$
    $h$ 可任取有限支有号格点表，没有大小或光滑性限制。允许将右侧的 $B_R$ 保持不变，把左侧禁止读数的 $B$ 换成其稍小的同心内缩盒。
* 任取较大有界坐标盒 $B'\supset\bar B$，令 $T=\bar B'\setminus B$ 为闭壳。存在**固定** $0\le b\in C_c^\infty(T^\circ)$ 及 $\epsilon>0$，使充分大 $R$ 时
$$
 \begin{aligned}
       G(i,b_R)&\ge G(i,f_R)+\epsilon X_R
                                      &&(i/R\in T),\\
       G(f_R,f_R)-G_{B_R}(f_R,f_R)
               &\ge G(b_R,b_R)+\epsilon D_R . &&
 \end{aligned}                                                      \tag{2}
$$
    这是 [Huang 第四章式 (4.3)](https://hexagonmath.org/pdf/2612.02399v2#page=28) 的常数一正源比较若用于此 XY 列所必有的严格反例。删去 $T_R$ 后，载有 $f_R$ 的分量恰为 $B_R$。
* 在全图两端均按 $f_R$ 混合的单份普通桥上，以一致正概率首次走出 $B_R$。在一批仍有一致正概率的首次出盒记录中，停点对 $b_R$ 的剩余磁响应反而严格小于对 $f_R$ 的响应，差可按后者的一定比例计。同一余图在各固定宏观盒内的二点总损失除以 $D_R$ 却趋于零。

由此，只需固定一只内盒、一枚非负非零内窗和一只外盒，对满足 (2) 首行的每枚固定光滑非负 $b$ 排除次行，就能排除该列上的非单质量。也可以用末节的首越检验。单个正质量的自由核仍是局部的，若另有
$$
             \sup_{L>1}\lim_{R\to\infty}
                              X_{\lfloor LR\rfloor}/X_R=\infty,      \tag{3}
$$
它因全空间可积而被排除，只余牛顿核。原格临界磁化率发散本身没有给出 (3)。

## 盒内的逆能量

按[频率极限 (5)–(6)](../../large-charge/positiveobstacle.md#取尺度极限)和[质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)写
$$
       g(p)=\widehat C(p),\quad
       \mathcal E(u,v)=\int\overline{\widehat u(p)}
                     \widehat v(p)\,\frac{d^3p}{(2\pi)^3 g(p)},\quad
       \frac1{g(p)}=a+d|p|^2+
             \int_{(0,\infty)}\frac{|p|^2}{|p|^2+s}\,d\sigma(s).
$$
$a,d\ge0$，$\int(1+s)^{-1}d\sigma(s)<\infty$。非单质量即 $\sigma\ne0$。此处只用所引的分解与分离正窗的严格符号。取一只含 $f$ 的有界盒 $B$，令
$$
       q_B(f)=\inf_{b\in C_c^\infty(\mathbb R^3\setminus\bar B)}
                       C(f-b,f-b).
$$
则
$$
         q_B(f)=\max_{\operatorname{supp}u\subseteq\bar B}
                        \big\{2\langle f,u\rangle-\mathcal E(u,u)\big\}
              =\sup_{u\in C_c^\infty(B)}
                        \big\{2\langle f,u\rangle-\mathcal E(u,u)\big\}.
                                                                    \tag{4}
$$
第一处在有限能量的实分布中取。确实，点积磁测试空间在 Fourier 侧是权 $g$ 的二阶空间，乘 $g$ 等距映到能量空间。测试稠密可由对偶分布或先取 Schwartz 函数再截断得到，因为
$$
        c_1(1+|p|^2)^{-1}\le g(p)\le C_1(1+|p|^{-2}).
$$
外窗的正交补恰对应支在 $\bar B$ 的势，正交投影给出 (4) 首式。每个这样的势属于 $L^2$，高频由上界，低频由紧支分布的 Fourier 变换局部有界。将势绕盒心向内缩小，收敛于原势的能量范数，因 $1/g$ 在固定倍率下可比，先在频率环带的光滑函数上检查再用稠密性。随后用非负光滑核卷积到盒内，证明末式。

记极大点为 $u_B$。它非零且非负。非零可用小正倍数的 $f$ 检验。取绝对值不增能量，因为每个 $|p|^2/(|p|^2+s)$ 的型为
$$
       \frac12\iint |u(x)-u(y)|^2
             \frac{s e^{-\sqrt s|x-y|}}{4\pi|x-y|}\,dx\,dy ,
$$
梯度和常数项也有该性质。用 $f\ge0$ 和极大点唯一性即可。取任意非零 $0\le v\in C_c^\infty(U)$，则
$$
         -\mathcal E(u_B,v)=\int_{(0,\infty)}d\sigma(s)
              \iint u_B(x)v(y)\frac{s e^{-\sqrt s|x-y|}}{4\pi|x-y|}
                                       \,dx\,dy>0 .                 \tag{5}
$$
两支撑相隔，积分绝对收敛。把 $u_B$ 改为 $u_B+t v$，取 $t=-\mathcal E(u_B,v)/\mathcal E(v,v)>0$，(4) 的变分值增加
$$
                         \Delta=\mathcal E(u_B,v)^2/\mathcal E(v,v)>0 .
$$
将 $u_B$ 用内逼近换成固定光滑紧支 $u$，令 $z=u+tv$，则
$$
                  2\langle f,z\rangle-\mathcal E(z,z)
                             \ge q_B(f)+3\Delta/4.                  \tag{6}
$$

对任意 (1) 中的格点表 $h$，有 $\langle h,z_R\rangle=0$，即便准许读到靠近内边界的一小层也成立。格点逆能量 $E$ 用[正源障碍 (1)](../../large-charge/positiveobstacle.md)，由配方
$$
       \frac{G(f_R-h,f_R-h)}{D_R}
           \ge 2R^{-3}\langle f_R,z_R\rangle
                                 -R^{-3}X_R E(z_R).
$$
右端收敛到 (6) 左端。另一方面由[完整盒外预测](outer-local.md)，$\limsup_R G_{B_R}(f_R,f_R)/D_R\le q_B(f)$。这就证明了 (1)。比较中只对固定光滑势取频率极限，未把随格距改变的最优预测系数传入极限。

## 一枚固定正壳窗

在 (6) 中令 $U$ 位于 $\bar B'$ 外。取支在 $T$ 的有限非负测度 $\mu$，最大化
$$
                  2C(f,\mu)-C(\mu,\mu).
$$
最大值取到，因为 $F=C*f$ 连续有界，核 $C$ 在紧差集有正下界、在原点取正无穷后下半连续，所以只需在总量有界的弱紧集优化。极大点能量有限，对其作正比例变化及加任意支在 $T^\circ$ 的非负光滑测试，有
$$
          C(\mu,\mu)=C(f,\mu),\qquad C*\mu\ge F
                                \quad\text{在 }T^\circ\text{ 几乎处处}.
                                                                    \tag{7}
$$
有限能量正测度满足 $C(\mu,\mu)=\int g|\widehat\mu|^2\,d^3p/(2\pi)^3$，由[质量表示](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)把每个 Yukawa 核写成正热核积分后逐项 Fourier 变换即可。对 $f-\mu$ 作 (6) 的配方，$\mu$ 与 $z$ 支撑相离，故
$$
                 C(\mu,\mu)
                        \le C(f,f)-q_B(f)-3\Delta/4 .              \tag{8}
$$

### 把不等式传到壳的每一点

对 $t>0$，乘子 $g/(g+t)$ 是非负径向核 $p_t$ 的 Fourier 变换，总质量至多一，且 $t\downarrow0$ 时趋于单位点质量。说明此处所用的正性。将 $g(p)=\phi(|p|^2)$ 写为正 Stieltjes 混合，先以有限支正测度逼近。对有限和，$\phi/(\phi+t)$ 的极点在负实轴，是 $\phi=-t$ 的各根，留数为 $-t/\phi'>0$，在无穷远趋零。故相应空间核为正 Yukawa 和，总质量不超过一。取极限可先在空间上取测度模糊聚点，按有界乘子的分布收敛辨认其 Fourier 变换，得非负径向测度。它没有原点原子，因为乘子在无穷远趋零，用趋窄的单位高度高斯窗检验即可。其余部分为径向密度，因逼近核径向递减且总量有界，离零处一致有界。总质量由零频连续极限 $\phi(0+)/(\phi(0+)+t)$ 给出，$\phi(0+)=\infty$ 时取一。$t\downarrow0$ 时乘子趋于一，质量也趋于一，故有上述弱收敛。

卷积满足
$$
                    p_t*C=C-tp_t\le C
$$
先按分布计算，再由左侧下半连续、右侧上盖 $C$ 离零连续，得 $p_t*C\le C$ 逐点成立。分布等式可对紧支光滑测试先把 $C$ 作用在其平移上，频率积分绝对收敛，再积有限测度 $p_t$。令 $W=F-C*\mu$，它上半连续且上方有界。在 $W(x)>0$ 处，$C*\mu(x)$ 有限，故
$$
                \liminf_{t\downarrow0}(p_t*W)(x)\ge W(x) .
$$
若 $x\in T$，从 $x$ 发出有固定正立体角的短锥在 $T^\circ$ 内，包括边棱和角点。锥的 $p_t$ 质量下极限为正，由径向性和向原点集中得到。而 $W$ 在该锥上几乎处处非正，其余近处至多 $W(x)+o(1)$，远处只用上界。于是 $W(x)>0$ 时上式不可能。故 (7) 的势比较在**整个闭壳**上成立。

### 平滑与回到格点

将 $\mu$ 用有限个非负连续分割单位分片，每片沿固定方向平移少量后都在 $T^\circ$ 内。具体在内盒边界沿相邻各面的共同外方向移动，在外盒的棱角处沿相邻各面的共同内方向移动，利用两层边界间隙取小邻域。每片能量由原能量上控，故平移再作充分小的正光滑卷积，所得非负 $b_j\in C_c^\infty(T^\circ)$ 在能量及测度弱收敛下趋于 $\mu$。能量收敛由 Fourier 支配收敛。由紧性和下半连续性，
$$
                     \liminf_j\min_{x\in T}(C*b_j-F)(x)\ge0 .
$$
确实取任意一列极小点收敛到 $x$，相应的平移测度也弱收敛，核积分下极限至少为 $(C*\mu)(x)$。因 $\min_T F>0$，先选充分接近一的固定倍率 $1+\eta>1$，再取充分大的固定 $j$，置 $b=(1+\eta)b_j$，即有
$$
                \min_T(C*b-F)>0,\qquad
                    C(b,b)\le C(f,f)-q_B(f)-\Delta/2 .
$$
定标原格势 $G(i,b_R)/X_R$ 与 $G(i,f_R)/X_R$ 在 $i/R\in T$ 一致收敛到对应势，因为这两个光滑窗的紧范围平移族上有共同的二点弱收敛。与盒外预测的上界合用即得 (2)。

## 首次出盒的真实余图

取 $b$ 如 (2)。在有限大自由盒先用[首达测度 (4)](../../large-charge/firstsurface.md#证明与精确余项)，然后按格距取足够大的盒逼近全格。以下不等式中的固定正间隙均可先略减小。写 $\mu_{f_R f_R}$ 为两端用 $f_R$ 的普通桥，总质量 $G(f_R,f_R)$。记 $E$ 为这条桥离开 $B_R$ 的事件，在首次进入外侧格点 $y$ 时停，未读该处时间。$q$ 是此时的剩余平方半径，$H^q$ 是余图点积二点，外腿带剩余半径。由留盒步列在删去外边后权不减，有
$$
          \mu_{f_R f_R}(E)
                \ge G(f_R,f_R)-G_{B_R}(f_R,f_R)
                \ge G(f_R,b_R)+\epsilon D_R .                      \tag{9}
$$
末步用 (2) 首行乘非负 $b_R$ 求和。用同一前缀换终点为 $b_R$，每条新桥都须出盒，故
$$
             \int_E \frac{H^q(y,b_R)}{H^q(y,f_R)}
                             \,d\mu_{f_R f_R}=G(f_R,b_R).            \tag{10}
$$
正分母在有限连通自由盒中几乎处处成立，也可直接分别对两种后段按未归一首达表积分。结合 $G(f_R,f_R)\lesssim D_R$ 和非负性，存在固定 $\eta>0$ 使按归一桥律
$$
          \mathbb P_{f_R f_R}
             \{E,\ H^q(y,b_R)\le(1-\eta)H^q(y,f_R)\}
                                                        \ge\eta .  \tag{11}
$$
在此事件中，因 $y/R\in T$ 且 $H^q(y,f_R)\le G(y,f_R)$，有 $G(y,b_R)-H^q(y,b_R)\ge\epsilon X_R$。若换用有限盒的 $G$，可在 (2) 先预留正余量。

但对每个固定 $L$，按同一归一桥律，以整条桥的任一前缀作 $q$ 均有
$$
      \mathbb E_{f_R f_R}\frac1{D_R}
              \sum_{i,j\in Q_{LR}}\big(G(i,j)-H^q(i,j)\big)
                                              \longrightarrow0 .    \tag{12}
$$
确实只需取全程删时后的余图，另用固定非负光滑窗 $h$ 在 $Q_L$ 上盖住一。以 $Z_R$ 表盒单位的复磁窗。由[同图两种配偶 (2)](../row/adjust.md#两根可以分开)，
$$
 \begin{aligned}
     \frac1{D_R^2}\int H^{q_{\rm end}}(h_R,h_R)\,d\mu_{f_R f_R}
        &= E[|Z_R(f)|^2|Z_R(h)|^2]
                    -\tfrac12 E[Z_R(f)^2\overline{Z_R(h)}^{\,2}]\\
        &\longrightarrow C(f,f) C(h,h) .
 \end{aligned}
$$
两次跨窗的 Wick 项正好抵消。初始同式也有此极限，且每个点对的下降非负，故得 (12)。在 (11) 的事件内仍可保留 (12)，甚至可对每个固定 $L$ 逐次选取使损失趋零的同一列前缀。

因此要排除非局部项，可以只证下面这条比较。对一只固定盒、一枚固定正内窗及另一只固定外盒，凡两枚固定窗满足 (2) 的首行，就有
$$
  \limsup_R D_R^{-1}
           \int_E\left(1-\frac{H^q(y,b_R)}{H^q(y,f_R)}\right)
                                      d\mu_{f_R f_R}\le0 .          \tag{13}
$$
也可只排除 (11) 与 (12) 同时成立。这里仅用未削弱原格起步的真实首越，允许 $\eta$ 依赖所给窗，保留式 (13) 中负项的补偿。与[完整面补偿](../row/surface.md#一张面)的任务不同，(13) 不要求任意外部削弱或一般尺度上都满足估计，要求的是高斯列上给定两窗的原常数。现有[自由外图的首达容量](../../large-charge/firstsurface.md#首达测度)用的是外图单独的二点，不足以由全格势比较推出 (13)。本页没有把 (12) 的体积小量代入依路径选出的停点行，也没有无条件排除高斯列。
