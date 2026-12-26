# 两个相隔窄团组成的中性词

**研究推导，待复核。** 仍在三维最近邻自由 XY 的 $\beta_\chi$。先只用[普通超一次增长](history.md)及其推论 $B(l)\asymp b_l$。平面 $\theta$ 取坐标整面或面对角整面，$N_\theta(P)=C(P-\theta P)$ 是反射范数平方。令 $P=x+x', Q=y+y'$ 各为一对正标签。设两团中心间距、各团中心到面的距离均在 $[cR,CR]$，两团在同一侧，且直径 $p,q'$ 不超过 $c_0 R$。$c_0$ 足够小，依赖 $c,C$，各直径最小取一。写
$$
                 n_p(R)=b_R^2/d_p^2,\qquad d_p=b_p/a_p .
$$

## 反号上界

有
$$
                 \boxed{\quad N_\theta(P-Q)
                         \lesssim n_p(R)n_{q'}(R).\quad}           \tag{1}
$$
这是[定荷反射范数](../../embedding/association/harmonic-pair.md#反号的归纳)在一处真二荷裂成两枚近腿时的版本，必须在尺度比较中保留各团自己的宽度。

单团上界 $N_\theta(P)\lesssim n_p(R)$ 由[双端裂腿 (3)](history.md#结论)得到。先证
$$
                      N_\theta(P-y)\lesssim n_p(R)a_R .
$$
用[六点交换](gram.md#一个带相对误差的两团分解)于 $P-\theta P-y+\theta y$，另一份表取 $x-\theta x$。反射对的普通二点在此文的几何均与 $a_R$ 可比。两项代价分别至多 $C n_p(R)a_R^2$ 及 $C (a_R b_R/d_p)^2$，除去 $G_{x,\theta x}$ 即得。这里第一项的普通四点用 Wick 上界，第二项中的每份都有两枚近腿，用单端上界。这一结论也适用于任意下述固定倍率分离的其它位置和反射面。

在背景 $x-y-\theta(x-y)$ 上加两对普通端，用[背景配对 (4)](../../embedding/association/harmonic-chart.md#背景下的配对)及反射对称，得
$$
 \begin{split}
    N_\theta(P-Q) N_\theta(x-y)&\le
              N_\theta(P-y) N_\theta(x-Q)+J_0^2,\\
    J_0&=C(P-Q-\theta(x-y)),\qquad
             J_0^2\le N_\theta(P-Q)N_\theta(x-y).
 \end{split}
$$
$N_\theta(x-y)\asymp a_R^2$，上界由 Wick，下界由[反号乘积 (1)](../../embedding/association/harmonic-fold.md#结论)。若 (1) 失效，可沿一列使比值趋于无穷，故 $J_0$ 除以两个反射范数趋于一。

现在按[切向移动 (5)–(7)](../../embedding/association/harmonic-pair.md#反号的归纳)，取有限组中的整切向 $d$，将 $\theta x,\theta y$ 同移 $s d$，$LR\le s\le (L+1)R$，$L$ 充分大且固定。可用新坐标或面对角整面 $\vartheta$ 将 $x,x'$ 同时与 $y,y',v_s=\theta x+s d,z_s=\theta y+s d$ 分开且各保留固定倍率间隙。具体地取原法向 $u$，取与之不平行的坐标或面对角整数法向 $e$ 使 $e\cdot(x-y)\gtrsim R$，如最大坐标方向平行 $u$，可再加一个适当符号的坐标。取 $d=-|u|_2^2e+(e\cdot u)u$，即使 $e\cdot v_s,e\cdot z_s$ 都落在 $e\cdot y$ 以下。$c_0$ 取小保证两个窄团仍在各自一侧。另有 $v_s,z_s$ 与 $Q$ 间的距离以及两者的互距均与 $R$ 可比。

由反射 Cauchy 与[同号共同背景上界 (2)](../../embedding/association/harmonic-fold.md#结论)，
$$
 \begin{aligned}
 J_s^2&=C(P-Q-v_s+z_s)^2
           \le N_\vartheta(P)N_\vartheta(Q+v_s-z_s)\\
      &\lesssim n_p(R)
        \frac{N_\vartheta(Q-z_s)N_\vartheta(v_s-z_s)}
             {N_\vartheta(-z_s)}
       \lesssim n_p(R)n_{q'}(R)a_R^2 .
 \end{aligned}
$$
故同一归一化下整段的 $J_s$ 趋于零。但只平移第二个向量 $x-y$ 时，归一化内积为固定复带上的一致有界解析函数在 $s/R$ 的读数。确实把该向量先向原镜面推进小固定倍 $R$，其范数仍至多 $C a_R$。补回正传播后用[切向谱锥和解析性](../../embedding/association/harmonic-pair.md#把切向移动传回原点)即可。解析子列极限在整段为零，零点读数却为一，矛盾。证明不需单团反射范数的逐点下界。

## 中性分解

以下假设磁场有非零全格距极限，仍记 $G(x,y)=|x-y|^{-q}$，使用[单端首项](asymptotic.md)的 $\alpha,D_2=q+\alpha$。点名作正标签，$C$ 在连续场表示对应的分离磁矩，$F(P,Q)=C(P-Q)$。在原点附近放直径 $p$ 的 $P$ 与直径至多 $c_0 s$ 的 $U$，两中心间距约为 $s$，$p\le c_0 s$。在固定宏观位置放另两团 $Q,T$，各有两枚正标签，宽度 $l,r$ 可任意小。宏观两中心相隔固定正距，可用一张坐标平面把两者与原点隔开并各留固定间隙。则
$$
 \boxed{\quad
  |C(P-U+Q-T)-F(P,U)F(Q,T)|
       \lesssim s^{1/2} p^\alpha s^{-2q-\alpha}(l r)^\alpha .
        \quad}                                                      \tag{2}
$$

事实上由 (1) 和[固定倍率幂次比较](exponent.md#一个固定倍率序列决定真二荷指数)，$P-U$ 在离原点约为 $s$、支撑外留固定比例间隙的六个坐标面上的反射范数至多 $C p^\alpha s^{-2q-\alpha}$，$Q-T$ 在分离面上的范数至多 $C(lr)^\alpha$。作中心化只会降低范数。第一份移到宏观间隙时按[由反射范数控制预测 (1)](../../continuity/prediction.md#结论)多取 $s^{1/2}$，再作反射 Cauchy 即得。复词按实部、虚部分开，反射范数平方为两者之和。这里的预测估计在原格先用，再取各固定几何的场极限。两团 $Q,T$ 若也相距小量 $t$，在另一个宏观端，宽度 $l,r\le c_0 t$，则两侧都用该估计，得到
$$
    |C(P-U+Q-T)-F(P,U)F(Q,T)|
       \lesssim (st)^{1/2}
                p^\alpha s^{-2q-\alpha}(lr)^\alpha t^{-2D_2}.
                                                                    \tag{3}
$$

## 第三个宏观位置的测试代价

设三中心 $x,z,y$ 两两分开，另一坐标面可将 $y$ 和 $x,z$ 分开，且都留固定间隙。$P,Q$ 分别在 $x,z$，各宽 $p,l$。$T_w=w+rB$，$B$ 是固定的两枚不同位置，$w$ 在 $y$ 的小邻域中，$r$ 充分小。使用[中介向量 (1)](gram.md#有限图内积)，$f$ 是支于此邻域的有界概率密度。则
$$
  \boxed{\qquad
     \left\|r^{-2\alpha}\int f(w)v_{T_w}\,dw\right\|^2
                                  \lesssim_f (pl)^\alpha .
       \qquad}                                                       \tag{4}
$$
内积按十二腿的总磁单位取极限。

写 $T_w=a+b,T_{w'}=c+d$，$h=|w-w'|$。在隔离 $y$ 的镜面上，沿三条相接的边用[同号共同背景上界](../../embedding/association/harmonic-fold.md#结论)，
$$
 N(a+b+c+d)\lesssim
      \frac{N(a+b)N(b+c)N(c+d)}{N(b)N(c)}
                 \lesssim r^{4\alpha}(h+r)^{2\alpha}.
$$
第一步取共同背景 $c$ 分开 $a+b,d$，第二步取共同背景 $b$ 分开 $a,c$。又 $N(P+Q)\lesssim N(P)N(Q)\lesssim(pl)^{2\alpha}$。故
$$
          C(P+Q-T_w-T_{w'})\lesssim
                     (pl)^\alpha r^{2\alpha}(h+r)^\alpha .
$$
内积中另一因子是 $F(T_w,T_{w'})$。于 $h\ge C_B r$，它至多为 $C r^{2\alpha} h^{-2D_2}$，由[两端宽度界](../exact.md#连续场的两个独立碰撞参数)的逐点上界及缩放。此区间在 (4) 左边只需积 $h^{-2D_2+\alpha}$，即使 $D_2=3/2$ 也有限。于 $h<C_B r$，用普通 Wick，两个异号二点的乘积在 $w'$ 上的积分至多 $C r^{3-2q}$，因为 $q<3/2$。合计给 (4) 的右边另乘 $r^{3-2q-\alpha}$，指数至少为 $\alpha$。每个固定 $r$ 的中心积分可先在格上作，$q<3/2$ 和二点正规变化给格点两条边的一致可积性，另一因子中没有这两中心间的异号收缩。故 (4) 确是同一组 Gram 矩阵中的范数。
