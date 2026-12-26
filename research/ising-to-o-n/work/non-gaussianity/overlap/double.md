# 同一条内外桥连续两次切开

[两尺度下界](../onset/ratio.md#结论)已排除本文三维应用中 $v=o(u^{2+\eta})$ 的反设。保留下列独立的估计和原来的条件推论。

**研究推导，待复核。** 在[按真起点定位](../newton/locate.md)以后，把第一条臂和中段放在两个不同圆周上。现在给出余下一臂的真端，即可同时定位两次切口。对更多分量，还可在不保留该真端时恢复最后一臂所在角平面的振幅原律。这里不要求 W，所需二荷纪录指数可超过二。

## 模型与结论

取[直径尾](escape.md#设定)的三维零场最近邻球面及内外窗 $F,W$，在偶周期磁化率端点 $\beta_*$ 取该温度的周期热力学极限。以下所有桥的概率或质量都先在大偶周期图使用，结论按相应热力学上下极限读。记
$$
     b=b_r,\qquad u=g_s/g_r,\qquad v=b_s/b_r .
$$
内胞中取两个互距 $\gtrsim r$ 的小胞 $D,E$，各自边长可比于 $r$。给 $D,E$ 上的非负权 $\lambda_i,\pi_x\lesssim r^{-3}$。从 $W$ 向 $F$ 读一条真实普通桥，按时间顺序在 $D,E$ 内各切开一次，切口取带相应位置权的实际时间。以 $i,x$ 记这两点，$y$ 为真实终点，$m$ 为该试验的未归一质量。可以选取这样的胞和表，使
$$
                         m\asymp b^2\sqrt u .                        \tag{1}
$$
固定以下的胞时，凡要按 $m$ 归一均要求 (1)。

给定三个正交块的平方振幅及其余坐标，三段依次给 $B,A,C$ 三块，各图二点依次记为 $V,K,L$。头两个块是圆周，$C$ 为任意正维块，故 $N\ge5$。仍按实际半径、各实色乘 $\sqrt2$ 的单位。写
$$
  h_i=V(i,W),\qquad P_i=\lambda_i h_i,\qquad
  U_x=\pi_x K(x,P),\qquad Z=V(W,W),\qquad Y=L(F,F).
$$
以 $\nu$ 为初图振幅资料的概率律。由[同表分块](../traceaxis/color.md#一份公共的底层测度)，联合试验恰为
$$
            P_i K(i,x)\pi_x L(x,y)F_y\,d\nu,\qquad
                       m=\mathbb E_\nu L(U,F).
$$
即给各块的振幅是在三段全部扣完的余图上抽取，再各加回自己一段的时间。$A,B$ 外合为一个块时，仅须给出头两个圆周的振幅。

固定充分小的 $\delta>0$，记
$$
 \begin{gathered}
        a=3-\rho-\delta,\quad e=3-2\rho,\quad
        \sigma=(3a+e)/4,\quad \gamma=-(a+e)/2,\quad
        \xi=(5a+3e)/8,\\
        \theta=1-\delta .
 \end{gathered}
$$
当 $2\le\rho<12/5$ 时 $\sigma>0,\gamma>0$。有
$$
 \boxed{\quad
   \mathbb E_\nu\sum_{|x-y|_\infty\ge tr}
          \frac{U_x U_y L(x,y)}{\sqrt{1+Z}}
                   \lesssim_\delta b^4 v^{\theta/2} t^{-\gamma}
                   \qquad(1/r\le t\le1).
       \quad}                                                       \tag{2}
$$
式中的 $y$ 只作第二个 $E$ 内位置的哑指标。因而在 (1) 的联合试验下，给出 $A,B$ 振幅与真端 $y$，第二切口 $x$ 可由这三份资料及独立随机数预测到 $tr$，错误率至多
$$
                      C_\delta\,v^{\theta/4} t^{-\gamma/2}/\sqrt u .
                                                                    \tag{3}
$$
若 $v=o(u^{2+\eta})$，$\eta>0$，可使相对误差与错误率都趋零。下面还将[第一切口](../newton/locate.md)的预测放在同一份资料上。

再令 $C$ 也是圆周，$N\ge6$，令
$$
     \Delta_{xy}=L(x,F)L(y,F)-\tfrac12\langle z_x z_y\bar z_F^2\rangle_C .
$$
若 $2\le\rho<24/11$，取 $\delta$ 足够小使 $\xi>0$，则
$$
 \boxed{\qquad
       \mathbb E_\nu\frac{\Delta(U,U)}{(1+Y)\sqrt{1+Z}}
                            \lesssim_\delta b^4 v^{\theta/2}.
       \qquad}                                                      \tag{4}
$$
由此可在删去真端后重抽第三块的振幅。这里 (2)、(4) 本身都不要求 (1) 的正底。

## 两个切口的选择

令 $D_0$ 为原内胞，$T$ 为 $W\to F$ 桥的实际时间。由[一次切开](../newton/cross.md#两座窗和一次换色)，
$$
  \int 1\asymp\sqrt u,\quad \int T_{D_0}\gtrsim r^3 b\sqrt u,\quad
             \int T_{D_0}^2\gtrsim (r^3 b)^2\sqrt u.
$$
并由[弱腿分格](../newton/locate.md#共同涂色)，以 $T_*$ 表边长 $\tau r$ 的小格胞各自加厚 $2\tau r$ 后限于 $D_0$ 的时间最大值，任取充分大固定 $p$，
$$
       \int T_{D_0}^p\lesssim_p (r^3 b)^p\sqrt u,\qquad
       \int T_*^p\lesssim_p
                 \tau^{-3}(r^3 b\,\tau^{3-\rho})^p\sqrt u .
$$
该分格允许内窗限制在厚壳，因为端点权受放大盒的均匀权支配。故距离不足 $\tau r$ 的两枚时间，质量至多
$C_p\tau^{3-\rho-3/p}(r^3 b)^2\sqrt u$，由 $\int T_{D_0}T_*$ 上控即可。
取 $\tau$ 充分小，再把余下按先后次序的两位置分到边长至多 $\tau r/4$ 的固定数目等分胞中，有一对胞按 $r^{-3}$ 位置权给出 (1)。各胞的有序读数可分别取热力学极限，因为用三根不同实色指定三段，正是原自旋的六点。

## 两对位置的公共表

下文 $i,j\in D$，$x,y\in E$。令 $\Sigma$ 为在
$$
       l\le1\vee|i-j|_\infty<2l,\qquad
               k\le1\vee|x-y|_\infty<2k
$$
的双二进档按 $\lambda_i\lambda_j\pi_x\pi_y$ 求和并对振幅取期望，记 $p=l/r,\ q=k/r$。在各块取各自的指定普通桥表
$$
 \begin{array}{lll}
     B_0=V(i,j), && B_1=R_B(i,W;j,W),\\
     C_0=L(x,y), && C_1=R_C(x,F;y,F),\\
     A_0=R_A(i,j;x,y), &&
     A_1=R_A(i,x;j,y)+R_A(i,y;j,x).
 \end{array}
$$
$C_1$ 只在 $C$ 是圆周时用。下标一表示两根与该块相接的线都通向另一端。对 $\beta,\zeta\in\{0,1\}$ 有
$$
 \begin{aligned}
   \Sigma B_\beta A_1 C_\zeta
       &\lesssim_\delta b^4
              v^{\theta\beta(1-\zeta)} p^a q^a,\\
   \Sigma B_\beta A_0 C_\zeta
       &\lesssim_\delta b^4
              v^{\theta\beta(1-\zeta)}
             p^{\beta a+(1-\beta)e}q^{\zeta a+(1-\zeta)e}.
 \end{aligned}                                                       \tag{5}
$$

确实将各段在四个位置接回原图的桥或圈。每个位置均成为一枚时间标记，按[实际时间密度](../traceaxis/active.md#普通链的绝对时间)及[一圈的计数均值](../insert/sample.md#真空圈的大小)读。只需上界，允许将指定次序放宽为全部时间，有限次序和开根的常数吸收入上界。切口位置重合时仍保留各自时间。

* $A_0$ 且 $\beta=\zeta=0$ 时，是两枚共表短圈。原图对 $i,j$ 各取一枚二荷、符号相反，对 $x,y$ 同样取一对，保留指定接法。由[分离多点](../twoplane/envelope.md#分离多点)付 $C b^4 p^{-2\rho}q^{-2\rho}$，位置费为 $O(p^3q^3)$。
* $A_0$ 且恰一端下标一时，是一条两访桥和一枚短圈。用[末图的分离二荷对 (2)](remnant.md#结论)即可。
* $A_1$ 且 $\beta=\zeta=0$ 时，是一枚同时访问 $D,E$ 的长圈。$A_1$ 且恰一端下标一时，是一条 $W\to W$ 或 $F\to F$ 的四访桥。置 $m_0=r^3 b$，$T$ 为在 $D\cup E$ 的总时间，$T_p^*,T_q^*$ 分别为各自分格如上节加厚的胞时间最大值。放开次序后，未乘权的四访至多 $C T^2 T_p^* T_q^*$。在长圈、两种普通桥的相应测度上均有
  $$
       \int T\lesssim m_0,\qquad
       \|T\|_n\lesssim_n m_0,\qquad
       \|T_p^*\|_n\lesssim_n m_0 p^{3-\rho-3/n}
  $$
  及 $q$ 的同式，$n$ 可为任意充分大偶数。圈的界由[长圈两种代价 (2)](escape.md#一枚圈上的两个代价)给出，直径至少为 $\operatorname{dist}(D,E)$。普通桥的界见[外窗时间矩 (4)](../arrival/apart.md#从外窗出发后在内盒的访问矩)。
  $W\to W$ 的首项还多出 $v$。在 Hölder 中取 $n$ 足够大，$\omega=(n-4)/(n-1)\ge\theta$，用一次 $T$ 的权 $\omega$、$T^n$ 的权 $(2-\omega)/n$ 及两份最大值 $n$ 次矩各 $1/n$，恰好凑足一。无需控制长圈的零次质量。再付 $O(r^{-12})$ 的位置权，得到所需幂次。
* $\beta=\zeta=1$ 时，$A_0$ 给一条 $W\to W$ 和一条 $F\to F$，$A_1$ 给两条 $W\to F$。两条仍然共表。只用 $v^0$，$T$ 取两桥时间之和，四访仍有同一上界。这两桥的总质量有常数界，固定高矩也有上段不带 $v$ 的界。为说明后一点，只需对每一条取单独的高矩，不预先改变另一条桥的律。用[奇数个时间切口](../twoplane/weak.md#分格自洽)，在这条桥的两个端取负腿，沿线放交替的正负二荷，另一条取互异号的两枚普通腿。分离时全部标记仍按同一包络付费，外面的四枚普通腿两两可能相近，但都与两座内胞分离。它们的四份距离费合计有界，细节见下段。其后按[外窗分格](../arrival/apart.md#从外窗出发后在内盒的访问矩)递推即可，用任意充分大奇数降到所需偶数阶。因而用相同的最大胞估计和 Hölder 即得 (5)。

具体地，普通腿中总共两枚落在 $F$、两枚落在 $W$。各窗用该两枚的自身间距计费，可再向下截到其盒边长的固定小倍。每组的盒和按[两端磁比较](../newton/cross.md#两座窗和一次换色)有界，因此即使所配的两条路径跨两窗，也只有常数开销。

## 三块上的不同角比较

以 $A_+=A_1+A_0$，$C'=C_0$ 或 $\Delta_{xy}/(1+Y)$。用[双角 Gram](../arrival/apart.md#有限图上保留位置对)及[亏损两上界 (3)](../newton/defect.md#确定角图的两个上界)，
$$
 \begin{aligned}
     K(i,x)K(j,y)&\le \sqrt{A_1 A_+},\\
     h_i h_j/\sqrt{1+Z}&\lesssim \sqrt{B_0 B_1}+B_1,\\
     0\le C'&\le C_0,\qquad
       \Delta_{xy}/(1+Y)\lesssim\sqrt{C_0 C_1}.
 \end{aligned}                                                       \tag{6}
$$
第一式中，两份和差荷矩分别为 $A_1$ 和 $R_A(i,x;j,y)+A_0$。末式在 $C_1\le C_0$ 时由该文双角式给出，在反向时直接用 $C_0$。

置 $H_\beta(C')=\Sigma B_\beta K(i,x)K(j,y) C'$。由 (5)、(6) 和 Cauchy，
$$
 \begin{aligned}
    H_1(C_0)&\lesssim b^4 v^\theta p^a q^{(a+e)/2},\\
    H_0(C_0)&\lesssim b^4 p^{(a+e)/2} q^{(a+e)/2},\\
    H_1(C_1)&\lesssim b^4 p^a q^a,\qquad
    H_0(C_1)\lesssim b^4 p^{(a+e)/2} q^a .
 \end{aligned}
$$
(2) 的一档因此至多
$$
    C(\sqrt{H_1(C_0) H_0(C_0)}+H_1(C_0))
        \lesssim b^4 v^{\theta/2} p^\sigma q^{-\gamma}.
$$
对 $p$ 及 $q\gtrsim t$ 合计即得。

在 (4) 取 $C'=\Delta_{xy}/(1+Y)$，此时 $H_\beta(C')\lesssim\sqrt{H_\beta(C_0) H_\beta(C_1)}$。尤其
$$
     H_1(C')\lesssim b^4 v^{\theta/2}p^a q^\sigma,\qquad
     H_0(C')\lesssim b^4 p^{(a+e)/2} q^\sigma .
$$
在 $h_i h_j$ 的根式项上，只对 $B_0$ 一侧用此改进，在 $B_1$ 一侧仍用 $C'\le C_0$。这一步免去对两条 $W\to F$ 桥索取 $v$ 的幂。该档的总上界为
$$
    C\big(\sqrt{H_1(C_0) H_0(C')}+H_1(C')\big)
           \lesssim b^4 v^{\theta/2}
                          (p^\sigma q^\xi+p^a q^\sigma).
$$
两个指数均正，证明 (4)。

## 两枚切口的定位

取 $C$ 为 $A,B$ 的整个补块。由 $A,B$ 两张振幅及真端 $y$，按 $U_x L(x,y)$ 的相对权另抽一枚 $x$。在给定两张振幅后取两组相距至少 $tr$ 的 $E$ 内子集 $H,J$，两枚第二切口分别在这两组的未归一质量至多
$$
    \sum_y F_y\min\{L(U_H,y),L(U_J,y)\}
                     \lesssim \sqrt{L(F,F)L(U_H,U_J)} .
$$
这是[两个弱端重叠 (2)](../newton/locate.md#一个有限图的重叠估计)，下标表示限制到该子集。取振幅平均，Cauchy 使用 (2) 及 $\mathbb E_\nu[L(F,F)\sqrt{1+Z}]\lesssim1$，后式由条件 Jensen 与磁四阶矩给出。按[随机着色](../newton/locate.md#保留两组分离切口)以 $tr$ 的固定小倍作胞距，除以 (1) 即得 (3)。

若 $v=o(u^{2+\eta})$，取 $(2+\eta)\theta>2$。第二枚的相对定位误差可趋零。第一枚也可以同时定位，且只用 $B$ 表与真端。事实上不读第二切口时，[单切定位](../newton/locate.md#两种资料)适用，缩小或改变固定倍数的胞、把近窗改为内壳只需用相同的逐档上界及质量下界。一次质量至少为 $c b\sqrt u$，因为由 (1) 及两枚时间以后的高矩作 Hölder 即得。再加第二枚切口时，一次律只多了后段的 $\pi$ 加权时间，除以一次律下其均值。该均值至少为 $c b$，二阶矩至多 $C b^2$，由 (1) 与 $T_{D_0}$ 高矩可知。$B$ 表保留同一段着色。因此 Cauchy 把一次律的趋零错误率传到两次律。

## 不给真端

若 $N\ge7$，$C$ 为圆周，(4) 还可用于给定 $B,A$ 两张振幅以后，另从它们的补块中选 $C$。令 $L_*$ 为整个补块的二点，$G=L(U,F),\,G_*=L_*(U,F)$，有
$$
        \mathbb E_\nu |G-G_*|
              \lesssim_\delta b^2\sqrt u
                    \left(v^{\theta/4}/\sqrt u\right)^{1/2}.        \tag{7}
$$
具体设 $T=G^2-\Delta(U,U)$。按 (4) 与磁四阶矩，用 Cauchy 得 $\mathbb E_\nu(G-\sqrt T)\lesssim b^2 v^{\theta/4}$。在给定 $A,B$ 表后，$G$ 的条件均值为 $G_*$，$T$ 的条件均值至多 $G_*^2$，因为后者是整个补块的同号二阶磁比较。于是条件平方误差 $\mathbb E[(G_*-\sqrt T)^2\mid A,B]$ 至多为 $2G_*\mathbb E[G-\sqrt T\mid A,B]$。再开根平均，用 (1) 和 $G,G_*$ 的一次界得 (7)，见[单臂振幅比较](../newton/reveal.md#平均掉内平面)。

因此若 $v=o(u^{2+\eta})$，给出前两张振幅以后，第三块的资料改按初图给定前两表的真空律重抽，忘掉真端时的总变差趋零。可同时保留两枚切口所在的任意固定有限分区，分区允许由前两张振幅选择。对每一格只需把 $P$ 和中段位置和限制到指定的有序位置对，仍有 $0\le U'\le U$，由 $\Delta$ 逐项非负，(4) 及 (7) 的绝对误差估计不变。最后把有限份误差相加，再按原总质量归一即可。这里没有恢复给定真端的总变差。
