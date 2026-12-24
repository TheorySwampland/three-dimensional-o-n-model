# 沿一条真实桥的磁窗总变差交给同根三荷

**研究推导，待复核。** 设 $N=3,4$。先在有界度有限铁磁图上工作，所有正耦合均介于固定的两个正常数之间，原自旋取单位球面均匀先验。置 $z=s^1+\mathrm i s^2$，$V_q(f,g)=\langle z_f\bar z_g\rangle_q$，自旋含平方半径表 $q$。略去下标时表示原图。所有窗非负。

## 有限图

按[普通桥的真实时间](../traceaxis/active.md#普通链的绝对时间)，在未归一桥测度 $\mu_{wv}$ 上读全部真实前缀。$\zeta$ 为总时间，$I_t$ 为当前位置，$q_t$ 为此前已用实际时间逐点从一扣去后的表。令
$$
      M_f(t)=\sqrt{V_{q_t}(f,f)},\qquad
      H_i(w,v)=\langle z_i^2\bar z_w\bar z_v\rangle .
$$
对任意顶点集 $D$，有
$$
 \boxed{\quad
   \int d\mu_{wv}\int_0^\zeta
        \mathbf1_{\{I_t\in D\}}|M_f'(t)|\,dt
   \lesssim\sum_{i\in D}\left[
       f_i H_i(w,v)+\langle z_i^3\bar z_w\bar z_v\bar z_f\rangle
                        \right].
           \quad}                                                   \tag{1}
$$
这里不限制桥是否经过磁窗，也不用假定 $M_f$ 逐路径单调。$D$ 取全图时左边是整条桥上的总变差积分。固定步列的每次停留内 $q_t$ 连续线性变化，转步时 $q_t$ 不变。几乎处处整条桥后的各点余量仍严格正，$f$ 非零时 $M_f$ 在各段光滑。

### 径向导数

取任一当前表 $0<q\le1$，简写 $\sigma=V_q(f,f)$，$H^q_f(i,j)=\langle z_i z_j\bar z_f^2\rangle_q$。则
$$
        |\partial_{q_i}\sigma|
              \lesssim f_i V_q(i,f)/q_i+ H^q_f(i,i)/q_i^2 .         \tag{2}
$$
取 $X=\sqrt2s^1$，$Y=\sqrt2s^2$。对邻点 $j$，定义
$$
          C_\parallel=\operatorname{Cov}_q(X_f^2,X_iX_j),\qquad
          C_\perp=\operatorname{Cov}_q(X_f^2,Y_iY_j).
$$
按[两块的振幅格条件及条件角图比较](../../os/vector/cluster.md#振幅单调差与正链权)，$C_\parallel\ge0$，$C_\perp\le0$。对前者把同一轴放在一块，用条件角度 Ginibre 或 Griffiths 和振幅 FKG。对后者将两轴分在不同块，振幅单调性相反。两块各至多二维。由转动不变性
$$
     C_\parallel-C_\perp
             =H^q_f(i,j)=2\langle X_iY_j X_f Y_f\rangle_q .
$$
故点积和 $X_f^2$ 的协方差的模至多 $C H^q_f(i,j)$。这里没有判定点积协方差本身的符号。

另有 $H^q_f(i,j)\lesssim q_i^{-1} H^q_f(i,i)$。确实按[一枚实标签的移动](../twoplane/current.md#移动单个实标签)将 $Y_j$ 移到 $i$。给定各分量的绝对值，设 $a_x=|s_x^2|$。新标签的第二轴符号矩至少是旧标签符号矩乘 $\tanh(J_{ij}a_i a_j)\gtrsim a_i a_j$。再把显式振幅 $a_j$ 换成 $a_i$，合得 $c a_i^2$。在旧标签的非负实色展开下，给定所有边数时，$a_i^2$ 的平均至少为 $q_i/(N+d_i)$，$d_i$ 是点 $i$ 的总次数，含固定标签。$d_i$ 有统一一阶矩，因为条件于绝对值及边副本数奇偶后，各边数为有界参数的 Poisson 数条件于奇偶。对 $f$ 的格点位置先固定再求和。因此移动至多损失 $C/q_i$。对 $\sigma$ 求导，显式端腿给 $f_i V_q(i,f)/q_i$，所有邻边的项为刚才的点积协方差乘 $J_{ij}/(2q_i)$，故得 (2)。

### 先消去一根活动腿

固定 $i$，在真实时间 $t$ 切开，前段是 $w\to i$，后段在当前图上质量 $V_q(i,v)$。由 (2) 和 Cauchy，显式端腿项在乘后段质量以前至多为 $C f_i/\sqrt{q_i}$。另一项在乘后段质量以后，用[根式交换](../reconnect/exchange.md#结论)得
$$
 \begin{aligned}
      \frac{V_q(i,v) H^q_f(i,i)}{q_i^2\sqrt{\sigma}}
       &\le \frac{4 V_q(i,f)\langle z_i^2\bar z_v\bar z_f\rangle_q}
                          {q_i^2\sqrt{\sigma}}\\
       &\lesssim q_i^{-3/2}\langle z_i^2\bar z_v\bar z_f\rangle_q .
 \end{aligned}                                                       \tag{3}
$$
这里两表先抽出一枚共同的 $z_i$，第一表的 $\bar z_v$ 可与第二表的两枚 $\bar z_f$ 交换。末步只用 $V_q(i,i)\le q_i$。因此 (1) 左边的第 $i$ 项至多
$$
       C\int d\mu_{wi}\left[
          f_i q_i^{-1/2} V_q(i,v)
               +q_i^{-3/2}\langle z_i^2\bar z_v\bar z_f\rangle_q
                         \right] .                                 \tag{4}
$$
此处 $q$ 是整条 $w\to i$ 读完后的表。正是除以 $\sqrt\sigma$ 使得 (3) 不用再对当前图中两种响应的乘积作估计。

### 逆余量

在 (4) 第一项上继续接一条桥，第二项继续接两条。若无逆幂，均为 (1) 对应的同根矩乘固定常数，因为共两条或三条同根普通桥。为保留逆幂，给两条或三条桥各取不同实色，根处各有一枚同色腿，另一端亦然，实色均含 $\sqrt2$。每个颜色的两端只能互连。这样同一固定配对中的总次数 $d_i$ 有任意固定阶的一致矩，仍用上述奇偶条件的 Poisson 比较。对积分端点可逐点使用。

给定边数与配对，设在 $i$ 有 $d_i/2$ 个接合，第一条桥用了其中 $k_i$ 个。由[单纯形份额](../../large-charge/heisenbergmark.md#球面配对与份额)，
$$
        q_i=1-T_i^{(1)}
               \ \sim\ {\rm Beta}(N/2+d_i/2-k_i,k_i).
$$
确实各接合的时间份额参数为一，另有参数 $N/2$ 的剩余份额。第一项还有至少一条桥、第二项还有至少两条桥在 $i$ 各用一个接合。因此上式的第一参数分别至少为 $N/2+1,N/2+2$。两处所需的逆幂条件均值均至多 $C_N(1+d_i)^2$，例如均可放大到逆二次矩。平均掉次数即得 (1)。

## 三维端点的应用

现在取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。$R$ 是[宽二荷纪录](../twoplane/regular.md#结论)，$m_R=R^3 b_R$，$g_R=V(0,R e_1)$。两枚外窗 $w,v$ 支在固定倍数 $R$ 的盒内，间距至少 $cR$，高度至多 $C/(R^3\sqrt{g_R})$。假设在包含两窗的一个充分大固定倍数盒中
$$
       V(i,w)\asymp V(i,v)\asymp\sqrt{g_R},\qquad V(w,v)\asymp1 .
$$
例如在 W 下，取固定非负非零光滑外窗，由[分离的磁核](../tensor/apply.md#结论)及[纪录的普通增长](../twoplane/regular.md#结论)即得。内窗 $f$ 为任一非负窗，支在同样的固定倍数 $R$ 盒，令 $F=\sum f_i$。假设
$$
                     p=\limsup_{j\to\infty}
                            j^{-1}\log_2 m_{2^j}<2 .
$$
对任意固定小 $\delta>0$ 有
$$
     \boxed{\qquad
       \mathbb E_{wv}\,
            \operatorname{TV}_{[0,\zeta]}\sqrt{V_{q_t}(f,f)}
                     \lesssim_\delta F R^{2p-3+\delta}.
              \qquad}                                              \tag{5}
$$
这里 $\operatorname{TV}$ 表沿时间的总变差，$\mathbb E_{wv}$ 用普通桥的概率律。在周期逼近上先将变差截到固定空间盒，再送热力学极限，最后放开空间盒。对整桥的概率结论，也可用[六面出盒](../twoplane/cut.md#总代价)略去截断失败的路径。

### 固定倍数盒内

令 $B(l)=\max_{1\le a\le l}(a/l)^\rho b_a$ 为宽纪录包络，$3/2<\rho<3$。对 $i$ 在充分大固定倍数盒中，总有一枚外窗离 $i$ 至少 $cR/3$，不妨为 $w$。由[一近一远的三点 (3)](../twoplane/regular.md#结论)，
$$
       H_i(w,v)\lesssim b_R,\qquad
       H_i(w,f)\lesssim \sqrt{g_R}
                      \sum_j f_j B(1\vee|j-i|_\infty).
$$
第一式将同一界用于 $v$，再用 $\sum_{|y|\le C R} B(1\vee|y|_\infty)\lesssim R^3 b_R$，因为 $\rho<3$。缩放后的同号源逐次 Rayleigh 比较给
$$
    \langle z_i^3\bar z_w\bar z_v\bar z_f\rangle
              \le \tfrac32\,\frac{H_i(w,v)H_i(w,f)}{V(i,w)} .
$$
确实在 $\langle e^{z_i+\bar z_a}\rangle$ 中对非负反源先沿 $w$ 微分，再对 $v,f$ 用[固定同号背景下的稳定性](../reconnect/pin.md#钉点后的同号源)，最后令 $a=0$。于是 (1) 的右侧在盒内至多 $C F(b_R+R^3 b_R^2)$。由 $p\ge1$ 和 $b_R\le C_\delta R^{p-3+\delta/2}$ 即足够。

### 盒外

在 $|i|_\infty\asymp D$、$D\ge C_1 R$ 的二进壳，取使 $i$ 和内盒各有 $cD$ 间隙的坐标镜面，令 $l$ 为不超过 $cD$ 的最大偶数。在离 $i$ 一侧镜射的三荷范数至多 $C b_l^2/\sqrt{g_l}$。确实[同根次数的对数凹性](quartic.md#在剩余背景上移动次数)在无背景时给
$$
   \langle z_i^3\bar z_{\theta i}^3\rangle
                 \lesssim b_{|i-\theta i|}^4/g_{|i-\theta i|}.
$$
可先在距 $i$ 为 $l/2$ 的面上估计，再传到所取镜面。另一侧三枚普通腿同号，反射平方中只许跨面配对，按[逐对抽取](../reconnect/exchange.md#结论)其范数至多 $C F g_l^{3/2}/g_R$。故盒外和至多
$$
      C F\sum_{D\ge C_1 R} D^3 b_l^2 g_l/g_R
         \lesssim_\delta F R\sum_{D\ge C_1 R}D^{2p-4+\delta}
         \lesssim_\delta F R^{2p-3+\delta}
$$
用[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)及 $2p-4+\delta<0$。取 $C_1$ 足够大以确保 $l\ge R$。这就证明 (5)。

特别是 $p<3/2$ 时，存在 $\epsilon>0$ 使 $F\le R^\epsilon$ 的磁窗全程总变差依概率趋零，允许真实路径从多侧绕行及进入窗内。此处对每一枚窗有一致上界，未对所有窗的上确界作估计。典型的 $s$ 级方差一磁窗有 $F\lesssim 1/\sqrt{g_s}$，故例如 $s\le R^{\epsilon'}$、$\epsilon'>0$ 充分小的窗可用。对 $p\ge3/2$，(5) 本身不再给小量。
