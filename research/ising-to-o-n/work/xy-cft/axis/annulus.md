# 两条独立普通臂在指定环带中的交点

**研究推导，待复核。** 三维零场临界自由 XY。取[内部标记](marked.md)中具有正下密度的 $\mathcal D\subset\mathcal E$ 和 $R=2^j,\ j\in\mathcal D$。从 $x,y$ 出发取两条独立的普通桥，按真实二点归一。两终点距各自起点均至少 $R$，也可分别取[普通无限臂](../../xy-threshold/arm.md)。令
$$
    1\vee|x-y|\le m\le R,\qquad \delta=m/R .
$$
距离为最大范数。每条只记到距自己起点首次达到 $R$ 前的实际位置。令 $I$ 为两份位置在 $x+Q_R$ 中、$x+Q_m$ **以外**的不同交点数。有固定 $c,\eta>0$ 使
$$
             \boxed{\qquad
                 \Pr\{I\le c\log(R/m)\}\lesssim (m/R)^\eta .
                 \qquad}                                            \tag{1}
$$
同一大 $m$ 可远大于两起点距离。比较[从近端起计的交点](../amplitude/encounter.md)，这里允许此前在内盒有任意多重复相遇，且不假设全格距极限。只在一条真正的普通臂和另一条独立普通臂之间使用。

## 两个互相重叠的前缀

置 $x=0$，先取终点 $u=Re_1,\ v=-Re_1$，且 $\delta$ 足够小。取整数
$$
                10m\le L,\qquad 100 L\le s,\qquad s\ll R .
$$
两条普通桥各读至首次到达**同一张** $\partial Q_L$。记前缀为 $P,Q$，出口为 $z,w$，前缀传递权各为 $d\alpha,d\beta$。
各自独立扣除已用时间，留下点振幅 $p,q$，在两个出口处都等于一。记 $G^p,C^p$ 为余图二点和荷矩，含外腿振幅；$pq$ 表两个点振幅逐点**相乘**。旧路径不限相交，两个传递权之间不加任何配分修正。

有固定 $\eta_0>0$ 使
$$
 \begin{aligned}
     F&=\iint C^{pq}(z+w-u-v)\,d\alpha d\beta
                 \lesssim a_R^2(L/R)^{\eta_0},\\
     A&=\iint\mu^{pq}_{zw}
             \{\text{到达 }\partial Q_s\}\,d\alpha d\beta
                 \lesssim a_s .
 \end{aligned}                                                       \tag{2}
$$
$\mu$ 是只除真空配分的实际普通桥。第一项使两个出口虽由独立传递权给出，仍保留一次同号点裂；第二项需要恢复两头时把它们分到不同小盒。

## 用一个普通背景把两个出口分开

取 $a=\lfloor R(L/R)^{1/4}\rfloor e_2$，$b=Re_3$。逐前缀有
$$
                    G^{pq}(a,b)\gtrsim a_R .
