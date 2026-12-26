# 普通桥首次到达前已有二荷单位的时间

**研究推导，待复核。** 三维最近邻零场临界自由 XY，假设[非零全格距磁极限](../normalization.md)。沿用[首次离开](early.md)的 $G,g_r,b_r,q,D_2,\Gamma_r=r^3 b_r$。从 $a$ 到 $b$ 的单份普通桥只除真空配分，记为 $\mu_{ab}$，总质量为 $G(a,b)$。取 $1\le R\le |a-b|_\infty$，$\sigma_R$ 是第一次到达距 $a$ 为 $R$ 的点。$T_i^<$ 为此前在 $i$ 的实际时间，$T_i^>$ 为此后在 $i$ 的实际时间。以下不计首达点的当次停留。

## 首达前的时间和回头的代价

存在 $C,c>0$ 使
$$
  \boxed{\qquad
   \mu_{ab}\left\{\sum_i T_i^<\le u\Gamma_R\right\}
                \le C u^c G(a,b)
                   \qquad (1/\Gamma_R\le u\le1).
  \qquad}                                                          \tag{1}
$$
用首次到达以前的不同点数或步数则 $0<u\le1$ 都成立。加任意非负纵场后，左端可用相应单份实色横向路的未归一质量，右端不变。

关键是对 $l=1\vee|i-a|_\infty\le R/100$ 有
$$
   \boxed{\qquad
     \int T_i^>\,d\mu_{ab}\le C G(a,b)\sqrt{b_l b_R}.
   \qquad}                                                         \tag{2}
