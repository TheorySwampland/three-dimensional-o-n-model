# 原磁双锥中的局部旋转及其真空方差

**条件定理，研究推导待复核。** 固定[共形磁场 M](template.md)，单分量二点为 $|x-y|^{-2\Delta}$，$1/2<\Delta<1$。在纯磁 Wightman 空间中记实时间中心双锥
$$
              O_r=\{(t,\mathbf x): |t|+|\mathbf x|<r\}
$$
的磁代数为 $M(O_r)$，它由局部实磁场的酉群生成。取 $0<\epsilon<1/8$。问有无自伴 $Q$，$\Omega\in\operatorname{Dom} Q$，满足
$$
 \begin{aligned}
      &e^{\mathrm i s Q}\in M(O_1),\\
      &e^{\mathrm i s Q} A e^{-\mathrm i s Q}
          =U_{\rm int}(s) A U_{\rm int}(-s)
                         \qquad(A\in M(O_{1-\epsilon}),\ s\in\mathbb R).
 \end{aligned}                                                       \tag{1}
$$
$U_{\rm int}$ 按 $z=\phi^1+\mathrm i\phi^2\mapsto e^{\mathrm i s}z$ 作用。允许 $e^{2\pi\mathrm iQ}$ 在外圈非平凡。以 $v(\epsilon)$ 记所有此类 $Q$ 的真空方差的下确界，空集合取正无穷。

