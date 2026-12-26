# 局部二荷在一段增长磁场中的高矩

**研究推导，待复核。** 以下保留磁源的空间大小和每根未配对磁腿的代价。一个用途是[极点场下单桥的两次访问](energy.md)。先给出在有限图使用的交错式，其后只需原图零场的空间估计。

## 在一个偶背景上多添两枚标号

取任意有限零场铁磁球面图，分量数 $N\ge2$。令 $z_i=s_i^1+\mathrm i s_i^2$，$M=\sqrt2\sum f_i s_i^1$，$f\ge0$。一枚标签指 $z_i$ 或 $\bar z_i$，可以重合。给定正负数目相等的表 $P$，记 $Z_P$ 为乘积，取
$$
        E(t)=\langle Z_P e^{t M}\rangle_0,\qquad
        A(t)=\langle Z_P a e^{t M}\rangle_0,\qquad
        B(t)=\langle Z_P b e^{t M}\rangle_0,\qquad
        H(t)=\langle Z_P a b e^{t M}\rangle_0 ,
$$
其中 $a,b$ 是任意符号的两枚新增标签。假定 $E(0)>0$。这些函数分别为偶、奇、奇、偶，系数非负，非零函数的零点全在虚轴。记 $\lambda(E)$ 为最近零点模的倒数平方，无零点取零。则对 $t\ge0$，
$$
 \begin{gathered}
    0\le A(t)/E(t)\le t\, A'(0)/E(0),\\
    0\le H(t)/E(t)
       \le (1+2t^2\lambda(E))\,H(0)/E(0)
                     +2t^2 A'(0)B'(0)/E(0)^2 .                  \tag{1}
 \end{gathered}
$$
若 $a,b$ 符号相反且 $H(0)>0$，还有
$$
     \lambda(H)\le 3\lambda(E)+
                     \frac{2 A'(0)B'(0)}{H(0)E(0)} .              \tag{2}
$$

