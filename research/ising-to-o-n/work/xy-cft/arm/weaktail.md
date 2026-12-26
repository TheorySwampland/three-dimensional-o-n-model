# 保留任意弱外端的单侧迟返与首达

**原格推导，待复核。** 假设三维最近邻自由 XY 在 $\beta_\chi$ 的[非零全格距极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。沿用[完整窗端的正锥](weakcone.md)的记号。以下给出单侧首达的相对估计，代价为局部换端的**一次**剂量。

## 回到近端的实际时间

在边长 $s$ 的格块 $Q$ 的 $C_0s$ 邻域保留全部键与单位振幅，$C_0$ 固定充分大，外图可任意删弱。$f$ 是 $Q$ 的均匀概率，$y$ 支在邻域外，可为非负端窗。从 $x\in Q$ 到 $y$ 的普通复桥记为 $\Pi_{xy}$，质量为当前图中 $G(x,y)$。$T_i^>$ 只计首次达到 $x+\partial Q_s$ 后的实际时间，不计到达处的当次停留。令
$$
       L(s)=(\log(2+s))^{2+\epsilon},\qquad \epsilon>0 .
$$
有固定的 $c_0>0$ 使对 $1\le h\le c_0s$，
$$
 \boxed{\quad
   \sum_x f_x\int\sum_{i\in x+Q_h}T_i^>\,d\Pi_{xy}
                \le C L(s) G(f,y)\Gamma_h\sqrt{b_s/b_h}.
       \quad}                                                       \tag{1}
$$
若[正场固定剂量检验](../winding/replace.md#结论)成立，可取 $L=1$。这里无需两端有任何绝对下界。与[全格普通迟返](../amplitude/first.md#首达前的时间和回头的代价)相比，处理任意外图时不能在不断推远的镜面之外仍假设原图完整。下面只在距切口为 $s$ 的固定小倍数处换一次硬端。

## 在余图中改接一枚硬端

先取点 $y$。固定 $x,i$，$l=1\vee|i-x|_\infty\le h$。在 $i$ 的晚到时间处切开，反读去 $x$ 的一臂。在这臂上从 $i$ 沿步列至首次达到 $i+\partial Q_{\lfloor l/4\rfloor}$ 处停下，不读此次停留，记活动点 $z$、传递权 $d\alpha$、所余振幅 $p$。若 $l<8$ 则不走，取 $z=i$。$G_p,C_p$ 含所有标签各自的实际振幅。按[只读短臂的开头 (3)–(4)](../amplitude/first.md#只把一条臂读到小盒外)，
$$
 \begin{aligned}
 \int T_i^>\,d\Pi_{xy}
     &\le \int \Pi^p_{zx}\{\gamma\text{ 出 }i+Q_{\lfloor s/2\rfloor}\}
                         G_p(i,y)\,d\alpha,\\
 \int C_p(z+i-w-y)\,d\alpha &= C(2i-w-y),\\
 \int G_p(z,i)\,d\alpha &\le C b_l .
 \end{aligned}                                                     \tag{2}
$$
第二式只用于 $|w-i|\gtrsim s$。它同时保留两种配偶指派，第一式只保留其中的一种再放大后一臂。末式是普通根闭迹走出小盒的质量上界，用[任意削弱图的同根触面](corridor.md#根闭迹触一座小盒)。$l<8$ 时末式以总量计。

以 $m_A^p$ 表示只在 $A=i+\partial Q_{\lfloor s/3\rfloor}$ 全钉正时的磁化。第一式中的出盒质量至多
$$
       C_{p,A}(z+x)\le m_A^p(z)m_A^p(x)\lesssim a_s m_A^p(z),
                         \qquad a_s^2=g_s .
$$
第一步用[真实触及](../winding/replace.md#实际触及)，第二步用[同号软二矩](../../switch/visit/bridge.md#软二矩)，末步由补边及[全正一臂](../crown.md)。取一座固定的 $s$ 级大格块 $P$ 包住 $Q$ 的二倍邻域，令 $F$ 为其均匀概率。$C_0$ 选到使所用弱窗比较在 $P$ 仍成立。将 $A$ 分成有界多片，逐片包在半径 $\lfloor s/1000\rfloor$ 的小盒内。取 $c_0$ 足够小，各小盒及十倍邻域在原图完整且没有被刚读去的那段路碰到。由[一枚直接场端的分片](../winding/replace.md#每次只保留有明腿直接到达的支撑)、[小盒换端](../smoothing/exchange.md#小盒替换)及[一次剂量](nearly.md#中间正场的二次对数剂量)，
$$
         m_A^p(z)\le C L(s) G_p(z,F)/a_s .
$$
只在这一步引入 $L$。$P$ 可取边长 $8s$ 并与 $Q$ 同心，取整无关。即使第二端 $y$ 离原图很远，以上各步也未对它加接线。

## 相对行和

上式中可将 $F$ 换为 $F_i=F\mathbf1_{\{|w-i|\ge s/4\}}$，因为所有十倍小盒都在此范围。令
$$
     B_{xi}=\int G_p(z,F_i)G_p(i,y)\,d\alpha,\qquad
          H_i=C(2i-F-y),\qquad M=G(F,y).
$$
对每枚 $w$ 用[双份 Ginibre](../../infrared/charged.md#证明)后在 $F_i,d\alpha$ 中作 Cauchy，由 (2) 及普通 Wick，
$$
 \begin{aligned}
    B_{xi}^2
    &\le \int C_p(z+i-F_i-y)\,d\alpha
              \int C_p(z+y-F_i-i)\,d\alpha\\
    &\le H_i\big(B_{xi}+C b_l M\big).
 \end{aligned}                                                      \tag{3}
$$
每处 $F_i$ 都表示一枚正权腿。第一项用 (2) 后才放大到 $F$；第二项展开普通 Wick 后只把 $G_p(w,y)$ 恢复到原图。于是
$$
       \int T_i^>\,d\Pi_{xy}\le C L(s)(H_i+\sqrt{H_i b_l M}).
$$
由[完整窗的单点下界](point.md#固定起点只增加一个三点项)及[任意两枚弱端的一访 (1)](../wire/pair.md#结论)，
$$
                M\lesssim G(f,y),\qquad
                \sum_{i\in P}H_i\lesssim s^3 b_s M.
$$
按 $f_x\mathbf1_{\{|i-x|\le h\}}$ 求和，$\sum_{l\le h}(1+l)^2 b_l\lesssim\Gamma_h$。每个 $i$ 至多对应 $C h^3$ 枚 $x$，故 Cauchy 给出
$$
   \sum_x f_x\sum_{i\in x+Q_h}(H_i+\sqrt{H_i b_l M})
                 \lesssim h^3 (b_s+\sqrt{b_s b_h}) M .
$$
这就是 (1)。有界 $s$ 由[相对上占据](weak.md#完整小窗到任意弱端的实际步数相对矩)增大常数即可。

## 首达以前

使用[弱端正锥 (1)](weakcone.md#结论)的内点集合 $I_j(x)$，以 $B(x)$ 表半径 $R_j\ge\max(h_0,R_0)$ 的各档之并。设 $T^<$ 只计在从 $x$ 首次达到半径 $s$ 前的时间。存在固定 $c>0$ 使
$$
   \sum_x f_x\Pi_{xy}\{T_{B(x)}^<\le u\Gamma_s\}
     \le C L(s)\big[u^c+(h_0/s)^c\big]G(f,y),
         \qquad 1\le h_0\le s,\quad 0<u\le1 .                      \tag{4}
$$
取 $a=\max(u,h_0/s)$，只须考虑 $a$ 充分小。选 $h$ 为不超过 $s a^{1/6}$ 的最大档半径。则 $h\asymp s a^{1/6}$，$u\Gamma_s/\Gamma_h\lesssim a^{1/2}$ 且 $\sqrt{b_s/b_h}\lesssim a^{2\eta}$ 对某个 $0<\eta<1/4$ 成立。由 (1) 及 Markov，半径 $h$ 内的晚返时间超过 $a^\eta\Gamma_h$ 至多付 $C L(s)a^\eta G(f,y)$。其余路径若在 (4) 左侧，则对半径从 $h$ 到 $h_0$ 的各档，全程时间之和至多 $C a^\eta\Gamma_h$。在[确定速率的指数估计](weakcone.md#在同一个递推中保留端权)中只启用这些档里半径至少 $h a^{\eta/6}$ 的部分即可。确实其证明中的初期卷积误差和检查费用按实际半径除以 $s$ 计，不启用的大档对后代没有损失。档数至少是 $\log(1/a)$ 的一个固定正倍数减常数，而在上述事件上指数成本有界，得到 (4)。

按[先保留远处记录](weakcone.md#已经读过的外面)，(1)、(4) 都可带远处预定的非负时间剂量，或带横向实色路所见的远处非负纵场，右端用相应的真实总量。这里只在第一节的硬端替换上仍有对数幂，故 (4) 未给先送 $s$ 再送 $u$ 的无损估计。
