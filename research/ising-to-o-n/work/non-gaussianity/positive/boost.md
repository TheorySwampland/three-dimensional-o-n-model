# 有序远壳上的锥变换与单远臂的零时间份额

**研究推导，待复核。** 取[单远端的时间式 (1)](../arrival/hard.md#时间读数)的三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先送热力学极限。假设 W。内尺度 $r$ 在可积二荷牛顿纪录上，故 $G(x)=1/|x|_2$、$\alpha=1/\sqrt2$、$K_0=0$。外尺度 $R/r\to\infty$ 只取宽二荷纪录。下文给出一个**充分条件**，不要求 $R g_R/(r g_r)$ 或 $c_r$ 有正下界。

写 $\mathbf S=\sqrt2 s$，$e_\pm=(e_1\pm\mathrm i e_2)/\sqrt2$，$z=e_+\cdot\mathbf S$，点积均双线性。$w$ 为外环带非负权，规范到 $V(w,0)=\sqrt{g_r}$。内磁窗 $F$ 取权 $F(i/r)/(r^3\sqrt{g_r})$。置 $m_r=r^3 b_r$，写
$$
   D_T(v)=\frac1{2m_r}\sum_i v(i/r)\mathbf S_i^{\mathsf T}T\mathbf S_i,
         \qquad L(v)=\frac1{m_r}\sum_i v(i/r)T_i .
$$
前者用对称无迹矩阵 $T$，后者用普通桥的真实时间 $T_i$。走完第一条桥后图的平方半径为 $q_*=1-(T_i)_i$，在其上取平均时每枚腿均带剩余半径。用 $M(v)=D_{E_{11}-E_{22}}(v)$ 表平面二次场。

## 指数条件

固定两个光滑概率密度 $h,f$，分别紧支于 $Q_{1/4}$ 及 $\{1<x_1<2,\ |x'|<1\}$。后一区域再取非负光滑紧支 $\psi$，规范到 $\alpha\int\psi G=1$。置
$$
  d_j=d^{j+j_0},\qquad v_j(x)=d_j^{-2}\psi(x/d_j),\qquad
                   v^{(k)}=\frac1k\sum_{j=1}^k v_j ,
$$
其中 $j_0\ge1$ 固定。只需对某一组这样的窗和一种外权成立。假设对每个 $A>0$ 和一切充分大的固定 $k$，可以选定公比 $d=d(A,k)\ge4$，使 $v=v^{(k)}$ 满足
$$
 \begin{aligned}
  &\limsup_r\ \langle e^{A M(v)}\rangle<\infty,\\
  &\limsup_r\ \int
        \left(e^{A L(v)}+\langle e^{A M(v)}\rangle_{q_*}\right)
                           d\mu_{wF}<\infty
                          \qquad(F=h,f) .
 \end{aligned}                                                       \tag{1}
$$
公比在格距极限之前选定，同一组壳用同一公比。不要求界对 $k,d$ 一致。则
$$
 \boxed{\qquad
                     T_0(u_r,u_R)/c_r\longrightarrow1 .
       \qquad}                                                       \tag{2}
$$
从而对任意外点、任意内终点窗都有[单远端布朗占用](../arrival/hard.md#时间读数)的 $\ell=1$ 和[任意历史下的条件概率 (5)](visible.md#取任意前缀的条件概率)。

给出两个验证 (1) 的简化。

* 第二行可由 $\limsup_r\langle \bar z_w z_F e^{A M(v)}\rangle<\infty$ 代替。确实由[二次实场切口 (1)](../traceaxis/field.md#两个符号)，这一物理矩等于 $\int\cosh(A L(v))\langle e^{A M(v)}\rangle_{q_*}\,d\mu_{wF}$。此处可直接在全部 $N$ 色上用矩阵切口或先给定平面振幅。两因子都至少为一。
* 在 $N=3,4$ 时第一行已经控制第二行的末图项。令开路两端都在第三轴，二次场在第一二轴。按[垂直颜色的振幅比较 (6)](../../large-charge/heisenbergmark.md#把未标记的链全改到垂直方向)，平面内任意中性表的条件平均随其振幅递增，第三轴二点的条件平均递减。将指数逐项展开，只有中性表，系数非负。因开路只能连接第三轴两端，所得为
  $$
      \int\langle e^{A M(v)}\rangle_{q_*}\,d\mu_{wF}
                     \le V(w,F)\langle e^{A M(v)}\rangle .
  $$

## 锥变换后的有限图比较

给实数 $a$，置
$$
   u_a=\mathrm i\sinh(a)e_1+\cosh(a)e_2,\qquad
   T_a=I/N-u_a u_a^{\mathsf T}.
$$
取固定 $m\ge1$、$a_1<\cdots<a_m$、$t>0$。从内到外分 $m$ 组，每组 $k$ 枚壳。将 (1) 用于总壳数 $mk$，剂量 $A$ 按下文所需的固定值一次取足，也可随 $k$ 充分慢地趋于无穷。写
$$
 V_j=\frac1k\sum_{\nu=(j-1)k+1}^{jk}v_\nu,\qquad
 H=t\sum_{j=1}^m D_{T_{a_j}}(V_j),\qquad
                           [P]=\langle P e^H\rangle .
$$
虽然 $H$ 可为复数，带此权的平面两荷源仍有实稳定逼近。事实上在[波算子的一条边](../../continuity/cone-source.md#一条边)中，对单点取时间方向 $\cosh a\,e_0-\sinh a\,e_Y$，空间方向取除 $Y=s^2$ 以外的各条横轴。因 $\cosh^2a-\sinh^2a=1$，满足[球条件 (1)](../../continuity/cone-heat.md#陈述)。所插入的二次型为
$$
      (\cosh(a)s^1-\mathrm i\sinh(a)s^2)^2
                       +\sum_{j=3}^N (s^j)^2
                    =1-(u_a\cdot s)^2 .
$$
只差一个实常数。可以逐点操作，因为各 $V_j\ge0$。再由
$$
         -(u_a\cdot s)^2
               =\tfrac14(e^{-2a}z^2+e^{2a}\bar z^2-2|z|^2)
$$
及给定平面长度后的角度展开，任何平面标签表的方括号矩均为非负实数。奇数枚标签的矩为零。

对 $x/r\in\operatorname{supp}h$，记
$$
 \begin{array}{lll}
    A_x=[z_x^2]/b_r,& B_x=[z_x\bar z_f]/\sqrt{g_r},&
    D_x=[z_x\bar z_w]/\sqrt{g_r},\\
    C_x=[z_x^2\bar z_f^2]/b_r,&
    E_x=[z_x^2\bar z_w\bar z_f]/b_r,&
    J_x=[z_x\bar z_f^2\bar z_w]/\sqrt{g_r}.
 \end{array}
$$
用 $-\mathrm i$ 乘各标签源，先固定插入一枚 $z_x$。另外四个变量分别对应 $z_x,\bar z_w,\bar z_f,\bar z_f$，各只留零次与一次，按[多仿截断](../reconnect/exchange.md#全体标号的齐次多仿式)仍实稳定或为零。末两个变量同取实数 $b$，其余记为 $u,v$。除去公共相位后所得为
$$
   2b\sqrt{g_r} B_x+u b_r(A_x-b^2 C_x)
          +v\sqrt{g_r}(D_x-b^2 J_x)-2uvb b_r E_x .
$$
用 $u,v$ 的 Rayleigh 不等式，写 $\tau=b^2>0$，得到
$$
     (A_x-\tau C_x)(D_x-\tau J_x)+4\tau B_x E_x\ge0 .
$$
因此
$$
 \boxed{\qquad
     (C_x-A_x/\tau)D_x\le4B_x E_x+\tau C_x J_x .
       \qquad}                                                       \tag{3}
$$
全式无须除倾斜配分。以上先在有限图，再固定所有位置和窗取热力学极限。

## 取格距极限时的指数

以下 $m,t,a_j$ 固定，先令 $r\to\infty$，再令 $k\to\infty$。取子列使 $\ell=\lim T_0(u_r,u_R)/c_r$ 存在。对格点族用 $\overline D=r^{-3}\sum_x h(x/r)D_x$ 等记号。记 $p_f=G*f$，并置
$$
          Q=e_-^{\mathsf T} e^{tT_{a_m}}\cdots e^{tT_{a_1}} e_+ .
$$
要证明的迭代极限是
$$
 \begin{aligned}
    &A_x=o(1),\qquad B_x=p_f(x/r)+o(1),\qquad
                       C_x=2\alpha p_f(x/r)^2+o(1),\\
    &\overline D\to1-\ell+\ell Q,\qquad
            \overline E\to 2\alpha\ell Q\int h p_f,\qquad
            \limsup\overline J<\infty .
 \end{aligned}                                                       \tag{4}
$$
第一行对所取 $x$ 一致。下面分别处理两次极限。

先说明如何计第一条弱臂。对磁腿 $\xi$ 在 $w$、$\eta$ 在 $F$，按 $w\to F$ 的实际时间，取有序乘积
$$
   U_\gamma=\mathcal T\exp\int
                  t\sum_j V_j(I_s)T_{a_j}\,ds .
$$
$I_s$ 的位置已除以 $r$、时间已除以 $m_r$，较早的矩阵在左。该臂给 $\xi^{\mathsf T} U_\gamma\eta$，其余为末图上的 $\langle e^H\rangle_{q_*}$。若还有普通磁腿，则先对弱腿所接的各个终点求和，其余磁腿留在末图。若另插一枚 $D_P(h)$，则它或留在末图，或在有序乘积内按 $h(I_s)\,ds$ 插入矩阵 $P$ 一次。这些公式按[矩阵切口 (1)](../tensor/cut.md#原格点恒等式)逐项恢复，允许多枚张量在同点。具体地，在同一次停留上按指定次序恢复 $n$ 枚编号标记时，将当前接合时间 $s$ 拆成 $n+1$ 份，积分体积 $s^n/n!$，每枚标记的两个编号选择各消掉一个 $1/2$。未在第一条臂上的标签原样留在末图。这也包括同点未上臂的标签相互连接。固定有限图的指数求和由各处时间有界及自旋有界保证。

在格点极限中，$\|U_\gamma\|\le\exp(C L(v^{(mk)}))$，其中 $C$ 可依赖固定的 $m,t,a_j$。每个实无迹矩阵都可分为有限个旋转后的两轴平方差，复矩阵取实虚部。对非负的 $V_j\le m v^{(mk)}$，每个这样的平方差在原图及任一末图上的偶矩均按平面角展开逐项受控。奇矩为零。因而用 Hölder 和 (1)，给定任何所需的固定 $B>0$，对一切充分大的固定 $k$ 有
$$
 \limsup_r\left(
     \langle e^{B|H|}\rangle+
     \int\langle e^{B(|H|+L(v^{(mk)}))}\rangle_{q_*}\,
                                       d\mu_{wF}\right)<\infty .
$$
这里 $H$ 在末图内用末图的自旋。额外的 $D_P(h)$、$L(h)$ 及固定磁腿有任意固定阶矩，由[末图矩 (3)](../arrival/integral.md#结论)和[全程时间式 (1)](../arrival/hard.md#时间读数)给出。为使用末图矩，在每个固定 $k$ 可先选取覆盖所有支撑的较大正终点窗，再乘原终点窗与它的比值传回所需估计。

故固定充分大的 $k$ 时可先截断指数至有限阶，取格距极限后再恢复。每个固定阶的末图矩由上引 (3) 换成原图连续极限中的磁高斯及其 Wick 平方矩，误差在带有序积分时也由 Hölder 消失。每个固定阶的有序矩阵项按[一整组矩阵标记 (2)](../arrival/clock.md#一整组矩阵标记)换成相应的布朗有序矩阵项，取 $\lambda=\alpha\ell\,dx$。这一步只在对全部排列求和后使用该式，同一窗的重复标记可先编号再除阶乘。时间对角在极限无质量，重叠的测试按该页负轴势一节处理。等价地，给定终点 $b$，权为 $F(b)\,db$，有 $1-\ell$ 的零时间和 $\ell$ 的从 $b$ 出发势核 $\alpha G$ 的无限布朗占用，矩阵次序反读。无标记的常数项保留全质量。末图读数在此表示中另取独立的磁高斯场 $\mathbf Y$，$D_T(v)$ 换成
$$
             \frac\alpha2\int v\,{: \mathbf Y^{\mathsf T}T\mathbf Y :}.
$$
对 $D_P(h)$ 的一次额外插入也按以上矩阵和式处理。

## 取壳数极限时的指数

下述连续估计对所有 $d\ge4$ 一致。在高斯侧 $\iint V_j(x)G(x-y)^2V_j(y)\,dx\,dy=O(1/k)$。确实同壳积分由局部可积性给常数界，两个不同壳的积分为 $O(d^{-|\nu-\nu'|})$。因此 $H$ 的高斯极限二阶范数 $O_{m,t,a}(k^{-1/2})$。高斯二次型的 $p$ 阶范数至多为二阶范数的 $C p$ 倍，可先对有限秩实二次型对角化，用各中心化平方的指数矩再取极限。由此 $e^H\to1$ 在高斯侧的每个固定 $L^p$ 成立。格点原图上的固定次矩也有相同极限，由[零余核的磁投影](visible.md#结论)的 $L^2$ 逼近和固定高矩插值得到。结合上节先固定 $k$ 的指数支配，得 $\|e^H-1\|_4$ 在原图的迭代极限中趋零。

对 (4) 第一行，在 $x_1=r/2$ 附近作坐标反射。左侧单点 $z_x$、$z_x^2$ 的反射范数各至多 $C\sqrt{g_r}$、$C b_r$，由[宽纪录比较](../twoplane/envelope.md#二荷纪录处的普通轴值)得到。另一侧 $\bar z_f^j(e^H-1)$ 的反射范数至多其通常二阶范数，随 $\|e^H-1\|_4$ 消失。去掉指数后由[磁链式 (2)](../tensor/apply.md#结论)和[窗腿比较](../offdiagonal/window.md#结论)恢复该行。此处 $z_x^2$ 的矩阵是 $P=2e_+e_+^{\mathsf T}$。

在布朗侧写 $\mathcal L$ 为无限占用，起点在 $\operatorname{supp}f\cup\operatorname{supp}h$。有
$$
      \mathcal L(V_j)\longrightarrow1\quad\text{于 }L^2,\qquad
      \limsup_{k\to\infty}\mathbb E e^{B\mathcal L(v^{(mk)})}<\infty
                                      \quad(B<\infty).
$$
第一式来自 $\mathbb E_b\mathcal L(v_\nu)=1+O(d_\nu^{-1})$，及对 $\nu<\nu'$，
$$
      \operatorname{Cov}_b(\mathcal L(v_\nu),\mathcal L(v_{\nu'}))
                                    =O(d^{\nu-\nu'}) .
$$
确实从内壳任一点到外壳的平均占用为 $1+O(d_\nu/d_{\nu'})$，反向只为 $O(d_\nu/d_{\nu'})$。同壳二矩有常数界。为证第二式，写 $n=mk$，将时间按顺序积分得
$$
 \frac{\mathbb E_b\mathcal L(v^{(n)})^p}{p!}
     \le (C/n)^p
      \sum_{1\le i_1,\ldots,i_p\le n}
            \prod_{j=2}^p d^{-(i_{j-1}-i_j)_+}.
$$
给固定 $D>1$，取 $u=\exp(D/n)\le2$。每个因子至多为 $u^{i_j-i_{j-1}}u^{-|i_j-i_{j-1}|}$，故右侧至多 $(C/n)^p e^D n(C n/D)^{p-1}$。先按 $B$ 取足够大 $D$ 即可求和。固定窗 $\mathcal L(h)$ 另有全部固定高矩。这样上节的连续矩也能恢复所有所需指数，并对 $k$ 有一致尾界。

从弱端向内读时，若按时间先在 $\nu$ 壳、后在 $\nu'>\nu$ 壳，布朗有序二访的期望为 $O(d^{\nu-\nu'})$，因为从终点反读先到较外壳。某组内壳先于较外组的有序二访，按各组平均后为 $O(1/k)$。$h$ 先于远壳的贡献同样趋零。其它固定个数的标记可由占用高矩和 Hölder 一并处理。故截到固定阶后，可以把各组按外到内排列，将 $h$ 插入移到最后。组内矩阵相同，全部有序积分即该组时间幂除阶乘。用上面的指数尾界恢复级数，非零时间部分的有序乘积可换成
$$
                        e^{tT_{a_m}}\cdots e^{tT_{a_1}} .
$$

现在 $\overline D$ 用弱腿 $\xi=e_-$ 和 $h$ 腿 $\eta=e_+$，恰得 (4) 中的常数项与 $Q$ 项。$\overline E$ 用弱腿及 $f$ 腿均为 $e_-$，在 $h$ 另插 $P$。留在末图的该插入因无迹且高斯侧 $e^H\to1$ 而消失。上臂的插入在零时间部分为零，在另一部分给 $\alpha\int h p_f$，颜色给 $2Q$，因为 $Pe_-=2e_+$。$\overline J$ 的弱腿可与 $h,f,f$ 中任一枚相接，余两腿在末图取矩，以上界给每项有界。至此证明 (4)。

## 消去零时间份额

令 $p_-,p_+$ 分别为 $p_f$ 在 $\operatorname{supp} h$ 上的最小值与最大值，$p_->0$。把 (3) 乘 $r^{-3}h(x/r)$ 求和。依次送 $r,k$ 趋无穷，再令 $\tau\downarrow0$，由 (4) 及各项非负得到
$$
            p_-^2(1-\ell+\ell Q)\le4p_+^2\ell Q .
$$
在基 $e_+,e_-$ 上，
$$
  e^{tT_a}
    =e^{-\kappa t}
       \begin{pmatrix}
         \cosh(t/2)&e^{-2a}\sinh(t/2)\\
         e^{2a}\sinh(t/2)&\cosh(t/2)
       \end{pmatrix},
                  \qquad \kappa=1/2-1/N>0 .
$$
$Q$ 是乘积的左上角。取 $a_j=jB$，固定 $m$ 后送 $B\to\infty$。每次从第一坐标转至第二坐标再返回，均多一份 $e^{2a_i-2a_j}$，其中 $i<j$。故 $Q\to(e^{-\kappa t}\cosh(t/2))^m$。取充分小的固定正 $t$，括号内严格小于一。最后送 $m\to\infty$，即得 $\ell=1$，证明 (2)。