* 只用 M 即有 $v(\epsilon)\ge c/\epsilon$。
* 同一列另有[一致正弦模 (S)](../insertion/torus.md)或取[带权复返的共同列](../current/density.md#同一列的磁场与守恒流)，则
$$
                         \boxed{\quad v(\epsilon)\asymp 1/\epsilon.\quad}
 \tag{2}
$$
* 若只加[孤立尺度条件](../insertion/unbounded.md) $F_j+D_j\le C$ 及该页磁矩、反射条件，仍有 (1) 及 $v(\epsilon)\le C\epsilon^{-3/2}$。

这些结论不需应力四点 $B>0$、自旋一四点 $B_J>0$ 或径向谱紧。上界从[压缩流的楔从属](../insertion/projection.md#磁楔)出发，把一枚特殊的截断荷搬回磁双锥。没有将全部压缩流直接置于 $M(O)$。后者另见[全磁词初级实现的推论](algebra.md)。

## 选取楔内的荷

写 $W=\{y>|t|\}$，$\mathbf x=(y,x)$。按[磁楔到磁双锥](quarter.md#实双锥的读法)的 $g_1$，$U(g_1)M(W)U(g_1)^{-1}=M(O_1)$，因为实时间磁场紧支测试按该图推前，生成酉也如此。令 $r=1-\epsilon$。代入 $g_1$ 的实时间分式，得到
$$
              g_1^{-1} O_r=\{|t|+|\mathbf x-a e_y|<R\},\qquad
        a=\frac{1+r^2}{1-r^2},\quad R=\frac{2r}{1-r^2},
                          \quad a^2-R^2=1 .
$$
也可在时间零把圆反演，再用光锥边缘。$a,R\asymp1/\epsilon$，$a-R\asymp\epsilon$。

取实 $H_0\in C^\infty(\mathbb R)$，在 $(-\infty,-1]$ 为零、在 $[1,\infty)$ 为一。$\chi$ 是
$$
                        u=\frac{y}{\epsilon(1+y^2+x^2)}
$$
的光滑函数，在 $u\ge1/8$ 为一，在 $u\le1/16$ 为零。取 $c_0>0$ 充分小，置
$$
   A_\mu=\chi(\mathbf x)\partial_\mu H_0(t/(c_0y)),\qquad
                         Q_W=\int A_\mu k^\mu .
 \tag{3}
$$
在 $y\le0$ 延拓为零，$k$ 是[纯磁压缩](../insertion/projection.md)或[单周期构造](../insertion/single-field.md)的实时间流。$A$ 光滑紧支于 $W$。在 $0<u\le1/8$ 有
$$
         |\mathbf x-a e_y|>R+c_0 y ,
$$
因为平方后的差为 $1+y^2+x^2-2(a+c_0R)y-c_0^2 y^2>0$。故 $\nabla\chi$ 所在处在相应时间带内始终与 $g_1^{-1}O_r$ 类空。

将 $H_0(t/(c_0 y))$ 减去 $H_0(t/d)$，$d$ 为足够小的正常数。差乘 $\chi$ 后是紧支，整个梯度对 $k$ 的作用由守恒消失。留下的差只含 $\nabla\chi$，支撑与上述内区类空。故 (3) 在内区有和短时间截断荷相同的磁交换子。具体可在每个内区紧支上先选小的 $d$，按[局部荷公式](../insertion/charge.md#局部电荷)用有限分片，空间过渡带至每个点的距离严格大于相应点的时间模。由[图域微分](../insertion/strong.md#电荷的局部酉实现)，$Q_W$ 的自伴闭包的酉在该内区实现内部转角。该酉属于磁楔，且 $\langle Q_W\rangle=0$。

实际可先将**所有**实时间坐标乘 $\lambda>0$，以 $A^{(\lambda)}(z)=\lambda^{-1} A(z/\lambda)$ 涂抹 $k$，再用逆磁伸缩酉及 $U(g_1)$ 搬回。$\partial_\mu$ 对应的权正是 $\lambda^{-1}$。磁伸缩和 $U(g_1)$ 均固定真空且与内部转角交换。所得 $Q$ 满足 (1)，方差恰为 $\|k(A^{(\lambda)})\Omega\|^2$。不需要 $k$ 自己按共形律变换。

## 用原键谱估计整枚荷

记原键分离二点用[净流质量测度](../bound/heating.md#结论) $\rho$ 给出，$D$ 为该页的净流核。以下三种情形在所用距离 $s$ 上分别有
$$
        D_{00}(s e_0),\ -D_{11}(s e_0)
                       \ \le C s^{-4} w(s),\qquad
 w(s)=
 \begin{cases}
     1 &\text{一致正弦模，全部 }s>0,\\
     s^\eta &\text{复返列，}s\ge c_1>0,\quad 0<\eta<1/2,\\
     s+s^{-1}&\text{孤立尺度，全部 }s>0 .
 \end{cases}                                                       \tag{4}
$$
第一项见[法向二点上界](normal.md)及[周期判据到自由子图](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#任意自由子图)，第二项由[两端幂次](../bound/selection.md#判据)，第三项用 $\int(1+M^2)^{-1}d\rho<\infty$ 和[轴值积分](../bound/selection.md#从频率到质量和分离核)。在复返列，$s<c_1$ 的位置仍可用第三项。

为估计整个和，可将压缩真空二点替换为原键的实时间正型**上界**。在共同重构时只用正交投影。孤立尺度也成立。用正欧氏时间的各分量点向量，按原键反射 Gram 取线性空间，映到 $k$ 的相应正高度向量。对任意有限和，[一枚流板在两磁端的读法](../insertion/single-field.md#只在磁空间读取一枚流板)和共同反射 Cauchy 说明这是收缩。它交织正欧氏时间平移及实空间平移，故由谱演算也交织实时间平移。原空间可直接用各质量 Yukawa 核的正时间 Fourier–Laplace 表示实现。令点向量高度趋零并在实时间涂抹，谱锥及多项式增长给出所称上界。二次接触项从未进入正时间核。

具体地，在原键的正型上用以下两条估计。

1. 半径 $s$ 的时空窗，幅度 $O(s^{-1})$，各固定阶导数再付相应 $s^{-1}$ 的幂，其向量范数平方至多 $C w(s)$。事实上真空点谱在能量 $E\le b$ 上的质量至多 $C b^4 w(1/b)$，用热隙 $1/b$ 及 (4) 即得。窗乘子至多 $C_N s^2(1+s E)^{-N}$，用谱锥并在 $E>s^{-1}$ 上二进求和。复返情形当 $s\ge c_1$ 而 $b$ 很大时，改用第三行的 $C b^5$ 上界，仍有同一结论。
2. 两窗半径 $s,t$，支撑间类空距离与空间中心距 $d$ 可比，且实时间差至多 $d/2$，则配对模至多 $C s^2 t^2 d^{-4}w(d)$。因为原键的实时间二点在这里是欧氏轴值核的 Wick 继续，速度有界。逐质量可直接把 $e^{-M|x|}/(4\pi|x|)$ 中的 $|x|$ 换成 $\sqrt{|\mathbf x|^2-t^2}$，再取两个导数及固定分量因子，正距离保证指数可积。两窗的一次范数分别是 $O(s^2),O(t^2)$。

在 $y\asymp h$ 的每一条二进带上，按边长 $c_2 h$ 的小正方形给 (3) 作平滑空间分割，$c_0\ll c_2\ll1$ 固定。各片有上述尺度 $h$ 的导数界，因为 $\chi$ 微分只在 $u\asymp1$ 处，且 $1/(1+y^2+x^2)^{1/2}\lesssim1/h$。支撑满足
$$
        c\epsilon\le h\le C/\epsilon,\qquad
        |x|\le C(h/\epsilon)^{1/2}.
$$
故每带至多 $C(\epsilon h)^{-1/2}$ 片。缩放后各片尺度为 $s_i=\lambda h_i$。

固定一片 $i$。中心距小于 $c_3\max(s_i,s_j)$ 的片 $j$ 与它尺度可比且只有有界多个，取 $c_2\ll c_3\ll1$，由第一条及 Cauchy 总计至多 $C w(s_i)$。其余片均可用第二条。对中心距 $d\asymp d_0$ 的一组，空间小片有界重叠，$\sum_j s_j^2\le C d_0^2$，故该组至多付
$$
                        C(s_i/d_0)^2 w(d_0).
$$
从 $d_0\gtrsim s_i$ 起二进求和仍至多 $Cw(s_i)$。于是
$$
           \|Q\Omega\|^2\le C\sum_{c\epsilon\le h\le C/\epsilon}
                          (\epsilon h)^{-1/2}w(\lambda h) ,
 \tag{5}
$$
和只取二幂。第一情形取 $\lambda=1$。第二情形取 $\lambda=1/\epsilon$，使所需距离总有固定正下界，$\eta<1/2$ 给收敛的几何和。两者均得 $C/\epsilon$。第三情形右端至多 $C(\lambda/\epsilon+\lambda^{-1}/\epsilon^2)$，取 $\lambda=\epsilon^{-1/2}$ 得所述上界。

## 同一实时间的磁对

下面仅用磁场。取支撑有正距的实光滑紧支空间窗 $f,g$，定义时间零向量
$$
                 A(f,g)=\phi^1(0,f)\phi^2(0,g)\Omega.
$$
这里只定义乘积真空向量及相应的真空配对。设
$$
              W(f)^2=\iint |f(x)f(y)|\,|x-y|^{-2\Delta}\,d^2x\,d^2y .
$$
由逐颜色 Wick，
$$
                    \|A(f,g)\|\le W(f)W(g).                         \tag{6}
$$
两个这样的向量的内积同样由各颜色在两份空间窗间的绝对二点积分之积控制。确实先取同一小正欧氏高度的两点，空间积分后使高度趋零。反射平方中的跨侧距离至少为空间距离，$2\Delta<2$ 给支配收敛和强极限。两份窗之间允许重叠。零测对角以外核连续。

说明这个向量可以用于 (1) 的实时间交换子。取邻近零的相对实时间 $v$ 和光滑紧支共同时间测试 $a$。向量分布
$$
        \int a(t)\phi^1(t+v,f)\phi^2(t,g)\Omega\,dt
$$
在 $|v|<\operatorname{dist}(\operatorname{supp}f,\operatorname{supp}g)$ 内关于 $v$ 光滑。具体地，局部化 $v$ 后在一个半轴上取 Fourier 变换。插入两段能量 $E,E'\ge0$，相位为 $t E+v(E-E')$。共同时间测试使 $E$ 快降，故在取频率 $\xi\to+\infty$ 时，$\widehat a(-E)$ 及局部化测试的 $\widehat b(\xi-E+E')$ 一起给任意幂衰减。反序用类空交换后相位为 $t E+v E'$，给 $\xi\to-\infty$ 的衰减。严格地，在两能量变换的温和向量分布上先乘在正半轴为一、在 $(-\infty,-1]$ 为零的平滑切口，所述两个乘子的乘积在各 Schwartz 半范数都有所需界。故可令 $v=0$。

左乘 $e^{-dH}$，$d>0$，在 $v=0$ 由互离空间支撑的正高度磁点向量解析芽得到同高欧氏准备再作共同时间卷积。具体地，先给相对时间严格的欧氏间隙，再让它趋零，正首隙可保留 $d/2$，原序与反序均与这一芽相合。令 $d\downarrow0$，刚才的强极限说明实时间读数恰为 $\int a(t)e^{\mathrm i tH}A(f,g)\,dt$。最后让 $a$ 逼近零点单位质量就得 $A(f,g)$。因此可以先做紧支实时间测试的局部交换子，随后依次撤去相对、共同时间测试，始终保持需要的类空间隙和内外区余量。

## 下界及时间零的锐切口

取任意满足 (1) 的 $Q$，减去真空期望。若 $f,g$ 各支在 $|x|<1-\epsilon$ 或 $|x|>1$ 内，且两支撑互离，则
$$
    2\Im\langle Q\Omega,A(f,g)\rangle
        =\iint (\mathbf1_{|x|<1}-\mathbf1_{|y|<1}) f(x)g(y)
                     |x-y|^{-2\Delta}\,d^2x\,d^2y .                  \tag{7}
$$
用内积第二槽线性。先对实时间紧支涂抹，$Q$ 的真空交换子等于 $-\mathrm i$ 乘转角导数，内侧的 $\phi^1,\phi^2$ 分别变为 $-\phi^2,\phi^1$，外侧不变。这里无需 $Q$ 保持无界磁场的图域。每枚实磁涂抹 $X$ 先换为 $\sin(\delta X)/\delta$，再按内部转角取第一谐波，即以 $\cos\theta/\pi$ 对全角积分。对有界算子应用 (1)，标量微分只需 $Q\Omega$。转角导数移到谐波测试。两个涂抹类空，联合谱演算及磁乘积真空向量的存在给 $\delta\downarrow0$ 的乘积强极限，支配界可取各转角下两个磁涂抹的乘积真空范数，它在紧角域有界。再按上节取时间零，得 (7)。

在单位圆上等距排 $n\asymp1/\epsilon$ 枚中心方向 $u_i$，相邻间距至少 $10\epsilon$，先对充分小的 $\epsilon$ 作此选择。每个方向放一对空间窗，中心分别为 $(1-2\epsilon)u_i$ 和 $(1+\epsilon)u_i$，半径 $\epsilon/4$。取固定同形非负光滑窗，质量各为 $\epsilon^\Delta$。令 $A_i$ 为对应磁对。(7) 每项右端至少为一正的常数。由 (6) 和跨角位置的同色二点，
$$
                    |\langle A_i,A_j\rangle|
        \le C(1+\min(|i-j|,n-|i-j|))^{-4\Delta}.
$$
故 $\|\sum_i A_i\|^2\le Cn$，而其与 $Q\Omega$ 的配对模至少 $cn$。得 $\|Q\Omega\|^2\ge c'n$。其余 $\epsilon<1/8$ 用一枚固定内外磁对即可，证毕。

对任意固定的互离 $f,g$，不要求避开单位圆，(7) 两侧之差至多为
$$
        C_{f,g}\big(\epsilon+
                         \epsilon^{3/2-\Delta}\|Q\Omega\|\big).
 \tag{8}
$$
确实将两窗光滑拆成内侧、外侧及宽 $O(\epsilon)$ 的过渡条。在条上有 $W(f_{\rm strip})^2\le C\epsilon^{3-2\Delta}$。沿圆的切线方向先积分 $|x-y|^{-2\Delta}$，因 $2\Delta>1$ 只剩法向差的 $1-2\Delta$ 次幂，再对两个宽度积分即可。用 (6) 及 Cauchy 控制左端，右端用支撑有正距。于是取 (2) 的实现，时间零真空交换子以 $O_{f,g}(\epsilon^{1-\Delta})$ 的误差趋向锐切口。该式检验的是等时磁对；没有把它当成跨任意正时间隙的单流插入。
