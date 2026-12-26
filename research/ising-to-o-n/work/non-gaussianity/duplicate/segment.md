# 真实入步的零场终点预报只需紧邻的已走段

**研究推导，待复核。** 取[带场角图](angle.md#结论)中的三维零场最近邻铁磁单位球面，任意固定有限 $N\ge3$，在偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 的宽二荷纪录及磁链共同子列送格距。下面在整张物理图上比较两份真实余半径。允许参考谱有跳跃，允许入步处出现一个额外首根。

## 省去早段

非负非零光滑紧支体窗 $w,F$ 用磁窗单位，按 $w\to F$ 普通桥读到第一次进入一份预定格点集的入步，成功时记时刻 $\sigma$、入点 $y$，未付本次停留。时间除以 $m_R=R^3 b_R$，$L_{a,b}$ 记这段路的**未定标**逐点时间表。给 $0\le s<\sigma$ 写
$$
      Q_s=\mathbf1-L_{s,\sigma},\quad q=\mathbf1-L_{0,\sigma},
       \qquad l_b(g)=V_b(y,g)/V_b(y,F).
$$
$V_b$ 表平方半径 $b$ 上含实际半径的零场单色二点，实色用 $\sqrt2s^a$。于是 $l_q(g)$ 是真实停时的终窗比，$l_{Q_s}(g)$ 只读从 $s$ 到入步的资料。

固定非负光滑紧支窗 $0\le g\le F$ 和 $\delta>0$。在成功的桥上有
$$
 \boxed{\qquad
     \int_0^{(\sigma-\delta)_+}
             |l_q(g)-l_{Q_s}(g)|\,ds
                    \xrightarrow{\Pr}0 .
     \qquad}                                                        \tag{1}
$$
失败时置零。可允许任意固定有限组窗，及[补回早段](repaint.md#拿掉两枚早段时标)末段所说的仅由中段判定的入步规则。若按预定次序首次穿越多张格面，则积分上端改用第一张的首次穿越减 $\delta$，$Q_s,q,y$ 仍用最后一次指定的入步。

特别地，$\sigma>2\delta$ 时在 $[\sigma-2\delta,\sigma-\delta]$ 均匀抽一枚 $s$，预报差趋零。先格距后 $\delta\downarrow0$，或选足够慢的 $\delta_R\downarrow0$，因此只需任意短的已走路段。这里没有把可见跳跃内的真实步列省掉，也未把积分改成逐路任取 $s$ 的上确界。

若 $N=3,4$，还可将被积式换成
$$
                   1\wedge
               \left|\frac{V_q(y,F)}{V_{Q_s}(y,F)}-1\right| .       \tag{2}
$$
一般分量上也有 (2) 的一个版本，限制在
$(V_q(F,F)-G(F,F))_+=o_{\Pr}(1)$ 的前缀即可，精确表述见下文。只要 $F>0$ 于一座内球，在非空余段上，已知报告后的[可见右点](visible.md#结论)对真实终点的预报正是 $l_q(\chi F)$ 的极限。因此 (1) 给出这一批势比的短段替换。

## 中段上的两根活动臂

暂假设 $w\le C F$，先以 $F$ 作起窗。在一次停留内按定标时间取起刀 $s$，点为 $i$，随后只在中段判定第一次入步。取非负光滑紧支窗 $\phi,\chi$，两支撑有正间隔。给中段的裸测度 $d\nu$ 取权
$$
      \frac{\phi(i/R)}{m_R}\int_s^\sigma\chi(I_u)\,du
$$
并对 $i$ 求和，$I_u$ 是真实位置除以 $R$。中段从 $i$ 开始，至 $y$ 的入步边为止，扣过的图为 $Q=Q_s$。按[实际时间密度](../traceaxis/active.md#普通链的绝对时间)，给定这段，在 $Q$ 上开两条共表臂 $i\to F,y\to F$，前者倒读，后者正读。未加中段以前的入集限制。所得联合测度写作 $\mathcal M$，其整条路边缘受 $\mu_{F,F}$ 乘两枚时间权的支配，因为指定 $s$ 即唯一确定后面的入步。要求在第一刀以前未入集只须取子测度。

对每张余表 $b$ 取
$$
    P_b(t)=\langle e^{\sqrt2 t X_F}\rangle_b,\qquad
    K^b_{uv}(t)=\langle Y_u Y_v\rangle_{b,\sqrt2 t F},
$$
$X,Y$ 为不同的实色，场沿 $X$。对 $u=i,y$ 记
$$
   P=P_Q,\quad W_u(t)=K^Q_{uF}(t),\quad H(t)=K^Q_{iy}(t).
$$
令 $D(t)$ 为两臂不接场的共表质量，故每对实际臂相对零场乘 $P_{q_*}(t)/P(t)$，$q_*$ 是两臂也扣完的末图。中段边缘及整路换场分别为
$$
   d\mathcal M|_{\rm 中段}=D(0)d\nu,\qquad
   d\mathcal M_t=\frac{P_{q_*}(t)}{P_{\mathbf1}(t)}d\mathcal M,
   \qquad
   d\mathcal M_t|_{\rm 中段}=\frac{P(t)D(t)}{P_{\mathbf1}(t)}d\nu .
$$
由[末图集中 (1)](../saturation/center.md#结论)和[紧区时间矩](../saturation/zero.md#宽纪录)，对固定 $t$ 有 $\|\mathcal M_t-\mathcal M\|_{\rm TV}\to0$。各个固定阶的末图配分系数也依 $\mathcal M$ 一次均值恢复原图高斯值。

将两臂改成 $y\to i$ 的一条普通桥，有
$$
 \boxed{\quad
       \sup_{t\ge0}\limsup_R
           \int \frac{P(t) H(t)}{P_{\mathbf1}(t)}d\nu <\infty .
       \quad}                                                        \tag{3}
$$
确实中段拼上这一条就给 $i\to i$ 的真实普通桥，给定整路，所用入步至多一个。再从 $\chi$ 标记处切开，用两根横轴 $Y,Z$ 读两段，积分至多为
$$
     \frac1{m_R^2}\sum_{i,k}\phi(i/R)\chi(k/R)
                   \langle Y_i Z_i Y_k Z_k\rangle_{\mathbf1,\sqrt2 t F}.
$$
这就是[真圈的第二枚根 (4)](repaint.md#真圈的第二枚根)的估计。由[分离横轴张量 (2)](../offdiagonal/window.md#结论)可按固定场取极限，所得界与场强无关。

## 大场下去掉一根已走臂

在 $D(0)>0$ 的中段上记
$$
       R(t)=W_i(t)W_y(t)/D(t).
$$
这里 $R(t)$ 与格距参数 $R$ 用括号区分。由[同异号比较 (3)](../overlap/meeting.md#反号腿与有限图比较)，
$$
           0\le R(t)-1\le H(t)/(t^2 D(t)).
$$
先完成 $u$ 臂，令 $v$ 为另一编号，$Q_u$ 为再扣完 $u$ 臂的图，$W'_v(t)=K^{Q_u}_{vF}(t)$。则对任意 $\epsilon>0$，
$$
 \boxed{\quad
      \limsup_R \mathcal M\left\{
          |R(t)-1|+\left|\frac{W'_v(t)}{W_v(t)}-1\right|>\epsilon
                                \right\}
                     \le C_\epsilon/t^2\qquad(t>0).
         \quad}                                                      \tag{4}
$$
这里没有假设 $Q$ 或 $Q_u$ 上首根消失。

证明第二项时，在 $Q$ 上只读一条带场 $u\to F$ 普通桥，按 $W_u(t)$ 归一，期望记为 $\mathbb E^t_u$。有
$$
      \mathbb E^t_u\left(\frac{W'_v(t)}{W_v(t)}-1\right)^2
                         \le\frac{H(t)}{t^2 W_u(t)W_v(t)} .           \tag{5}
$$
确实[带场行比较](../arrival/linear.md#一根弱腿的两场亲和度)用 $g=\delta_v$、实场强 $\sqrt2t$，保留右边的带场磁化。按普通二点的齐次性可先把 $F$ 除以自身标准差、把场强乘回这一标准差。换成带场单臂概率以后，未除以 $W_v(t)^2$ 的平方差受
$$
   \frac{-2}{(\sqrt2 t)^3 W_u(t)}
      \left.\frac{d}{da}
              \langle Y_uY_v\rangle_{Q,\sqrt2t F+a\delta_v}
                                              \right|_{a=0}
     \le\frac{2 H(t)\langle X_v\rangle_{Q,\sqrt2t F}}
                   {(\sqrt2 t)^3 W_u(t)}
$$
控制。导数中的三点 $\langle Y_u Y_v X_v\rangle_{Q,\sqrt2t F}\ge0$，给出各轴绝对值后看符号即可。转动得 $\langle X_v\rangle_{Q,\sqrt2 t F}=\sqrt2 t W_v(t)$，得到 (5)。

给定中段，$\mathcal M_t$ 的第一条臂相对这份单臂律的密度正是 $R(t)U$，$U=W'_v(t)/W_v(t)$。在 $|U-1|>\epsilon/2$ 的部分有 $U\le C_\epsilon(U-1)^2$。用 (5) 再乘中段边缘，右边只剩 (3) 的积分乘 $C_\epsilon/t^2$。第一项按同异号比较有同一界，换回零场就得到 (4)。

## 反读起刀排除第二枚首根

除去各臂的零场总质量，记
$$
          P_u(t)=\frac{P(t)W_u(t)}{W_u(0)},\qquad
          P_{iy}(t)=\frac{P(t)D(t)}{D(0)},\qquad
          E(t)=e^{t^2G(F,F)} .
$$
以下取 $\mathcal M$ 的任一联合聚点，质量趋零的子列无需讨论。$P_{iy}$ 是末图配分给定中段的条件平均，各阶系数依测度趋于 $E$ 的系数。从 $P$ 到 $P_u$ 再到 $P_{iy}$，在变量 $t^2$ 上有[正荷源交错 (3)](../overlap/interlace.md#一边沿正荷源交错)，每次至多少掉一枚最大根参数。于是 $V_Q(F,F)$ 紧。确实若沿末行收敛的一列样本它趋于无穷，将变量 $t^2$ 除以此方差，首行除前两枚以外的根参数总和连同指数项都趋零。极限为至多二次的多项式，一次系数一，但在负实轴上模至多一，矛盾。

因此可把各行系数取入联合极限，极限仍用原记号。几乎处处有
$$
   P(t)=E(t)\prod_{\ell=1}^{r}(1+d_\ell t^2),\qquad
   P_u(t)=E(t)\prod_{\ell=1}^{r_u}(1+e_{u,\ell} t^2),
       \qquad P_{iy}(t)=E(t),                                      \tag{6}
$$
其中 $d_\ell,e_{u,\ell}>0$，$r\le2$，$r_u\le\min(1,r)$。这是因末行根参数平方和趋零，往上每多保留一枚根，余项一次和与末行的差至多为所跳过的尾根之和。收敛可在任意复紧集上读取。由 (3) 及 (4) 以前的同异号比较，$R(1)$ 在 $\mathcal M_1$ 下的一次积分有界，故在 $\mathcal M$ 下紧。代入
$$
          R(t)=R(0)\frac{P_i(t)P_y(t)}{P(t)P_{iy}(t)}
$$
知 $R(0)$ 也紧。把它一同取极限，仍有 $1\le R(0)<\infty$。

记 $B_v=W'_v(0)/W_v(0)$，暂在 $[0,\infty]$ 内取联合极限。有限图给定中段，先读 $u$ 臂相对无场单臂概率的密度为 $R(0) B_v$，故 $B_v<\zeta$ 的条件概率至多为 $\zeta R(0)$。由紧性，极限中 $B_v>0$ 几乎处处。

先读 $y$ 臂时，$Q_y$ 恰是从整条路**倒读**到起刀 $i$ 时的余图。该刀按时间积分，故由[可见时间的首根消失 (1)](../largefield/visible.md#结论)及单腿交错，
$$
                    \frac{W'_i(t)}{W'_i(0)}\ \longrightarrow\ 1 .
$$
这里可将入步是否存在的限制放掉，额外一枚 $\chi$ 时间先截断，由紧区时间矩放开。先读 $i$ 臂时，$Q_i=q$，在正读的整路上是真实前缀。由[任意前缀的一根方向 (1)–(2)](../spur/direction.md#结论)和该文的单臂末图条件式，
$$
       \frac{W'_y(t)}{W'_y(0)}
              \ \longrightarrow\ \frac1{1+a t^2},\qquad
       a=\lim (V_q(F,F)-G(F,F))_+ .
$$
该前缀估计可在实际时刻取上确界，仍按整路带两枚紧区时间来支配。以上先对各个固定正整数 $t$ 补取共同极限。

所以在聚点上，当整数 $t\to\infty$，由 (4) 有
$$
    R(t)\longrightarrow1,\qquad
    B_i\frac{P(t)}{P_i(t)}\longrightarrow1,\qquad
    \frac{B_y}{1+a t^2}\frac{P(t)}{P_y(t)}\longrightarrow1             \tag{7}
$$
依测度成立。每式左边消去共同指数后都有逐样本的扩充极限，故极限几乎处处为一。尤其两个 $B_v$ 都有限。中式给 $r_i=r\le1$，首式再给 $r_y=0$。写 $d=\lim(V_Q(F,F)-G(F,F))_+$，有
$$
        P(t)=E(t)(1+d t^2),\qquad P_y(t)=E(t).
$$
末式遂化成
$$
       \boxed{\quad
          a=d=0,\ B_y=1
                  \quad\text{或}\quad
          a,d>0,\ B_y d=a .
       \quad}                                                        \tag{8}
$$
更有 $B_i=1/R(0)$，从 $P_i/E$ 的一次系数看即可，在 $r=0$ 时两者都为一。

这个附加等式还说明，$\mathcal M$ 下给定中段，**仅保留正读的 $y$ 臂**，其整条微观路边缘与 $Q$ 上单独 $y\to F$ 的普通桥概率相差总变差趋零，按中段边缘取一次均值。事实上密度为 $R(0)B_i$，在真实联合试验中趋一。总变差只须在真实试验下积分 $(1-1/(R(0)B_i))_+$。此句使用的是放开起刀以前限制的 $\mathcal M$。

## 变终窗消掉剩下的秩一方向

将起终窗同时换成 $b=F+\theta g$，对 $|\theta|<1/2$ 的可数稠密表及 $\theta=1$ 重做上述推导。这些试验的整路权与原试验可比，且中段规则不变，故可在原 $\mathcal M$ 下同时读到其结论。对同一份聚点写
$$
     L(b)=\lim l_q(b),\qquad L'(b)=\lim l_Q(b),\qquad
     B_y(b)=\lim\frac{V_q(y,b)}{V_Q(y,b)}=B_y\,\frac{L(b)}{L'(b)} .
$$
方差余项相应记作 $a(b),d(b)$。由[单臂预报的秩一公式](../spur/direction.md#复源对数导数)有
$$
                       a(b)=a L(b)^2,\qquad d(b)=d L'(b)^2 .        \tag{9}
$$
给出第二式的理由，因为 $Q$ 本身未必按一条原始普通桥的前缀抽取。在 $F,g$ 的复张成上，刚证的 $P_y=E$ 和首行至多一根给
$$
    \lim\langle e^{X_b}\rangle_Q
           =e^{G(b,b)/2}\big(1+A(b,b)/2\big),\qquad
    \lim\frac{\langle X_y e^{X_b}\rangle_Q}{V_Q(y,F)}
           =e^{G(b,b)/2} L'(b),
       \qquad A=\lim (V_Q-G).
$$
先读实开集中的可数稠密一族及其倍数，按展开正性放大到 $C F$ 及根交错即有复紧集统一界。把第一式对实窗作特征函数反演，得 $A\ge0$。具体在 $G(b,b)>0$ 的实方向，高斯密度乘 $1+A(b,b)(x^2/G(b,b)-1)/(2G(b,b))$ 必须非负，零方差时用特征函数有界。若 $L'(c)=0$，取 $b=F+\mathrm i t c$，第二式乘第一式的共轭后取实部，由实轴稳定性非负。故 $1+A(F,F)/2-t^2 A(c,c)/2\ge0$，得到 $A(c,c)=0$。这就证明 (9)。

若 $a=d=0$，则 (8) 用于 $b=F+g$ 得 $B_y(b)=B_y=1$，故 $L(g)=L'(g)$。若 $a,d>0$，则
$$
      a L(b)^2=B_y(b)d L'(b)^2
             =a L(b)L'(b) .
$$
同样取 $b=F+g$ 即得 $L(g)=L'(g)$。两种情形均已证明 (1) 对 $\mathcal M$ 的相应依测度结论。在第一种情形还得到 (2)。当 $N=3,4$，由[全前缀首根界 (2)](../spur/lock.md#第一枚根不能单独消失)和末图集中必在第一种情形。

## 撤去两枚光滑权

按[最大胞时间 (6)](../offdiagonal/separate.md#用途和近对)，先把整路限制在固定大盒及总时长上界内，再取固定小 $r$，可令任何以某个 $I_s$ 为中心的 $r$ 球的全程占用都至多 $\delta/2$，另付例外质量任意小。确实每个球由常数个固定网格胞覆盖。因此只要 $s<\sigma-\delta$，中段在距 $I_s$ 至少 $r$ 处的时间不少于 $\delta/2$。用有限多个上述 $\phi,\chi$ 的积盖住大盒内这批分离位置对并求和。取回第一刀以前的未入集限制及起窗 $w\le C F$，由被积式有界即得 (1)。精确地，对任意 $\epsilon>0$ 还得到
$$
 \lim_{\zeta\downarrow0}\limsup_R \mu_{w,F}
  \left\{\sigma\ \text{成功},\ (V_q(F,F)-G(F,F))_+\le\zeta,\
          \int_0^{(\sigma-\delta)_+}
            1\wedge\left|\frac{V_q(y,F)}{V_{Q_s}(y,F)}-1\right|
                                           ds>\epsilon\right\}=0.  \tag{10}
$$
这是在每个聚点用 (8) 的第一种情形，再取闭集上界。

对一般起窗，在证明中以 $H=w+F$ 作大窗，同取子窗 $F,g$。在 $w\to F$ 试验中，$V_q(y,F)/V_q(y,H)$ 以高概率离零，因为它恰是成功前缀上相对 $w\to H$ 的密度。故已证的两份比值比较可除回 $F$，分母过小的 $s$ 集由该比较控制长度。对 (10)，按 $H$ 的秩一式，
$$
    (V_q(F,F)-G(F,F))_+
      =(V_q(H,H)-G(H,H))_+
                     \left(\frac{V_q(y,F)}{V_q(y,H)}\right)^2
                         +o_{\Pr}(1).
$$
先限制此比值有正下界，(10) 用于 $H$ 后同样除回 $F$ 即可。

这里尚无对独立于宏观时间间隔的逐格点误差界。尤其不能由 (1) 把终点预报换成未经扣表的 $V_{\mathbf1}(y,g)/V_{\mathbf1}(y,F)$。
