# 任意一枚有旋窗的实相位

**条件定理，研究推导待复核。** 三维全格自由 XY，$0<\beta_a\le\beta_\chi$，$a\downarrow0$。用[非零分离磁二点](phase.md)及[单个方差窗上界 (1)](../match/pair.md)。$\chi_a(A)=\mathbb E e^{\mathrm i X_a(A)}$ 对应逐键线积分。对任意实光滑紧支向量窗 $A$，$\operatorname{curl}A\ne0$，有
$$
 \boxed{\begin{aligned}
   &\liminf_{a\to0}\big(\chi_a(2A)-\chi_a(A)^4\big)>0,\\
   &\liminf_{a\to0}\big(\chi_a(A)-e^{-\mathbb E X_a(A)^2/2}\big)>0 .
 \end{aligned}}                                                       \tag{1}
$$
这两式只要求流的二阶上界。允许 $A$ 的积分为零，也没有 Fourier 秩条件。对任意紧支梯度，两式中的差都恒为零。另一条[四阶累积量的严格下界](dipole.md)甚至可以只给分离二点上盖。

下文的均值、Gram 和 Cauchy 均在原格使用。带荷插入约定
$$
       R_{x-y}(A)=
         \frac{[x-y;e^{\mathrm iX_a(A)}]}{C_{x-y}\chi_a(A)},\qquad
                    C_{x-y}=\langle z_x\bar z_y\rangle .