$$
这比[单独读前段](early.md#一处晚到时间切口)的 $C G(a,b)b_R/d_l$ 多保留了另一臂的削弱。在 $l/R$ 小时，(2) 相对一访上界 $C G(a,b)b_l$ 有严格幂降。

## 只把一条臂读到小盒外

在晚到时间处切开并反读前段。按[同一份表中切开时间](../drift/triangle.md#两处时间切口)，得到两条按指定配偶从 $i$ 到 $a,b$ 的普通桥，第一条曾到达距 $a$ 为 $R$ 的点。两条路共享一张图。切口把同次停留拆成两份，Jacobian 为一。下文所有距离均用最大范数。

若 $l\ge 8$，沿第一条路从 $i$ 读到第一次触及 $i+\partial Q_{\lfloor l/4\rfloor}$，出口记为 $z$，尚未读 $z$ 的当次标记。按[普通桥前缀](../axis/erase.md#精确的步权)以 $d\alpha$ 记这部分的传递权，$p$ 为余振幅，$p_z=1$。若 $l<8$ 则不读前缀，取 $z=i$，$p\equiv1$。用 $C_p$ 记余图荷矩，边强 $p_xp_y\beta_\chi$，**每一枚外腿也带相应振幅**，记 $G_p(u,v)=C_p(u-v)$，即使两标签同址也保留两枚振幅。以 $\mu^p_{uv}$ 记该图的普通桥，质量为 $G_p(u,v)$。

对在小盒外的两个终点 $w,b$ 有
$$
 \begin{aligned}
      \int C_p(z+i-w-b)\,d\alpha &=H_{wb}(i)=C(2i-w-b),\\
      \int G_p(z,i)\,d\alpha &\le C b_l .
 \end{aligned}                                                       \tag{3}
$$
首行对从 $i$ 出发的两枚正标签固定其中之一，按实际配对读取其前缀。这一枚的终点只能是 $w,b$ 之一，故必完成前缀。配对次序中每个已读步骤仅改变余振幅，所有未读腿的因子都放在右续表中。因此余表是保留两种终点指派的整个四点矩。第二行把同一前缀接回 $i$，正是普通根闭迹到达所取小盒面的质量。用[同点反射上界](../../embedding/association/probe-mirror.md#混合界)按六个面相加即可。$l<8$ 时两式直接成立。

先读 $z\to a$ 的整条续路，随后一条路的质量至多为 $G_p(i,b)$。因前缀不可能已经走到距 $a$ 为 $R$ 的点，所求量至多
$$
    \int \mu^p_{za}\{\gamma\not\subset i+Q_{\lfloor R/2\rfloor-1}\}
                                           G_p(i,b)\,d\alpha .        \tag{4}
$$
先读的是有指定配偶的项，放大余图二点时仅用 Ginibre。

## 保留小盒削弱的镜像

令 $D=|b-i|\asymp |b-a|$。在[推远镜面](reach.md#反射后只看没走到镜像的路径)的证明中，对称触面比较后仅恢复镜像一侧的削弱，保留 $i$ 邻域的原有 $p$。于是，取 $r_0=\lfloor R/2\rfloor$，$r_{k+1}=\lceil3r_k/2\rceil$，(4) 中的第一因子至多
$$
          \sum_{r\in\{r_k\}}\sum_{\nu} G_p(z,w_{r,\nu}).              \tag{5}
$$
方向 $\nu$ 取六个带号坐标方向，$w=w_{r,\nu}$ 为把 $a$ 关于相应过格点面反射所得，可使
$$
                        |w-i|\asymp r,\qquad |w-b|\gtrsim r\vee D.
$$
具体地，镜面在 $\nu$ 方向距 $i$ 可取 $\lfloor 4r/5\rfloor$ 或 $\lfloor19r/20\rfloor$。两种选择都将小盒的全部削弱反射到下一试验层以外，两种 $w$ 相距 $\gtrsim r$，取距 $b$ 较远的一种即可。有界小尺度可直接用一访。对称图触面上界给出的核本来同时保留 $p$ 和其镜像，恢复后者即得 (5)。

## 前缀上的两个平方

固定 (5) 的一项。设
$$
                    B=\int G_p(z,w)G_p(i,b)\,d\alpha.
$$
由[双份 Ginibre](../../infrared/charged.md#证明)的 $C(P+Q)C(P-Q)\ge C(P)^2C(Q)^2$，取 $P=z-w,Q=i-b$。外腿振幅两侧恰相等。因此
$$
        B^2\le
         \int C_p(z+i-w-b)\,d\alpha
           \int C_p(z+b-w-i)\,d\alpha .
$$
首积分用 (3)。后一个四点用普通 Wick 至多为 $G_p(z,w)G_p(i,b)+G_p(z,i)G_p(w,b)$，对第二项先用 $G_p(w,b)\le G(w,b)$ 再用 (3)。故
$$
  B^2\le H_{wb}(i)[B+C b_l G(w,b)] .
$$
由[任意一枚远腿](../../large-charge/onefar.md#结论)，
$$
    H_{wb}(i)\le C b_{r\wedge D}g_{r\vee D},\qquad
    G(w,b)\le C g_{r\vee D} .
$$
解二次不等式并用 $b_{r\wedge D}\le C b_l$ 得
$$
                        B\le C \sqrt{b_l b_{r\wedge D}}\,g_{r\vee D}.
                                                                    \tag{6}
$$
按 $r\le D$ 和 $r>D$ 分别几何求和即证 (2)。

固定各半径时上述计算可在全格进行。确实切开固定条数桥的共同时间密度与自由极限相容，见[两处时间切口](../drift/triangle.md#两处时间切口)。前缀只在固定小盒，按步列分解时每条使用有限处的配分比。截断长度再放开时，在有源流下盒内全部副本数有一致矩界，故不会丢掉前缀。镜像比较可以对每份所得 $p$ 使用，不必选择依赖前缀的穷竭。

## 转回首达

对 $1\le s\le R/100$，二进分壳求和 (2)，由正规变化有
$$
      \int\sum_{i\in a+Q_s}T_i^>\,d\mu_{ab}
                \le C G(a,b)\Gamma_s\sqrt{b_R/b_s}.
$$
取任意 $\nu>3-D_2$，固定小的 $\lambda>0$ 使 $\lambda\nu<1/2$。令 $s=\lfloor R u^\lambda/200\rfloor$。因 $u\ge1/\Gamma_R$，当 $R$ 充分大时 $s\to\infty$，且
$$
   v=u\Gamma_R/\Gamma_s\le C u^{1-\lambda\nu},\qquad
   \sqrt{b_R/b_s}\le C u^{c_1}
$$
对某个 $c_1>0$ 成立。取 $0<\eta<\min(1-\lambda\nu,c_1)$。当 $u$ 足够小时，$v\le u^\eta/2$。若首达前时间至多 $u\Gamma_R$，则小盒内的全部时间至多 $u^\eta\Gamma_s$，或晚返时间至少为其一半。第一种用[固定两端的占据下尾](../arm/fixed.md)，第二种用上式及 Markov，即得 (1)。纵场的扩展仍由[实色撤场](../arm/vacuum.md#记号与抽路)逐步列成立。

(1) 控制一条未削弱桥的起始部分。对任意内段，在切口以前已有的削弱可能比小盒更大，(3) 的第二行和 (5) 都需要相应补充。
