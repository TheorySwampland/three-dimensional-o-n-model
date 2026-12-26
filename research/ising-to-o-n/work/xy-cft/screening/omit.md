# 漏掉一片远半面后的反向一致绝对连续

**条件推导，待复核。** 采用[两片条件振幅](../hitting/product.md)的三维最近邻自由 XY、$\beta_\chi$，假设[磁场非零全格距极限 W](../normalization.md)及[正场环检验 U](../winding/replace.md)。以下是该文 (5) 在检验事件本身漏掉一片远半面时的结论。**重抽时仍给出这片半面。** 用到[有限能量压缩](../modular/duality.md#全部有限能量)、[整面投影的局域性](../hitting/support.md)及[有穿带真角的信息上界](../transmission/notch.md#结论)。不假设物理局域空间已等于磁空间。

## 分区及结论

在时间零整格面 $\Pi$ 取两只互离的固定物理方片 $X,Y$，格距 $1/n\to0$。以 $Y$ 为中心，令 $Y\subset Q_{R/2}$，$X$ 在 $Q_{3R}$ 外，$R\asymp n$。另取一片远坐标半面 $W_0$，与两方片保持正的物理间隙，且在 $Q_{3R}$ 外。记剩余部分为 $Z$。以 $x,y,w,z$ 表相应真角。取[正则分区](../armmotion/label.md#方片和半面)，具体的投影要求见下节。记真面律和两次重抽律为
$$
 \begin{aligned}
    p_n&=p_n(dx\,dy\,dz\,dw),\\
    q_n&=p_n(dz\,dw)\,p_n(dx\mid z,w)\,p_n(dy\mid z,w),\\
    r_n&=p_n(dz)\,p_n(dx\mid z)\,p_n(dy\mid z).
 \end{aligned}
$$
沿所选自由超滤 $\mathscr U$ 有
$$
 \boxed{\qquad
     p_n(E_n)\longrightarrow_{\mathscr U}0
       \quad\Longrightarrow\quad q_n(E_n)\longrightarrow_{\mathscr U}0
               \qquad(E_n\text{ 只读 }x,y,z).
       \qquad}                                                     \tag{1}
$$
也可用 $[0,1]$ 值检验。该论证允许 $W_0$ 改为包含任意大矩形的一块开角，只须能把任一有界矩形以一组开平移放入其中、所用投影正则，且 $Z$ 可分成固定有限个轴向长方体。例如可用正坐标象限，并相应作下述正则选择。

这里 $q_n$ 的 $x,y,z$ 边缘一般不同于 $r_n$。后者在验算时是便于拆开两个因子的底测度。

## 以磁函数逼近一个密度

取[有限能量记号](../hitting/support.md)的 Hilbert 超积、$\mathcal K_{\rm f}$、压缩 $b$、真空 $\Omega$、[局域物理空间](../modular/reset.md#真空生成的部分) $\mathcal K_{\rm loc}$ 和磁子空间 $j\mathcal H$。称一致有界的面函数列是磁函数，若其在面律二阶超积中的向量属于 $j\mathcal H$。由[投影的乘法](../hitting/support.md#投影的乘法)及[磁空间的有界函数](../armmotion/label.md#方片和半面)，它们在有界连续函数演算下封闭。

要求对 $Z,\ X\cup Z,\ Y\cup Z,\ X\cup Z\cup W_0$ 的条件期望保持磁空间。还要求 $X,Y$ 同时向内缩进 $\delta$ 后，记作 $X_\delta,Y_\delta$，给定 $\Pi\setminus(X_\delta\cup Y_\delta)$ 的投影作用在磁空间的向量上时，随 $\delta\downarrow0$ 强趋于给定 $Z\cup W_0$ 的投影。对半面，这些都是[半面及其内孔 (7)](../hitting/support.md#半面及其内孔)及所引文的正则边沿条件。可把各孔向内、半面的已读侧向外作一参数移动，除去至多可数个值。象限情形按同一证明，用[补读远端 (6)](../hitting/support.md#对固定真盒的预测补读任意远端的费用)把无界的余区截到大方片，再用有界矩形及内孔的投影，取共同正则参数即可。全篇所需条件只在所选超滤上检查。

记 $k_n=dp_n^{xyz}/dr_n$。对每个连续函数 $\phi:[0,\infty)\to[0,1]$，若在充分大自变量上恒为零，则 $\phi(k_n)$ 在 $L^1(r_n)$ 中能沿超滤任意逼近为
$$
           H_n=\sum_{i=1}^{l} u_{i,n}(x,z)v_{i,n}(y,z),
                        \qquad 0\le H_n\le1 ,                       \tag{2}
$$
其中各因子为实磁函数，$l$ 与各上界可依赖逼近精度。

确实，先将外端取为 $X\cup W_0$，内端取 $Y$，只给 $Z$，用[两片的有限混合 (1)–(2)](../hitting/product.md#从正隙磁窗得到有限混合)。外端可同时取任意远端点集，因为该处先在整个立方盒外做信息分隔再投影，允许包含半面，见[半面外端](../armmotion/label.md#方片和半面)。每项的共同上游是两份正隙磁窗分箱给定整面的预测之积，沿超滤是一份有界磁函数。其在 $x,w,z$、$y,z$ 及 $z$ 上的条件期望仍为磁函数。将 $w$ 按 $p_n(dw\mid x,z)$ 积去，使第一因子再条件到 $x,z$，逼近误差不增。这正是将原密度投到 $k_n$。分母 $d_i(z)$ 是箱号概率，在 $d_i<\eta$ 时去掉该项的积分损失至多 $\eta$。也可把分母改为 $d_i\vee\eta$，损失相同。固定逼近后在所得有界区间上以多项式逼近 $\phi$，稍作仿射调整可使值域在 $[0,1]$，展开即得 (2)。原误差通过 $\phi$ 的一致连续性传递。

## 漏半面上的真空分离

若一致有界算子列 $D_n$ 支在 $\Pi\setminus W_0$ 且 $b(D)\Omega=0$，则
$$
                       b(D)|_{\mathcal K_{\rm loc}}=0 .
$$
事实上，给任一有界物理矩形里的压缩 $A$，可将该矩形平移入 $W_0$ 深处，允许一组开平移和一小段实时间，故由[矩形对易 (1)](../modular/duality.md#全部有限能量)有 $b(D)A(t,x)\Omega=0$。用[正能和谱锥延拓](../modular/reset.md#真空生成的部分)先沿时间再对空间延拓，从而对全部这样的制备都成立。它们张成 $\mathcal K_{\rm loc}$。同一论证适用于有限个此类压缩的和、积。

若 $u,v$ 为不读 $W_0$ 的磁函数，则由 $b(v)\Omega=v\Omega$ 和有界磁函数的乘法，
$$
                    b(u)b(v)=b(uv)\quad\text{在 }\mathcal K_{\rm loc}
                    \text{ 上作为取值于 }\mathcal K_{\rm f}\text{ 的算子}.    \tag{3}
$$
两侧作用在真空上相等，再用上述分离即可。此外，对 $0\le H^{(m)}_n\le1$，不读 $W_0$，若
$\lim_m\lim_{\mathscr U}E_{p_n}H^{(m)}_n=0$，那么对固定 $\psi\in\mathcal K_{\rm loc}$ 有
$$
                        b(H^{(m)})\psi\longrightarrow0 .            \tag{4}
$$
因为在 $W_0$ 深处的制备向量上可将压缩移过制备，上盖为制备算子范数乘 $\|b(H^{(m)})\Omega\|$。这些制备稠密，所用压缩范数至多一。没有使用随 $W_0$ 移到无穷远的一致速率。

## 两次局部重抽

固定 $\delta>0$ 很小，写 $a=X_\delta,b'=Y_\delta$，其余全部角记为 $d$，包含 $w$ 和两圈薄边。期望以下均在格点，暂略 $n$。置
$$
        q^\delta=p(dd)\,p(da\mid d)p(db'\mid d).
$$
在两圈薄边中各取一圈紧贴本片的缓冲，彼此分离，和所需原方片的另一侧也有严格的距离。要求缓冲与本片的并严格含在原方片内部。令 $m_a,m_{b'}$ 是仅给本侧这圈角后的内片条件密度。用 $T_a,T_{b'}$ 表按平面平方根表示各自投到 $\sqrt{m_a},\sqrt{m_{b'}}$ 的秩一投影，逐个缓冲角控制。则
$$
 \omega^\delta(H)=
                 \langle T_a\Omega,H T_{b'}\Omega\rangle
$$
定义一份总质量至多一的正测度，并有
$$
                       D(q^\delta\|\omega^\delta)\le C_\delta .       \tag{5}
$$
这里 $D(q\|\omega)=\int\log(dq/d\omega)\,dq$，允许参考为次概率。事实上记
$$
           A_a(b',d)=\int\sqrt{m_a(a)\,p(a\mid b',d)}\,da
$$
及另一侧同样的 $A_{b'}(a,d)$，积分底是本片 Haar 概率。由秩一公式，
$$
   \frac{d\omega^\delta}{dq^\delta}
       = \sqrt{\frac{m_a(a)m_{b'}(b')}
                      {p(a\mid d)p(b'\mid d)}}\ A_a(b',d) A_{b'}(a,d).
$$
对首因子的负对数积分付两项平均相对熵的一半。另有
$-2\log A_a(b',d)\le D(p(da\mid b',d)\|m_a\,da)$，由 Jensen，另一端同理。各项均由给本圈后内片和其余全角的信息上盖，即[有缓冲圈的真端信息 (3)](../hitting/support.md#在未读区选一个量子投影)。因此有 (5)。由二元分箱，$\omega^\delta(H)\to0$ 蕴含 $q^\delta(H)\to0$，对 $0\le H\le1$ 也可添独立随机数。

对 (2) 的每个实乘积 $uv$，由格点对易和[同层压缩乘法 (1)](../modular/duality.md#全部有限能量)，
$$
 \begin{aligned}
       \lim_{\mathscr U}\omega^\delta(uv)
          &=\langle b(T_a)v\Omega,b(T_{b'})u\Omega\rangle\\
          &=\langle b(T_a)\Omega,b(uv)b(T_{b'})\Omega\rangle .
 \end{aligned}                                                       \tag{6}
$$
首行先把 $v$ 移到 $T_a$ 一侧、$u$ 留在 $T_{b'}$ 一侧。两磁向量属于 $\mathcal K_{\rm f}$，故在它们之间压缩 $T_aT_{b'}$ 可分别压缩。次行用 $v$ 支撑与 $T_a$ 互离，$u$ 支撑与 $T_{b'}$ 互离，分别对易后用 (3)。需要 (3) 的输入只有 $b(T_{b'})\Omega\in\mathcal K_{\rm loc}$。于是对 (2) 的有界和，(4)–(6) 证明
$$
    \lim_m\lim_{\mathscr U}p_n(H_n^{(m)})=0
          \quad\Longrightarrow\quad
    \lim_m\lim_{\mathscr U}q_n^\delta(H_n^{(m)})=0
                         \quad(\delta\text{ 固定}).                 \tag{7}
$$
各 $m$ 的项数和因子上界不要求一致。

## 送回两只原片

要使这一步不受 (5) 随 $\delta$ 变坏的影响，先记录
$$
      D\big((q_n^\delta)^{xyz}\|r_n\big)\le C,\qquad
      D\big(q_n^{xyz}\|r_n\big)\le C ,                               \tag{8}
$$
第一式的常数对 $\delta$ 一致。确实先在 $q_n^\delta$ 与 $q_n$ 之间比较。两条薄边记为 $X_0,Y_0$，$Z,W_0$ 合记 $L$。由链式有
$$
 D(q_n^\delta\|q_n)=I_p(X_0:Y_0\mid L)
     +I_p(a:Y_0\mid L,X_0)+I_p(b':X_0\mid L,Y_0)
        \le I_p(X:Y\mid L).
$$
该式只分解给定 $L$ 后的真条件边缘，省略下标 $n$。再将参考改为 $r_n\,p_n(dw\mid z)$，恰另加 $I_p(X:W_0\mid Z)+I_p(Y:W_0\mid Z)$，因为两种重抽都保留各自的 $x,w,z$ 及 $y,w,z$ 边缘。各项由[穿带真角的信息上界 (2)](../transmission/notch.md#结论)及固定几何有限分片统一控制。投影得 (8)。

对 (2) 的任一固定乘积 $uv$，其在 $q_n^\delta$ 下的期望是两因子分别给定 $d$ 的条件期望之积再按 $p_n$ 平均。投影正则性于是给
$$
       \lim_{\delta\downarrow0}\lim_{\mathscr U}q_n^\delta(uv)
                         =\lim_{\mathscr U}q_n(uv) .
$$
现在令 $\phi_m(t)=(1-mt)_+$。这些读数在 $L^1(r_n)$ 沿超滤按 $m\to\infty$ 是 Cauchy 列，因为单调有界。按 (2) 取 $H_n^{(m)}$，误差上极限至多 $1/m$。由[真端信息上界](../transmission/notch.md#结论)，$D(p_n^{xyz}\|r_n)=I_p(X:Y\mid Z)\le C$，故 $p_n(H_n^{(m)})$ 的超滤极限趋零，因 $p_n(\phi_m(k_n))\le1/m$。由 (8)，这些 $H_n^{(m)}$ 在全部 $q_n^\delta$ 及 $q_n$ 下沿超滤一致为一阶 Cauchy 列。因此可先对固定 $\delta$ 用 (7)，再送 $\delta\downarrow0$ 交换两极限，得
$$
                    \lim_m\lim_{\mathscr U}q_n(\phi_m(k_n))=0.
$$
最后对只读 $x,y,z$ 的 $E_n$，有
$$
              r_n(E_n\cap\{k_n>1/(2m)\})\le 2m p_n(E_n).
$$
先固定 $m$，用 (8) 把这一部分传给 $q_n$，余下用 $2\phi_m$，再送 $m\to\infty$ 得 (1)。

本页没有将检验事件可用的区域扩大到整个平面。若 $W_0$ 随精度移远，(4) 用到的真空分离不再给一致估计。固定半面漏读后的结论也不能单靠条件期望收敛立即推广成整面检验。