$$
由[单侧换元 (2)](exchange.md#一侧换元)对任意内盒削弱的结论即得，取第三轴作比较轴。在 $z+w-u-v$ 与 $a-b$ 的差方向从 $z$ 出发，[交换](../../large-charge/dipole.md#输入和交换)有三项。对每项只在包含 $z$ 的因子保留 $p$，只在包含 $w$ 的因子保留 $q$，由 Ginibre，
$$
 \begin{aligned}
  a_R C^{pq}(z+w-u-v)\lesssim{}&
        G^p(z,b)C^q(a+w-u-v)\\
     &+G^q(w,v)C^p(z+a-u-b)
       +G^q(w,u)C^p(z+a-v-b).
 \end{aligned}
$$
各自积回相应前缀，$z$ 恢复为 $0$，$w$ 恢复为 $y$，用[两根活动腿](../amplitude/shadow.md#两根活动腿)。每个带前缀的四点在恢复前缀时只从对应的一枚正腿走，两个负终点都在盒外。于是
$$
    a_R F\lesssim
      G(0,b)C(a+y-u-v)+G(y,v)C(0+a-u-b)+G(y,u)C(0+a-v-b).
$$
三项均有距离至多 $2|a|$ 的同号正腿和距离在 $R$ 的固定倍数上的两枚负腿。用[全部过去的同号点裂](scale.md)即得 (2) 首式。

## 将一个出口反射到另一端

取带号格轴 $\xi$ 和整数 $t\ge s$，镜面为 $\xi\cdot r=\lfloor7t/8\rfloor$，反射记为 $\vartheta$。把 $pq$ 的全部削弱对称加到远侧，按[推远镜面](../amplitude/reach.md#反射后只看没走到镜像的路径)，
$$
 \begin{aligned}
 &\mu^{pq}_{zw}
      \{t\le\max_{\gamma}\xi\cdot r<\lceil3t/2\rceil\}\\
 &\qquad\le G^{pq\cdot\vartheta(pq)}(z,\vartheta w)
               \le G^{p\cdot\vartheta q}(z,\vartheta w).
 \end{aligned}
$$
确实所计的步列碰到镜面，不遇新加削弱，权只增不减；最后放开近侧的 $q$ 及远侧的 $\vartheta p$。现在 $P$ 与 $\vartheta Q$ 已分居两个互离的盒。按[同时切开 (2)](both.md#两次切开)的真空比下界，
$$
   \iint G^{p\cdot\vartheta q}(z,\vartheta w)d\alpha d\beta
        \le G(0,\vartheta y)\lesssim a_t .
$$
可直接将 $P,\vartheta Q$ 看作 $0\to\vartheta y$ 在两个盒的首段，第二段反读。对 $t=s,\lceil3s/2\rceil,\ldots$ 用 $a_t\lesssim(s/t)a_s$ 求和，再合并六个方向，得 (2) 次式。

## 仅在读到两个内出口之后施加共同削弱

固定 $P,Q$ 后，先在 $pq$ 图上从 $z$ 读到首次达 $\partial Q_s$，记新出口为 $z'$，传递权为 $d\omega$，这段另留下的相对振幅为 $j$。令
$$
      B=\iiint G^{pqj}(z',u)G^{pqj}(w,v)
                                     d\omega d\alpha d\beta .
$$
由[两个平方](../amplitude/shadow.md#两根活动腿)，
$$
              B^2\le F[B+G(u,v)A].
$$
双份 Ginibre 后直接对三种传递权共同用 Cauchy；含 $z',w$ 同号的项恢复中段得到 $F$，异号的 Wick 直连项恢复成 $B$，另一个配对中 $u,v$ 的二点放大到原格，$z',w$ 接回时普通桥必已到过 $\partial Q_s$。
即使 $w=z$ 也按标号计算，根闭迹作为普通桥。固定几何下以上可先在每份确定削弱图上用无限格前缀公式，对固定步列只涉有限处改动。对非负四点积分所用上界也可先在有限自由盒计算再用 Fatou，余下真桥与后续收敛如[两处时间切口](../drift/triangle.md#两处时间切口)。

由 (2) 和[普通历史](cell.md)，得到
$$
        \frac{B}{G(0,u)G(y,v)}
                 \lesssim (L/R)^{\eta_0/2} R/s .                    \tag{3}
$$
设独立两条原桥为第一桥与第二桥。记第一桥到达 $\partial Q_L$ 后的部分为 $A_1$，到达 $\partial Q_s$ 前的部分为 $A_0$；第二桥同样以 $\partial Q_L$ 为界，后段 $D_1$，前段 $D_0$。后段从对应到达当次开始，前段不计该次。$A_0$ 和 $A_1$ 有重叠。对任一段 $H$，记 $N_i(H)$ 为其中的到达次数，$p_i(H)$ 为该段的相对剩余振幅。则 (3) 的左边至少为原桥乘积概率下的
$$
     \mathbb E \prod_i
         p_i(D_0)^{2N_i(A_1)} p_i(A_0)^{2N_i(D_1)} .                \tag{4}
$$
为证 (4)，给定 $P,Q$，原来的第一桥余段是在 $p$ 图上从 $z$ 到 $u$，现在改用 $pq$ 图，整段的标记按每次到达时所剩份额的比例比较。因此固定步列和相对标记时，每次到达多出 $q_i^2$，真空配分比只会增大，见[实际路径密度](../../sector/fold.md#带参数的-simon-判据)。原第二桥余段从 $w$ 到 $v$，由 $q$ 图改至 $pqj$ 图，额外振幅 $pj$ 正是第一桥至 $\partial Q_s$ 前的相对振幅乘积。中段按相对标记读取使 $j$ 不因底图变化而改变。这样恰好得到 (4)，没有对两条旧前缀重叠收费。

只条件于两条完整几何步列。记 $\mathcal J$ 为 (4) 要收费的位置，即 $D_0$ 与 $A_1$ 的共同位置或 $A_0$ 与 $D_1$ 的共同位置。令 $n_i,n_i'$ 为整条两桥各自的访问次数。由[逐点 Beta 积分](../amplitude/shadow.md#两条独立普通桥)，(4) 条件均值至少
$$
          2^{-2\sum_{i\in\mathcal J}(n_i+n_i')} .
$$
确实两份相对标记独立，每份是独立 Beta 变量的递增配分倾斜。将各处前缀乘积改成整桥乘积只会降低 (4)，在 $i$ 处每份再付 $\binom{n_i+n'_i}{n_i}^{-1}$。

## 让收费全部落在指定环带

先给出[固定端迟返 (1)](late.md)的半径余量。存在固定 $\zeta,\chi>0$，对上述两条桥、$1\le H\le R/C$，
$$
   \Pr\{\text{自根首达 }D\text{ 后返回根的 }Q_H\}
       \lesssim (H/R)^\chi
             \qquad\big(D\ge c_*R(H/R)^\zeta,\ D\le\text{端距}\big).
                                                                    \tag{5}
$$
$c_*>0$ 可固定。事实上该文 (2) 中的后段时间估计与 $D$ 无关。在其最后的时钟证明中令 $\gamma$ 仍为该文所选指数，改用 $s_0=\lfloor\min(D/4,c_1R/4)\rfloor$ 定义首段。由 $\mathcal D$ 的过去密度，$r=\lceil R(H/R)^{\gamma/4}\rceil$ 到 $s_0$ 的纪录数至少
$$
        (c_0\gamma/4-\zeta)\log_2(R/H)-C .
$$
故可先取 $\zeta<c_0\gamma/8$，其余步骤照用，得 (5)。

取
$$
      L=\lfloor R\delta^\lambda\rfloor,\quad
      s=\lfloor R\delta^\mu\rfloor,\quad
      k=\lfloor R\delta^\nu\rfloor
$$
其中 $0<\lambda<\min(1,\zeta)/2$，
$0<\mu<\min(\eta_0/4,\zeta/2)\lambda$，
$0<\nu<\mu\min(1,\zeta)/2$。只需 $\delta$ 充分小。由 (5)，除去 $O(\delta^{c_2})$ 概率后同时满足

* 两桥各自首次到达 $\partial Q_L$ 后都不进 $Q_m$；
* 第一桥首次到达 $\partial Q_s$ 后不进 $Q_L$；
* 第二桥首次到达 $\partial Q_k$ 后不进 $Q_s$。

第二桥从 $y$ 起步，应用时将外半径缩至一半、内半径增至两倍即可。令 $I_k$ 为两桥各自首次到达 $\partial Q_k$ 前在 $Q_m$ 外的不同交点数。在上述事件上，$\mathcal J$ 中各点均被 $I_k$ 计入。由 (3)–(4)，有某个 $c_3>0$ 使
$$
      \Pr\left\{\sum_{i\in\mathcal J}(n_i+n_i')
                          \le c_3\log(1/\delta)\right\}
                              \lesssim\delta^{c_3}.
$$
给定其中一桥，将另一桥在首达 $\partial Q_k$ 前、$Q_m$ 外首次遇到该桥同样前缀的至多 $j$ 个不同点选出。由[按首次到达提高振幅 (2)](../amplitude/distinct.md#顺序选点)及交换两桥，
$$
   \Pr\{I_k\le j,\
       \sum_{i\text{ 被 }I_k\text{ 计入}} (n_i+n_i')>c_3\log(1/\delta)\}
                        \le 2 C^j\delta^{c_3/2}.
$$
取 $j=\lfloor c\log(1/\delta)\rfloor$，$c$ 充分小，即得辅助端点的结论。最后由[单臂全变差换端](exchange.md)及[共用有效半径](radius.md)，各自到共同 $\partial Q_k$ 的前缀都可从各自半径 $2k$ 的前缀读取，换成任意两端至多损失 $O((k/R)^{c_4})$，得 (1)。
