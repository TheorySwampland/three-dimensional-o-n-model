# 指定格点的任意选层下尾与双臂前缀的移动

**研究推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。沿用[联合纪录](joint.md)的 $g_R,b_R,\Gamma_R,\mathcal E,\mathcal D$。$\mu_{ab}$ 为普通桥，质量 $G(a,b)$，真实时间表 $T$。固定 $0<c_0<C_0<\infty$，设
$$
       R=2^k,\quad k\in\mathcal D,\quad
       c_0 R\le |a-x|,|b-x|\le C_0 R .
$$
两端 $a,b$ 可以重合。以下距离用最大范数。

## 从平均到每个格点

任取有限集合 $\mathcal S\subset 2^{\mathcal D}\cap[1,R]$，$m=|\mathcal S|$。存在固定 $c,C>0$ 使
$$
  \boxed{\quad
     \int T_x\exp\!\left(-\sum_{s\in\mathcal S}
                    \frac{T(x+Q_s)}{\Gamma_s}\right)d\mu_{ab}
                          \le C g_R b_R e^{-c m}.
  \quad}                                                            \tag{1}
$$
以 $\mathcal V$ 记访问集。对某个固定 $u>0$，另有
$$
   \mu_{ab}\left\{x\in\mathcal V,\quad
         \#\{s\in\mathcal S:|\mathcal V\cap(x+Q_s)|\ge u\Gamma_s\}
                                   \le u m\right\}
                             \le C g_R b_R e^{-c m}.                \tag{2}
$$
若 $a,b$ 另有固定比例的距离下界，[分离三点下界](../../embedding/association/harmonic-bridge.md)使两式均为相对下尾。这里不预设任何全格距极限或二荷和的上界。

## 终端移位所需的两项