$$
$x,y$ 是物理坐标的格点。省略 $\chi_a$ 的下标。可先沿反设子列取纯磁分离核的局部一致极限。按[一个窗读出尺度](../match/pair.md#一个窗读出尺度)，固定紧盒中的测试有统一方差上界，控制于固定阶光滑范数的平方。因[实相位凸性](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，$\chi(B)\ge\exp(-\mathbb E X_a(B)^2/2)$，故每个固定 $B$ 都有一致正下界。

## 二倍角等号的闭性

记 $D(B)=\chi(2B)-\chi(B)^4\ge0$。反设有 $\operatorname{curl}A\ne0$ 使 $D(A)\to0$。在该列定义
$$
            \mathcal H=\{B:\ D(B)\longrightarrow0\}.
$$
还允许使用随 $a$ 改变而方差有界的窗列。由[逐片合成 (7)](phase.md#逐片合成)的真空版，$B\in\mathcal H$ 时对每个测试 $E$ 都有
$$
            \chi(E+B)\chi(E-B)
                         =\chi(E)^2\chi(B)^2+o(1).
$$
若 $E\in\mathcal H$，对 $B$ 用中心 $2E+B$、$2E$，对 $E$ 用中心 $B+E$，即得
$$
 \begin{aligned}
  \chi(2E+2B)\chi(2E)&=\chi(2E+B)^2\chi(B)^2+o(1),\\
  \chi(2E+B)\chi(B)&=\chi(E+B)^2\chi(E)^2+o(1).
 \end{aligned}
$$
由 $\chi(2E)=\chi(E)^4+o(1)$，便知 $E+B\in\mathcal H$。反号也成立。原格平移保持 $\mathcal H$。连续平移可取最近格点，因为方差给光滑误差的一致连续性。对共同紧支上的光滑收敛，$\mathcal H$ 亦闭。

任选一轴 $e$，对每个实 $s$ 有
$$
        s\,\partial_e A
          =\lim_{k\to\infty} k\big(A(\cdot+(s/k)e)-A\big)
                     \in\mathcal H .
$$
极限先对每个固定 $k$ 送格距，再送 $k$。导数与旋度可交换，紧支使 $\partial_e\operatorname{curl}A\not\equiv0$。因此 $A_*=\partial_e A$ 的任意实光滑紧支卷积 $f=A_* *P$ 的全部实倍数都在 $\mathcal H$，用固定 Riemann 和即可。

## 使旋度在球内正好是常数

$\operatorname{curl}A_*$ 有一枚非零的多项式矩，否则紧支 Fourier 变换在零点的全部 Taylor 系数为零。取最小总次数的这样一个单项式 $x^\alpha$，令 $P(x)$ 在一个大球内等于 $x^\alpha$，在更大球外为零。大球容纳 $B(0,4)-\operatorname{supp}A_*$。则在 $B(0,4)$，
$$
            \operatorname{curl}f(x)=
                 \int (-y)^\alpha\operatorname{curl}A_*(y)\,dy
                   =b\ne0 .
$$
因而在此球 $f(x)=\tfrac12 b\times x+d\psi(x)$，势可沿半径积分取得。

取 $p=r e_i,q=r e_j$，令 $b\cdot(e_i\times e_j)\ne0$。$r>0$ 充分小，给 $v=p,q$ 定义
$$
            B_v=\frac{f(\cdot+v)-f}{r}=d\xi_v+U_v ,
$$
其中势取
$$
       \xi_v(x)=\eta(x)\left[
               (b\times v)\cdot x/(2r)+
                               (\psi(x+v)-\psi(x))/r\right]
$$
且 $\eta=1$ 于 $B(0,2)$、支在 $B(0,3)$。$U_v$ 消失于 $B(0,2)$，所有固定阶范数一致有界，随 $r\downarrow0$ 在共同紧支上光滑收敛。格点采用最近整数步的 $p,q$，等式在内球仍精确。以下 $r$ 固定后才送格距。

## 带荷等号与四端

设 $s$ 是固定实数。由[相位等号 (3)–(4)](phase.md#含荷的相位等号)，对 $F=s f/r$ 有
$$
   |R_{x-y}(F)|\longrightarrow1,\qquad
    R_{x-y}(F)R_{z-w}(F)-R_{x-w}(F)R_{z-y}(F)
                               \longrightarrow0                       \tag{2}
$$
于互离四球的绝对位置平均。由[逐片合成 (7)](phase.md#逐片合成)，对 $v=p,q$，
$$
           R_{x-y}(s B_v)
                  = R_{x+v-y-v}(F)\overline{R_{x-y}(F)}+o(1),        \tag{3}
$$
右边首个下标意指 $(x+v)-(y+v)$，误差同样是位置平均。确实把负的 $F$ 与其平移相加，除以真空的关系即可，真空分母均有正下界。

说明如何在 (2) 中用平行四边形，避免对原格反设的零测集取值。取顶点 $x_0=0,y_0=p,z_0=p+q,w_0=q$。分别在其半径 $\epsilon r$ 的小球上作独立均匀取样，$0<\epsilon<1/10$。以 $R_{u-v}(F)$ 为核，(2) 的换配对和近于单位模给出
$$
                     R_{u-v}(F)=h_a(u)\overline{h_a(v)}+o(1)           \tag{4}
$$
在这些小球两两间，允许整体另乘一个正负号。这里可在两个额外互离球内以 Fubini 选两个辅助点，令 $u,v$ 分别配到这两点，利用 (2) 分离变量。也可只用四球上的带误差等式。为避免对 $h_a$ 作任何点值推断，下面用**同一底点的平均**取代四个完全独立的位置。

具体地，对共同位移 $x$ 在半径 $\epsilon r$ 的球上平均，期望的四端关系需要控制 $R_{x-(x+p)}(F)$ 等，这一对为奇异的联合取样。为此再给 $p,q$ 各加独立的半径 $\epsilon r$ 扰动，分别记作 $p',q'$，读格点取整后的步。每一条边的两个端点都有有界联合密度，常数可依赖 $\epsilon,r$，所以 (4) 对这四条边均能使用。所有球半径可预先扩大到 $4\epsilon r$ 且 $\epsilon<1/30$。式 (3) 用随位置变化的平移时也成立于平均。事实上其 Cauchy 误差只来自 $-F$ 的 $\delta_{x-y}$ 与真空 $D(F)$，对另一窗一致，分母由统一方差控制。相应 $B_{p'},B_{q'}$ 及其余测试也用该步替换。

现在由反向边取共轭及 $|h_a|=1$，得
$$
            R_{x-(x+p')}(sB_{q'})
                -R_{x-(x+q')}(sB_{p'})
                           \longrightarrow0                             \tag{5}
$$
于上述三次位置平均。两边的共同积是 $h_a(x+q')h_a(x+p')\overline{h_a(x+p'+q')h_a(x)}$。可以直接将 (4) 写成 $h_a(u)k_a(v)$，再用 $R_{v-u}=\overline{R_{u-v}}$ 及三球之间的比较得 $k_a=\pm\overline{h_a}+o(1)$。四球同时所需的辅助点对可按全部误差之和选定，归一到单位模时由 (2) 不增加趋零阶。

## 余测试在球外

置 $s=r^2$。对 (5) 里的任一短对 $(u,v)$ 和外测试 $U$，其间距 $l=|u-v|\asymp r$。将证明
$$
             \limsup_{a\to0}|R_{u-v}(sU)-1|=o(s r)                   \tag{6}
$$
于 $r\downarrow0$，对上述固定范围的全部位置及扰动一致。沿任意反例的再取列，只需先取真空净流在光滑测试上的共同弱极限。具体由方差界先用可数稠密测试取极限，再用统一均方连续性，延到全部光滑测试。极限二阶矩有同一上界，不必有格点二阶矩的收敛。

用固定分片把 $U$ 写成有限个 $U_k$，每个支撑与 $B(0,1)$ 之间可放下一张有余量的坐标镜面。$\|U_k\|_{C^n}$ 对固定阶有统一上界。固定一片，记 $T=X_a(U_k)$。对任一只用此片的实函数 $H$，[反射 Cauchy](fold.md#两个反射面) 保留磁侧的真空减项，给
$$
           \big|\mathbb E_{u-v} H-\mathbb E_0 H\big|
              \le \frac{C}{\widetilde G_a(u-v)}(\mathbb E_0 H^2)^{1/2}.
                                                                         \tag{7}
$$
确实左边按未归一化写时磁侧用 $z_a^2 z_u\bar z_v-\widetilde G_a(u-v)$，其反射平方只剩含两条跨面边的项，按[跨组 Wick](../../../ising-to-o-n/work/os/cluster.md#结论)有界。另一侧的反射平方由普通净流二阶矩控制。若 $H$ 对流反号为奇，磁侧可换成 $z_a^2(z_u\bar z_v-z_v\bar z_u)/2$。据[固定方向的短磁对 (1)](angular.md)，此时 (7) 的系数在格距上极限中可换成 $C r^{3/2}$。磁侧估计只用分离纯磁 Gram；实际位移取整的误差由其局部一致收敛控制。

对 $H=\sin(sT)$，式 (7) 给 $O(s r^{3/2})$。对 $H=|e^{\mathrm i sT}-1|^2$，真空均值至多 $C s^2$，(7) 的系数在极限至多 $C/G(l)\le C' r$，且
$$
              \limsup_a \big(\mathbb E_0 H^2\big)^{1/2}=o(s).
$$
这里对每个固定 $r$ 先把有界的相位函数传到真空弱极限。极限随机变量随 $U_k$ 在均方上连续，测试族的闭包紧，故它们的平方一致可积。由 $H^2/s^2\le C T^2$ 及固定有界 $T$ 上趋零即得。即使 $U_k$ 依赖取样，也可在每个固定 $r$ 先按紧性抽取最坏的确定性位置再传极限。由此各片的带荷二阶差均至多 $C s^2+o(sr)=o(sr)$。将全部 $e^{\mathrm i s T}$ 的积展开到一次，余项绝对值由各 $|e^{\mathrm i s T}-1|^2$ 之和乘固定常数控制。一次项的虚部已有上述奇函数估计，实部正是负的二阶差的一半。真空分母为 $1+O(s^2)$，故得 (6)。

## 精确梯度的矛盾

由 Ward，
$$
              R_{u-v}(s B)=
               e^{\mathrm i s(\xi(v)-\xi(u))}R_{u-v}(s U).
$$
在 (5) 的四端上，两项相位指数内的势差之差为
$$
    \xi_{q'}(x+p')-\xi_{q'}(x)
            -\xi_{p'}(x+q')+\xi_{p'}(x)
                 =-b\cdot(p'\times q')/r .
$$
确实 $\psi$ 的两次平移差交换，恰好相消。固定 $\epsilon$ 充分小，右端的绝对值至少 $c_b r$。但由 (6)，(5) 的绝对平均在格距下极限中至少 $c'_b s r-o(sr)$。取 $r$ 充分小得矛盾，证明 (1) 第一式。

若第二式失败，由实相位的凸性，$\log\chi(tA)+t^2\mathbb E X_a(A)^2/2$ 在 $[-1,1]$ 上一致趋零。故 $D(A/2)\to0$，与第一式矛盾。这给出了与方差匹配的高斯特征函数之间的严格缺口，并未假设原格四阶矩有上界。