确实，取[平面荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)和[一次截取](../tensor/coarse.md#平面标签的根式交换)。在 $\Re t,\Re u,\Re v>0$ 时
$$
                    E(t)+u A(t)+v B(t)+uv H(t)
$$
稳定。可先取连通图和严格正窗，得到 $A'(0),B'(0)>0$，最后取极限。先对保持奇偶性的稳定逼近计算，如[逐个加同方向的腿](../nullcone/triangle.md#逐个加同方向的腿)，右半平面上 $A/E,B/E,H/A$ 的实部非负。故以 $x=t^2$ 表示，
$$
   A/E=t\,r(x),\qquad B/E=t\,s(x),\qquad
   H/A=c/t+t\,p(x),\qquad c=H(0)/A'(0)\ge0 ,
$$
其中 $r,s,p$ 都是非负常数与 $a'/(1+\lambda x)$ 的和，$a',\lambda>0$。前两式的根参数至多 $\lambda(E)$，且 $r$ 在 $-\lambda(E)^{-1}<x\le0$ 为正。故 $A$ 除零点外最近根的倒数平方也至多 $\lambda(E)$，从而 $p$ 有同样的限制。

取 $t=\mathrm i\sqrt y$，$0<y\lambda(E)\le1/2$。将两个可选变量换为 $-\mathrm i$ 乘上半平面变量，所得实系数二元多仿式有 Rayleigh 不等式 $EH\ge AB$，见[少两根腿的虚轴比较](../duplicate/shift.md#用少两根腿的读数限制虚轴上的第一个根)。代入得 $c-y p(-y)\ge-y s(-y)$。取 $y=1/(2\lambda(E))$ 便有
$$
             p(0)\le p(-y)\le 2\lambda(E)c+2s(0).
$$
$\lambda(E)=0$ 时可送 $y\to\infty$。由 $H/E=r(x)(c+x p(x))$ 得 (1)。当 $c>0$ 且 $\lambda(H)>\lambda(E)$，在 $x=-1/\lambda(H)$ 处有 $c\lambda(H)=p(x)\le p(0)/(1-\lambda(E)/\lambda(H))$，这给 (2)。其余情形直接成立。沿逼近列用紧一致收敛和 Hurwitz 即得实图版本。

## 大窗和局部尺度

三维最近邻零场铁磁单位球面，固定有限 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)及该温度的周期极限态。取[可积二荷纪录](../continuation/link/response.md)，即在二进 $R$ 上有
$$
      g_j=\langle z_0\bar z_{j e_1}\rangle_0,\qquad
      b_j^2=\langle z_0^2\bar z_{j e_1}^2\rangle_0,\qquad
      b_j\lesssim b_R(R/j)^\rho\quad(1\le j\le R),\qquad
                                  1<\rho<3/2 .
$$
用该文的主磁窗作 $f$，更一般地只要 $f\ge0$ 支在固定倍大盒中，$f_i\lesssim 1/(R^3\sqrt{g_R})$，$\langle M^2\rangle_0=1$。置 $\tau^2=1-\langle M^4\rangle_0/3$。空间初值在零场先取热力学极限，计算时在充分大的有限周期图实施，只需对每个固定 $R$ 保留有限批初值估计。写
$$
 D(j)=\max_{1\le l\le j}(l/j)^\rho \sqrt{g_l},
 \qquad B(j)=b_R(R/j)^\rho .
$$
两者不增，向内放大至多按 $\rho$ 次幂。[普通增长](../continuation/space/read.md)及[轴向尺度比较](../../continuity/prediction.md#逐点的尺度比较)给
$$
       g_R(R/j)\lesssim D(j)^2\lesssim g_R(R/j)^\rho
                   \qquad (1\le j\le R).
$$

取 $1\le s\le R$，$m_s=D(s)^2/g_R$。设
$$
             t\ge0,\qquad t^2\tau\le L,\qquad t^2\le Lm_s            \tag{3}
$$
其中 $L$ 固定。允许 $t=0$。在边长至多固定倍 $s$ 的局部盒中，固定有限个单荷或双荷中心。每个单荷用一枚 $z_i$ 或 $\bar z_i$，每个双荷是同号两枚。每个中心的最近邻最大范数距离截在 $[1,s]$ 内记为 $d_i$，单个中心取 $s$。允许不同中心重合。以 $P$ 记这张表。有
$$
 \boxed{\qquad
 0\le \langle Z_P\rangle_t
      \lesssim \prod_{\rm 单荷}D(d_i)\prod_{\rm 双荷} B(d_i) .
             \qquad}                                                \tag{4}
$$
这里 $\langle\cdot\rangle_t$ 按 $e^{tM}$ 归一。以下另有一个**横向**版本。取 $N\ge4$，改用 $t\sqrt2 s_f^4$ 施场，表 $P$ 不动，增添 $k$ 根空轴零方向
$$
                   A_f=\sqrt2(s_f^1+\mathrm i s_f^3).
$$
则
$$
 \boxed{\qquad
       0\le\langle Z_P A_f^k\rangle_{t,\perp}
         \lesssim m_s^{-k/2}
               \prod_{\rm 单荷}D(d_i)\prod_{\rm 双荷}B(d_i) .
             \qquad}                                                \tag{5}
$$
常数允许依赖总腿数和 $L$，不依赖 $s,t,R$。特别对[一条指定桥的两次访问](../duplicate/field.md)，在 $d=(1\vee|i-j|_\infty)\wedge R$，$t^2\le Lm_d$ 时有
$$
               l_{ij}(t)\lesssim B(d)^2/m_d .                      \tag{6}
$$
取 $s=d,k=2$ 于 (5)，再用[零方向多项式 (4)](../duplicate/field.md)的一次系数即得 (6)。

## 保留普通端和辅助偶极

先说明两种图的交换规则。

* 对 (4)，加一个单位球面点 $\partial$，按非负耦合 $\sqrt2 t f_i$ 接到原图。给定 $s_\partial=e_1$ 就是带场律。对任何表 $P$ 用 $\partial$ 上若干普通腿补成中性，则它在扩图零场的期望和 $\langle Z_P\rangle_t$ 相差至多只依赖总腿数及 $N$ 的因子。事实上，给定 $s_\partial$ 后按实配对将每枚标记接到另一标记或场端，余下配分由方向不变性固定。所得各项是非负系数乘 $z_\partial^a\bar z_\partial^b$，$a+b$ 不超过标签数，沿 $e_1$ 时此因子是一。补齐总荷后取 $s_\partial$ 均匀方向平均，给正的固定矩。故可在扩图做普通标签交换，给每根 $\partial$ 腿权一。
* 对 (5)，[空轴插入](../duplicate/field.md#额外的零方向)允许所有 $z,\bar z,A_f$ 的右半平面源。固定任何一批标签，其余每根作一次可选，只有总腿数为偶的读数非零，且系数非负。因此[任意标号交换 (3)](../radiallaw/charge.md#任意标号同时换表)直接成立。$A_f$ 互相的二点严格等于零。没有 $A_f$ 的中性平面表只保留标记腿彼此相接的项，故至多为相同表在 (4) 的带场期望。带一根 $A_f$ 时，只有平面总荷为 $\pm1$ 的项可能存活。

两种图中，只含普通标签的表可与真空依次交换，付固定常数乘最大配对积。先给出所需二点。对 $t$ 的纵向图在 (1) 取空背景，$\lambda(E)\lesssim\tau$ 由[实源乘积](../continuation/hidden/flow.md#图与记号)或零点平方和得到。原图各点 $h_i=\langle z_i\bar z_f\rangle_0\lesssim\sqrt{g_R}$，用非负窗的上界和盒和。故
$$
     \langle z_i\rangle_t\lesssim t\sqrt{g_R},\qquad
     \langle z_i\bar z_j\rangle_t\lesssim
               \langle z_i\bar z_j\rangle_0+t^2 g_R .
$$
在横向图中 $\langle z_i A_f\rangle_{t,\perp}\lesssim\sqrt{g_R}$，用外场转向第一轴后 $\langle z_i\rangle_t/t$ 的同一接法，或[同窗到弱腿的转角](../plateau/current.md#无场时的任意弱探针)。因此把 $A_f$ 的权取为 $m_s^{-1/2}$ 合适，因普通端的权至少为 $D(s)$。扩图上与 $\partial$ 的二点则至多为常数乘 $D(s)$。

对每个长双荷中心选[辅助偶极](../radiallaw/charge.md#辅助偶极的选择)。具体地，固定足够小的 $\kappa>0$，凡 $d_i\ge 2/\kappa$ 取 $s_i\le\lfloor\kappa d_i\rfloor$ 为 $D(\lfloor\kappa d_i\rfloor)$ 的一个取值点。加反号辅助腿在 $u_i=i+s_i e_1$，记
$$
       A_i=g_{s_i}=D(s_i)^2,\qquad B_i=B(s_i),\qquad D_i=D(d_i).
$$
有
$$
       A_i\ge c\kappa^{-1}D_i^2,\qquad
           B_i D_i/\sqrt{A_i}\lesssim_\kappa B(d_i)
$$
见引文 (6)。短中心全部拆成普通腿，费用有界，因在有界距离上 $D,B$ 均有固定正下界。对于不同组的普通腿，二点至多 $C_L D_iD_j$，由 (3)、轴向上界及辅助点移动不超过最近距离的小比例即得。

同一辅助偶极的两腿在两种图上的二点均与 $A_i$ 可比。纵向图的下界由[两侧交错](../../large-charge/uniformtilt.md#保留两侧的交错)直接给出。用[平面源的稳定逼近](../../continuity/cone-source.md#平面荷的逼近系数)时，分子除以自身常数项后的根参数至多隔两位夹住分母的参数，故该比值再除以无插入配分至少为 $(1+C t^2\tau)^{-2}$。扩图按上面的比较。横向图的二点由纵向二点扣去[全部接场的项](../duplicate/shift.md#用原场的磁根控制系数)，所扣至多 $t^2h_i h_{u_i}/2\lesssim_L D(s)^2$，取 $\kappa$ 足够小即可。

因而任何固定数目的不同组完整偶极的乘积期望在两张图上均至少为 $c\prod A_i$。这一步沿用[辅助偶极分母 (7)](../radiallaw/charge.md#辅助偶极的选择)，将新偶极与此前各对交换，除完整转移项外均至少有两次跨组配对，选小 $\kappa$ 后可以吸收。常数允许依赖于固定总腿数。

## 一或两组带辅助腿的双荷

还需要下列两种局部上界，记中心的原符号为 $x_i$，辅助腿为 $y_i$，两者代表相应位置的 $z$ 或 $\bar z$。

* 一组 $x_i^2y_i$ 和另一组的一枚普通腿 $a$，至多为 $C B_i\sqrt{A_i}$ 乘 $a$ 的权。这里 $a$ 也可为扩图的 $\partial$ 或横向图的 $A_f$。
* 两组 $x_i^2 y_i,x_j^2 y_j$，至多为 $C B_i B_j\sqrt{A_i A_j}$。

先在纵向图计算。第一种取 $E$ 的背景为 $x_i y_i$，第二种取两组完整偶极。写 $P_0=E(0)$。有
$$
       E(t)/\langle e^{tM}\rangle_0\lesssim_L P_0,\qquad
                    \lambda(E)\lesssim \tau+1/m_s .                 \tag{7}
$$
第一式用普通配对上界及零场偶极分母。第二式从空背景逐对加偶极用 (2)。每加一对 $x_j,y_j$，只加其中一枚的零点一阶系数至多 $C\sqrt{g_R}$ 乘此前背景的零点值。确实在零场把 $M$ 的一根窗腿与任一普通腿相接付 $O(\sqrt{g_R})$，其它配对的积至多为此前各组 $A_i$ 的乘积乘常数。若它接到旧组 $i$，则新腿与旧组的配对至多付 $C A_i$，由组间距离至少为 $d_i/2$ 即得。因此 (2) 的额外项至多 $C g_R/A_j\lesssim 1/m_s$。

再给 $E$ 的背景添一枚 $x_i$ 作 $a$。此时
$$
          A'(0)\lesssim P_0\,
               \frac{B_i}{\sqrt{A_i}}\frac{\sqrt{g_R}}{D(s)},
       \qquad
          \frac{\langle Z_P x_i\rangle_t}{P_0}
                  \lesssim \frac{B_i}{\sqrt{A_i}} .                \tag{8}
$$
第二式用第一式及 (1)、(3)、(7)。先证只有一组偶极时的更强界
$$
             \langle x_i^2 y_i\,\bar z_f\rangle_0
                   \lesssim B_i\sqrt{g_R}                        \tag{9}
$$
（按 $x_i=z_i$ 写）。对 $f$ 中离 $i$ 距离在 $l$ 档的格点，当 $l\gtrsim s_i$ 时用[远壳平均 (1)](../twoplane/average.md#结论)，其二荷包络取任意稍大于 $3/2$、小于三的指数，仍由 $B_i$ 控制。每个二进壳在乘上 $\|f\|_\infty$ 前至多付 $C X_l B_i$。由 $X_l\lesssim l^3 g_R(R/l)^\rho$，各壳合计至多 $C R^3g_R B_i$，超出 $R$ 的固定倍用[普通盒和](../twoplane/regular.md#结论)即可。$l\le s_i/2$ 时用[零场逐腿上界](../twoplane/envelope.md#分离多点)，合计至多
$$
       C\sum_{l\le s_i} l^3 B(l)D(l)\sqrt{A_i}
                  \lesssim s_i^3 B_i A_i\lesssim R^3g_R B_i ,
$$
其中仍按二进求和，用 $2\rho<3$。最后乘 $\|f\|_\infty$ 得 (9)。

有两组时，求 $\langle x_i^2 y_i x_j y_j\,\bar z_f\rangle_0$。另取第二表 $x_i y_i$，冻结两表共有的这枚偶极。从第一表多出的 $x_i$ 作[平方根交换](../tensor/coarse.md#平面标签的根式交换)。与 $\bar z_f$ 一起移入第二表时，平方后除以偶极分母得 $C A_j B_i\sqrt{g_R}$。与第 $j$ 组的反号腿一起转移时，第二表至多为 $C B_i\sqrt{A_i A_j}$，用零场逐腿界，第一表至多为 $C A_i\sqrt{g_R}$，用普通配对。除以 $A_i$ 后，因 $\sqrt{A_i},\sqrt{A_j}\ge D(s)$，两项都给 (8)。

现在在两组上各添一根原符号的腿。由 (1)、(7)、(8)，两个新增腿的项至多为
$$
       C\,H(0)+C t^2 P_0
              \frac{B_i B_j}{\sqrt{A_i A_j}}\frac{g_R}{D(s)^2}
                     \lesssim B_i B_j\sqrt{A_i A_j}.
$$
这里 $H(0)$ 用零场逐腿界。只取第一组，新增的是本组的 $x_i$ 和另一处普通腿 $a$ 时，$B'(0)\lesssim A_i\sqrt{g_R}$ 由普通配对。用同一比较，额外项至多为 $C B_i\sqrt{A_i}D(s)$，$H(0)$ 仍按逐腿界，故得到第一种费用。若新增的是扩图的 $\partial$，按 (8) 只放 $x_i$ 即可。若是横向图的 $A_f$，对应矩至多为常数乘 $\langle x_i^2 y_i\rangle_t/t$。确实把场旋转到第一轴，保留三枚腿中恰一枚接场的项，余图实场配分完全相同，且各接法权非负。由 (1)、(7)、(9) 上界为 $C B_i\sqrt{g_R}\le C B_i\sqrt{A_i}m_s^{-1/2}$。零点按连续性。其余横向图的平面矩按前述比较直接由纵向上界控制。

## 去掉所有双荷

在扩图或横向图上，已得到[逐次交换](../radiallaw/charge.md#从三端退到两端)的局部输入。具体地，孤腿付 $D_i$，完整偶极付 $A_i$，带辅助腿的双荷付 $B_i\sqrt{A_i}$，不带辅助腿的双荷付
$$
                   \max\{B(d_i),B_i D_i/\sqrt{A_i}\}.
$$
额外腿 $\partial$ 付一，$A_f$ 付 $m_s^{-1/2}$。这里只要引文中以下几类表的初值。

* 普通腿的两两相接，包括上面两类额外腿，但 $A_f$ 互不相接。
* 一或两枚各自带本组辅助腿的双荷，总共再有至多一根普通腿使表为偶次。正是上节的两种上界。
* 仅有一枚孤立双荷时，在扩图及横向图均为零。

事实上先对只有一或两枚带辅助腿的双荷且其余为普通端或完整偶极的表，按引文取这一个或两个中心的完整偶极作第二表并冻结共有标签。第二次交换的需要至多降回各自含一枚带辅助腿的双荷。只有一枚裸双荷时也取其完整偶极作第二表，用孤立双荷或一枚带辅助腿的双荷与普通腿的界。一般情形选全部双荷各一份完整偶极作第二表，冻结共有标签，从第一表一枚余下的双荷腿交换。第一表双荷数严格减少；第二表落回前述低阶情形。权重的比较只用 $D_i^2\le A_i$ 和 $B_i D_i/\sqrt{A_i}\lesssim_\kappa B(d_i)$。因额外腿都同普通端一样转移，收束时的真空配对仍有上述界，故该归纳直接适用。结合扩图比较得到 (4)、(5)。

## 小盒方差的全部固定阶导数

取 $0\le v_i\le C/(s^3B(s))$ 支在边长至多固定倍 $s$ 的盒中。令
$$
       Q=\sum_i v_i z_i^2,\qquad
       Q_\theta=\Re(e^{-2\mathrm i\theta} Q),\qquad
       a_s=\tau+m_s^{-1}.
$$
则有某个常数 $c>0$，对每个固定整数 $p\ge1$ 有
$$
   \boxed{\quad
       \langle e^{c|Q|}\rangle_0\le C,\qquad
       \langle |Q|^{2p}\rangle_t\le C_{p,L}\quad
                                    (t\text{ 满足 (3)}),\qquad
       |\operatorname{Cov}_0(M^2,Q_\theta^p)|\le C_p a_s .
        \quad}                                                      \tag{10}
$$
第一式用[局部二荷的真指数矩](../radiallaw/charge.md#对实剂量积分)。在该处以 $s$ 作外尺度，把 $b_s$ 的单位换成 $B(s)$。引文向内的实际二荷包络 $\max_{l\le s}(l/s)^\rho b_l$ 至多 $C B(s)$，这已足够用于剂量微分的 (8)，其余步骤只用内侧原来的包络和普通偶极分母。盒子扩大固定倍可分成有界多小盒后用 Hölder。第二式由 (4) 对全部中心积分，以每个中心指向最近邻，按[二环与树的求和](../polar/uniform.md#平滑张量的矩)处理 $2\rho<3$ 的可积幂。两式均可在充分大的有限周期图上使用。

为证第三式，将 $Q_\theta^p$ 展开成带系数的平面词。对每一项
$$
   F(t)=\langle Z_P e^{t M}\rangle_0/\langle e^{t M}\rangle_0
$$
使用[两侧交错](../../large-charge/uniformtilt.md#保留两侧的交错)。在稳定逼近上，按 $x=t^2$ 计，分子取出原点零因子及至多 $2p$ 个最大根参数因子，余下根参数逐个夹在分母的 $\lambda_j$ 与 $\lambda_{j+4p}$ 之间。于是 $F=\mathcal P(x)H(x)$，$\mathcal P$ 系数非负，
$$
  (1+C\tau x)^{-4p}\le H(x)\le1\quad (x\ge0),\quad
             |H'(0)|\le C_p\tau .
$$
取 $x_*=a_s^{-1}$，在 (3) 范围之内。用 $\mathcal P'(0)\le \mathcal P(x_*)/x_*$ 得
$$
            |[t^2]F|\le C_p a_s F(\sqrt{x_*}).
$$
这是从逼近中直接传递的标量不等式。按各词系数的绝对值求和，右端至多为 $C_p a_s \langle|Q|^p\rangle_{\sqrt{x_*}}$，左端控制协方差的一半。由第二式得证。

最后，$v$ 按本节选择时，沿横向图读一条仍带场的指定 $f\to f$ 桥，记未归一测度为 $\mu_{ff}^t$。切口恒等式和 (6) 在 (3) 下给
$$
    \int \bigg(\sum_i v_i T_i\bigg)^2 d\mu_{ff}^t
      \lesssim m_s^{-1} .                                           \tag{11}
$$
因为 $d\le s$ 时 $m_d\ge m_s$，且局部盒内对 $B(d)^2/B(s)^2$ 归一求和有界。距离超过 $s$ 时在 (5) 直接截为 $s$。此式在整盒极点场下只处理满足 (3) 的小尺度，下一步用 (10) 处理其它尺度。