写 $H_{uv}(x)=C(2x-u-v)$。设 $1\le r\ll R$，$|a'-a|\le r$。取 $l=\lfloor\sqrt{rR}\rfloor$，$w=x+l e_1$。有某个 $\gamma>0$ 使
$$
    H_{aa'}(x)\lesssim g_R b_R(r/R)^\gamma,\qquad
    C(2x+w-a-a'-b)\lesssim g_R^2 b_R(r/R)^\gamma .                  \tag{3}
$$
首式按[同号点裂 (2)–(3)](../axis/scale.md)的证明，取近团 $a,a'$ 和重合的两枚远端 $x$。说明如何再保留一份 $b_R/g_R$。该文 (3) 用二荷纪录 $s$ 接链时，近团沿线位置 $z$ 的同点量
$$
              C(2z-2x)\lesssim b_R^2
$$
由轴向位置上界及固定倍率比较给出。故按[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)及不带倍数的三角式，对 $s$ 在该文允许的纪录中有
$$
           H_{aa'}(x)\lesssim
                    (1+(1+r)/s)\Theta_s b_R^2.
$$
这里 $\Theta_R\asymp g_R/b_R$。由于 $s$ 的选取及[跨越无纪录段](../axis/scale.md#跨过没有纪录的区间)只用 $\Theta_s/\Theta_R$ 的界，仍得到首式的正幂。若 $a=a'$ 也可直接用 $b_R^2$ 和 $\Theta_R\gtrsim R^\gamma$。

次式用共同负源 $F=(z_a+z_{a'}+z_b)/g_R$。对正标签表 $D$，置
$c(D)=\langle \prod_{i\in D}z_i\bar F^{|D|}\rangle/|D|!$。有
$$
      c(x)\gtrsim1,\qquad c(x,x)\lesssim b_R/g_R,
                \qquad c(x,w)\lesssim (l/R)^{\gamma_1}.
$$
分别由固定倍率比较、[一枚远腿 (2)](../drift/occupation.md#本地数据)及[同号点裂 (2)](../axis/scale.md#用长段与短段覆盖全部过去的同号点裂)。于是
$c(x,x,w)\le c(x,x)c(x,w)/c(x)$
由[同号稳定性](../axis/shift.md#反号源固定后的同号比)。在展开中保留所需的三枚标签即可，适当缩小 $\gamma$。

## 任意局部时间衰减

令任意 $v\ge0$ 支于 $x+Q_r$，置
$$
             J(a,b;v)=\int T_x e^{-v\cdot T}\,d\mu_{ab}.
$$
则有
$$
        |J(a,b;v)-J(a',b;v)|
                    \lesssim g_R b_R(r/R)^\gamma .                 \tag{4}
$$
可缩小 $\gamma$。在大自由盒内用[时间衰减](damping.md)取随机余图 $q$，使 $2J(a,b;v)=\mathbb E H^q_{ab}(x)$，先采用有限盒读数。按[远腿换位 (2)](../pressure/fixed.md#在削弱图中换远端)，
$$
   |H^q_{ab}(x)G_q(a',w)-H^q_{a'b}(x)G_q(a,w)|
     \le C_q(2x+w-a-a'-b)+H^q_{aa'}(x)G_q(w,b)
     \lesssim g_R^2 b_R(r/R)^\gamma
$$
由 Ginibre 及 (3)。对 $p=a,a'$，时间衰减只损失确实触 $x+Q_r$ 的步列，故由[两端距离不同的小盒命中 (3)](../drift/relay.md#不同距离两端的乘积)，在自由穷竭上极限有
$$
       G(p,w)-\mathbb E G_q(p,w)
            \lesssim g_R\frac rl\frac Rl
                                 \sqrt{X_l/X_R}
            \lesssim g_R (r/R)^{1/4}.
$$
末式由联合纪录的 $X_l/X_R\lesssim(l/R)^{1+\alpha}$。又
$|G(a,w)-G(a',w)|\lesssim(r/R)g_R$，由[相对梯度](../../large-charge/relativegradient.md)及固定倍率比较。对左侧行列式用 $H^q\lesssim g_R b_R$，把两枚普通核一起换成 $G(a,w)\gtrsim g_R$，求平均后即可除回。由[步列紧性](../drift/image.md#不损失的方向)送穷竭，得 (4)。

## 全格平移

只需 $m$ 足够大。从 $\mathcal S$ 中保留较小的一半，写成 $\mathcal S'$。取小固定 $\epsilon>0$ 和 $r=\lfloor R e^{-\epsilon m}\rfloor$，则 $\max\mathcal S'\le r/10$，且 $r$ 充分大。令
$$
      v=\sum_{s\in\mathcal S'}\mathbf1_{x+Q_s}/\Gamma_s .
$$
对任意 $d\in Q_r$，两次用 (4) 得
$$
       J(a,b;v)
        \le J(a+d,b+d;v)+ C g_R b_R e^{-\epsilon\gamma m}.
$$
将右侧整张图平移 $-d$，再对 $d$ 平均。原标记变成 $i=x-d$，各级计时盒变成 $i+Q_s$。每个这样的盒都含一座预定二进网中边长 $s$ 且含 $i$ 的格块。

具体说明[联合纪录下尾 (1)](joint.md#结论)中母格的取法。可取边长 $s_0=2^{-K}R$，$K$ 固定充分大，使覆盖 $x+Q_r$ 的母格都离两端至少 $100D s_0$。该文母格半径可缩小固定二进倍，所有常数可依赖这个倍数。事实上 $g_{s_0},b_{s_0}$ 与 $g_R,b_R$ 各可比，$s_0$ 仍二荷合格。母级不运行随机锥，其后第一枚中间纪录 $r_1$ 可用 $\log_2R$ 结尾的后缀计数，去掉末尾 $K$ 枚固定指标并增大间隔参数即可。第一处串接只用母尺度的固定倍率比较。其后各级原样要求在 $2^{\mathcal D}$。

以 $f=\delta_a+\delta_b$ 放大桥积分。对 $i$ 求和时放到各母格全体，必要时去掉顶部或底部固定多级。按该文末段对任意给定指标集的上界，所得至多 $C R^3 g_R b_R e^{-c_1 m}$。故除回 $|Q_r|$ 后，
$$
      J(a,b;v)\lesssim g_R b_R
                   (e^{-(c_1-3\epsilon)m}+e^{-\epsilon\gamma m}).
$$
取 $\epsilon$ 充分小，补回未选的项即得 (1)。(2) 先用 $T(y)\le1$，指定删除至多 $u m$ 个位置，在剩余各层有 $T(x+Q_s)<u\Gamma_s$，故 (1) 及指数 Markov 给 $C g_R b_R e^{-cm/2}$，取 $u$ 充分小即可。对删除位置作并界，熵可再压至 $cm/4$。所得仍带 $T_x$ 标记。给定步列，凡访问 $x$ 者，$T_x$ 条件平均至少为统一正常数，由[单点实际命中](path.md#一个独立探针的命中与范围)。由于 (2) 中事件仅看步列，去掉标记即证。

## 在前缀上移动两端

同一估计还给两臂同时首达以前的总变差连续性。将 $\int T_x\,d\mu_{ab}$ 在时间标记处切开，两臂都从 $x$ 走，分别到 $a,b$。以 $\Pi^r_{ab}$ 记录两臂各自首次到达距 $x$ 为 $r$ 的位置以前的步列及实际时间，含出口位置，不含出口当次停留。这里只保留**不区分两个终端标签**的记录，可在开始前对两臂次序作一次公平随机置换。测度质量仍为 $H_{ab}(x)/2$。则两端各移动至多 $r$ 时
$$
       \|\Pi^r_{ab}-\Pi^r_{a'b'}\|_{\rm TV}
                         \lesssim g_R b_R(r/R)^\gamma
                           \qquad (1\le r<c_0R/4).                 \tag{5}
$$

只须换 $a$。按[两根共同活动腿 (2)](../amplitude/anchor.md#两臂首段的换端)写 $2\Pi^r_{ab}$ 的密度为
$C_q(z+z'-a-b)d\alpha$，$z,z'$ 是两个出口，$q$ 是读完两份前缀后的余图。以 $w=x+\lfloor\sqrt{rR}\rfloor e_1$ 为辅助点，先取 $r/R$ 充分小。和该文 (3) 的证明一样，在远腿换位中把 $2x$ 换为 $z+z'$，误差为
$$
          C_q(z+z'+w-a-a'-b)+C_q(z+z'-a-a')G_q(w,b).
$$
先放大 $G_q(w,b)\le G_\infty(w,b)$，将其余各项的前缀积回，即得 (3) 中未改图的两项，合计至多 $C g_R^2 b_R(r/R)^\gamma$。对 $p=a,a'$，由于削弱只在 $x+Q_r$，在每份前缀上保留避开该盒的所有步列给出
$$
             G_q(p,w)=G(a,w)+O(g_R(r/R)^{1/4}),
$$
由 (4) 证明中的同一个命中上界。把左侧两项的普通二点都换成 $G(a,w)$，用前缀总质量上界 $C g_R b_R$ 并除回，得 (5)。当 $r/R$ 有固定正下界时直接用总质量。该证明没有要求在任何一条臂上知道它会到达哪一枚真实终端。
