# 快速缩角时的圆盘选择

**原格估计及条件推论，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$，允许观察角随格距按固定幂次缩小。实际圆弧长仍以正幂发散，但弧相对公切线的高度已小于一格。此时角势本身以及沿路径的导数都可以用扣周长的圆盘熵替代。只要有一列时刻能控制圆盘余项的正部，就能把[全格距选择](endpoint.md)的斜率部分交给固定臂长的下界。此处不要求任何二进压强均值。所得同场端点条件是圆盘余项的比较，不能用先固定角再送格距的结论直接替换。

## 双肩力的幂次上盖

采用[双肩变分](../modular/fillet.md#公式)的 $D_*,I_b,W_b,M_b,G_b,\Delta_b$ 及[半圆盘](../modular/trapezoid.md#半圆盘的可积性)的 $B_0$。取 $R\ge1$，$c_1R\le r\le c_2R$，$0<b\le1/16$。设 $0<\gamma<1$ 使 $B_0(l)\lesssim\min(1,l^{\gamma-2})$，已有[压强幂次](../modular/mean.md#共同的尺度代价)给出这样的 $\gamma$。则
$$
 \boxed{\begin{aligned}
  0\le(R+r)I_b(R,r)
        &\lesssim R b^2+b R^{1/(2-\gamma)},\\
  0\le \Delta_b(R)/b
        &\lesssim R b^2,\\
  |G_b(R)-(Y-X)(\log R)|&\lesssim R b^2 .
 \end{aligned}}                                                     \tag{1}
$$
常数只用模型和固定比例。这里是对原格转动、格胞平移平均后的量，未估计任意给定格点转角下的根增量。

证明如下。由[平均圆盘](../modular/sweep.md#圆盘)，$D(s)\lesssim s$，$D'(s)/s$ 非负不增。把导数积在 $[s/2,s]$ 上得 $0\le D'(s)\le C$。所以相切圆盘在切点处的根增量
$$
             0\le h(D_s,z)=D'(s)/(2\pi s)\lesssim 1/s .
$$
若一个条件区域及其补区在根处各含一只半径 $s$ 的相切开圆盘，根增量的绝对值也至多为 $C/s$。上界用反单调性，下界将另一只圆盘与原条件放在不同侧用弱单调性。互补平均 $p$ 同样满足。

在[水平力的轮廓坐标](../modular/force.md#平面轮廓)中置
$$
 g_{R,b}(x)=
 \begin{cases}
    R-\sqrt{R^2-x^2},&0\le x\le R\sin b,\\
    x\tan b-R(\sec b-1),&x>R\sin b .
 \end{cases}
$$
单肩是图 $y=-g_{R,b}((-x)_+)$ 下方，双肩在 $x\ge0$ 上换成 $y=g_{r,b}(x)$ 下方。两图的导数都连续，Lipschitz 常数至多为 $C/R$，因为弧段二阶导数的绝对值至多为 $\sec^3(b)/\min(R,r)$。故任一边界点都有半径 $cR$ 的内外切圆盘。具体地，若图为 $y=f(x)$，边界点 $z$ 的外法向为 $n$，任一图上点 $w$ 满足
$$
                  |(w-z)\cdot n|\le (C/2R)|w-z|^2 .
$$
取 $cC<1$，则 $w$ 落在以 $z\pm cRn$ 为心、半径 $cR$ 的两个开盘之外，每个盘的内外归属由切点局部决定。

因此[力的被积函数](../modular/fillet.md#公式) $d_{R,r,b}(y)$ 处处非负且至多为 $C/R$。若 $y\ge 2Rb^2$，该点已在下侧末射线上，沿水平距切线接点至少
$$
         (y-R(1-\cos b))\cot b\gtrsim y/b .
$$
两图在半径 $c y/b$ 内均与同一半平面相合。再用[直边中段界 (2)](../modular/trapezoid.md#半圆盘的可积性)，有
$$
     I_b(R,r)\lesssim b^2+
       b\int_0^\infty\min(R^{-1},s^{\gamma-2})\,ds
          \lesssim b^2+b R^{-(1-\gamma)/(2-\gamma)} .
$$
在 $s=R^{1/(2-\gamma)}$ 分段即可。这证明第一行。$\Delta_b$ 的图形增量差至多 $C/R$，角权非负且至多 $C b^2$，积分长度为 $b$，即得第二行。最后用 $2\tan(b/2)/b=1+O(b^2)$ 及 $|Y-X|\le C R$，后者直接由 $D'$ 有界得到。

## 一张表

给定[紧支时间窗和两半径标签](transport.md#读数)，取
$$
 \frac1{2-\gamma}<\lambda<1,\qquad
 \epsilon(t)=e^{-\lambda t},\qquad
 \kappa=\min(2\lambda-1,\lambda-1/(2-\gamma))>0 .
$$
令 $F(x)=D_*(e^x)$，以时间 $t$ 作中心。取下列任一势，
$$
            M^0(t)=\tfrac12[\Sigma F]_t,
        \qquad M^1(t)=M(t,\epsilon(t)).
$$
后者用[双重角平均](transport.md#读数)。对充分大的 $t$，
$$
 \boxed{\begin{aligned}
   (M^0)'(t)&=\tfrac{\pi}2[\Sigma(Y-X)]_t,\\
  |M^1(t)-M^0(t)|+|(M^1)'(t)-(M^0)'(t)|
      &\lesssim e^{-\kappa t},\\
  \sup_{0<h\le1}|[U_{h\epsilon(t)}]_t-M^0(t)|
       +\sup_{0<h\le1}[W_{h\epsilon(t)}(e^x,e^y)
                         +W_{h\epsilon(t)}(e^y,e^x)]_t
      &\lesssim e^{-\kappa t}.
 \end{aligned}}                                                     \tag{2}
$$
这里 $U$ 为[未作开角平均的势](transport.md#读数)。每组实际半径均与 $e^t$ 可比，故势差和作功由 (1) 第一行以及 $W_b\le R I_b$ 得到。固定开角的导数按[半径变分](../modular/angle.md#半径方向)使用 (1) 其余两行。最后 $\partial_{\log\epsilon} M=p([M_\epsilon]_t-M)$，绝对值至多同阶，乘有界的 $-\lambda$ 没有损失。固定半径紧段上各次积分的支配和连续性同[紧支试验的导数](transport.md#同一张表的斜率)。这里没有要求 $\lambda$ 小于已有慢速输运允许的速度。

## 只需一列受控半径

用一列 $v_k\downarrow0$，仍设 $G_v(t)=[\Sigma(F_v-X)]_t$，$F_v$ 为[实际固定臂长割线](../modular/secant.md#割线)。假设
$$
          \lim_{v\downarrow0}\liminf_{t\to\infty}G_v(t)\ge0,
       \qquad \liminf_{t\to\infty} M^0(t)<+\infty .                  \tag{3}
$$
第二项现由[原格的圆盘共终上界](../cofinal/disk.md)直接得到，不需要第一项或全格距收敛。若只用早先的平均压强上盖，它也由
$$
                       \liminf_{j\to\infty}H_j<\infty
$$
推出。其中 $H_j=1+\sum_{i\ge2}2^{-\sigma|i-j|}\Pi_{2^i}$ 是[单个二进半径的压力费用](../modular/mean.md#共同的尺度代价)。这是因为[圆盘余项正部](../modular/sweep.md#圆盘)在当阶由 $C H_j$ 控制，有界位移只差固定倍数。压强前缀均值的下极限有限当然也够。

取 $d_k>0$ 趋零和 $T_k\to\infty$ 使 $G_{v_k}+d_k\ge0$ 于 $t\ge T_k$。令所有表共用 $M^0$。则
$$
      (M^0)'(t)+\tfrac{\pi}2 d_k
       =\tfrac{\pi}2\left(G_{v_k}(t)+d_k
                      +[\Sigma(Y-F_{v_k})]_t\right)\ge0 .           \tag{4}
$$
这里唯一用到的方向是 $F_v\le Y$。每张表上把 (3) 的好时刻向左取整，仅多付 $\pi d_k/2$，有共同的共终上界。可取 $L_k\to\infty$ 且 $L_k d_k\to0$。于是能够应用[整段平静的选择](../fixed/past.md#整段取等与纯不动场)和[同场势差检验](endpoint.md#只识别整段平静中的场)。所需的其余输入如下。

* 在 $M^0$ 的整段平静场上取得该文的伸缩识别与非白场条件，或采用[严格单调量](../fixed/order.md#选择定理)。
* 对其中的不动场，在同一列平静时刻上，$M^0$ 的差值聚点不含零的邻域。按 (2)，允许直接检验任意支于 $[1/4,1/3]$ 的物理角概率下的 $\mathcal R(t,\epsilon(t))$。两列开角都由实际半径决定。
* 在不动场上仍需[一次访问与完美子集条件](../isolation/passage.md#轨道和角势)。

若满足则得 W 及所有正竞争单位的分类。已有 (3) 时，沿任一满足整段平静、距 $T_k$ 趋无穷的中心列，(4) 右边两项的局部 $L^1$ 范数分别趋零，因而可用[三档半径的恢复](../fixed/kernel.md)同时取得移动臂和总量的单半径预算，仍依该文条带读数的局部有界或归一条件。

## 先固定臂长的取等

还有一项强于移动臂的结论。对任一整段平静列 $s_j$，有
$$
       \lim_{k\to\infty}\limsup_{j\to\infty}
          \int_{-D}^D(Y-F_{v_k})(s_j+u)\,du=0\qquad(D<\infty).
                                                                    \tag{5}
$$
事实上先固定 $k$，沿同一中心列使用第 $k$ 张表的 (4)，由于所有表是同一个 $M^0$，任意固定区间上左边的积分趋于该段长度乘 $\pi d_k/2$。取一个较大的固定区间，覆盖原区间和时间窗、标签的全部反向平移。被积函数非负，故可以去掉平均，各单半径的总损失至多为 $C_Dd_k$。再令 $k$ 增大即得 (5)。这里对固定表的结论利用了同一势的整段平静，仅凭一列移动 $v_j$ 的零损失并不够。

特别地，若中心列另有[有限窗口的局部费用界](../secant/limit.md#两个零点)，则 $J_0^*=0$。事实上对该处的 $\nu$，固定 $v>0$ 后 $Y-F_v$ 读出 $1-\min(1,w/v)$ 的积分，(5) 消去 $\{w=0\}$ 的质量，再用[两个零点的对应](../secant/limit.md#两个零点)即可。若选择[可逆的三档半径试验](../fixed/kernel.md#三档半径)，在 $X$ 局部有界时，$Y(s_j+\cdot)\,du-X(s_j+\cdot)\,du$ 也局部弱趋零。由 (4) 先对移动臂应用该文的恢复，再用同式的第二个非负项去掉臂长。这里 $X$ 的局部有界只为反卷积，(5) 本身不要求它。

## 接入普通时间的复返选取

若另有[一份好前缀](prefix.md#选择前缀)，取[三档半径试验](../fixed/kernel.md#三档半径)或仅取一份紧支时间核和相等的零标签。时间核与可选的标签扰动均按该文取截断指数的有限次或无穷次卷积。则 (3) 第一项已给出[一枚指数核的平均负部检验](window.md#一枚指数核)，得到同一条非高斯双向复返列的结论，不另要求同场端点和等式族刚性。

证明时记 $\mathcal A$ 为时间与两份标签合成的一变量卷积算子，$g_{i,v}=(F_v-X)\mathbf1_{[0,T_i]}$。有 $\|g_{i,v}\|_1\lesssim T_i$。固定 $v=v_k$，(3) 第一项给出 $\mathcal A g_{i,v}$ 在前缀内区的下界 $-d_k$，两端固定长度的积分代价为 $o(T_i)$，见[末端 (3)](prefix.md#选择前缀)。而
$$
      \int_{\mathbb R}\mathcal A g_{i,v}
          =2\int_0^{T_i}(F_v-X)\le2\int_0^{T_i}(Y-X)\le o(T_i).
$$
所以 $\lim_{k\to\infty}\limsup_i\|\mathcal A g_{i,v_k}\|_1/T_i=0$。

对任一固定 $\omega\in C_c^\infty$，同样有
$$
      \lim_{k\to\infty}\limsup_i
               \|\omega*g_{i,v_k}\|_1/T_i=0 .
$$
具体用[只往未来的反演](../fixed/kernel.md#只往未来的反演)。在 $L^1$ 上 $(11+5T_d)^{-1}$ 的几何级数绝对可和。每份截断指数核 $K_{\nu_l}$ 的逆由 $c_l^{-1}(1-e^{-2l}T_l)^{-1}(2-\partial_t)$ 给出，固定 $l>0$ 时平移级数绝对可和，微分可移给 $\omega$。因而可去掉任意有限个初因子。无穷卷积时先留下一小截尾，尾卷积对固定 $\omega$ 的 $L^1$ 误差由平移连续性趋零，乘 $\|g_{i,v}\|_1/T_i$ 仍一致受控。最后用 $L^1$ 逼近把 $\omega$ 换成双侧指数核。由 $F_v$ 关于 $v$ 的单调性，负部对任意 $v\downarrow0$ 也趋零，得到所述检验。

本页未给出由物理场确定圆盘余项的证明。与固定开角方案相比，(2) 的实角已处于近乎平直的格点尺度，这会改变几何识别的任务。

## 切点高度仍趋无穷的开角

**本节暂按条件推论读取。** 本节所用[正幂上界](power.md)的异侧比较未证。前面各节不依赖该项。

由[原前缀的估计 (7)、(8)](power.md#直臂作功和有限割线)可以把 (2) 扩到慢得多的缩角。这里重新指定开角函数，且压强增长条件也改变。令 $a(t)$ 正且趋于无穷，$a$ 为 $C^1$，$|a'|$ 有界，取
$$
  \epsilon(t)=e^{-a(t)},\qquad
  k(t)=\lceil(t+d)/\log 2\rceil,\qquad
  \mathcal E(t)=e^{-c a(t)}
                 P_{k(t)}.
$$
$d$ 为固定正数，大于时间试验和标签支撑半径之和，$c=\rho/(3+3\rho)$ 取上述估计的幂次。对充分晚的时间有原格式
$$
 \begin{aligned}
   &|M^1(t)-M^0(t)|+|(M^1)'(t)-(M^0)'(t)|
       +\left|(M^0)'(t)-\tfrac\pi2 G_{\epsilon(t)}(t)\right|\\
   &\quad +\sup_{0<h\le1}|[U_{h\epsilon(t)}]_t-M^0(t)|
        +\sup_{0<h\le1}
               [W_{h\epsilon(t)}(e^x,e^y)+W_{h\epsilon(t)}(e^y,e^x)]_t
                          \lesssim \mathcal E(t).                  \tag{6}
 \end{aligned}
$$
事实上在每个时刻将 $\epsilon(t)$ 当作一个固定角使用，所有较小的力都由该角上盖，作功用 $W_b(R,r)\le R I_b(R,r)$。对角固定的时间导数，把导数移给紧支时间核即可，同样只付力的上界。开角变化项按 (2) 后的导数公式处理。最后 $(M^0)'-\pi G_v/2$ 是非负的割线损失，直接由同一估计控制整个固定窗口。这里允许将第三项中的 $G_{\epsilon(t)}$ 换成任意 $G_v$，$0<v\le\epsilon(t)$。在未平均的直臂上也有
$$
      \int_{t-d}^{t+d}\!\left[
         \int_0^{\epsilon(t)}J_\infty(e^s,\theta)\,d\theta
                      +(Y-F_{\epsilon(t)})(s)\right]ds
                   \lesssim\mathcal E(t).
$$

例如以下两套条件均使 $\mathcal E(t)$ 快于 $t$ 的任意负幂趋零。

* 若 $P_k\le C_1(1+k)^{C_1}$，可取 $a(t)=\log^2(2+t)$。此时 $e^t\epsilon(t)^2=e^{t-o(t)}$。
* 若 $\log P_k=o(k)$，可取 $a(t)=\lambda t$，其中任一 $0<\lambda<1/2$ 均可。此时 $e^t\epsilon(t)^2=e^{(1-2\lambda)t}$。

因此两种情况下都能在实际弧长和离切线高度同时发散时使用盘势，端点物理试验可在固定正比例的小角上读。[全尺度柱曲率及压强](../cofinal/bound.md)已给出这两项压强条件，尚缺本节开头所用的正幂上界。单有 $P_{k_i}=O(k_i)$ 的子列时，第一种选择仍适用于 $t+d\le k_i\log2$ 且 $t\ge c_0 k_i$ 的每个中心，$c_0>0$ 固定。

只要 $\mathcal E(t)\to0$，(3) 中的第一条件可改成更弱的
$$
                 \liminf_{t\to\infty} G_{\epsilon(t)}(t)\ge0.
$$
确实由 (6) 直接得到 $(M^0)'$ 的晚期下界，故全列选择的斜率和同场实角势试验都成立，仍需该页列明的其余输入。这个改动只给出沿移动臂的取等。若还要 (5) 中先固定臂长的顺序，仍须 (3) 或对所选平静列另证这一交换。
