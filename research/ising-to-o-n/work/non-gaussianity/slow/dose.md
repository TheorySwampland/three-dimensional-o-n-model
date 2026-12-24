# 整个上方只用一个泊松剂量

**研究推导，待复核。** 取[两个时间标记](two.md)的三维最近邻模型，固定有限 $N\ge3$，用[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态。这里不带那两枚局部标记。若时间的上指数小于二，则在正比例对数长度的中间剂量上，真实切口在**全部较小剂量**中有比平方根更强的保留下界，且可选到二荷宽纪录上。用此前时钟的指数矩母函数陈述这个必要条件，只需一个随机变量。

## 设定和双侧恒等式

$n$ 充分大，$R=2^n$，$m_R=R^3 b_R$，$g_R$ 为普通轴值，$M_R=g_R m_R$。取[原跨盒](two.md#格点实验)的平滑两端，记 $\mu=\mu_{f_R,g_R^+}$，仍以 $D=\mathcal D_R$ 为切口域。把 $D$ 向各方向加厚 $R$ 格得 $D'$，用 $D_0$ 足够大使两外窗离开 $D'$。记
$$
   v_{b,z}(y)=\mathbf1_{D'}(y)
       \big(\mathbf1_{\{y_1>b_1\}}+z\mathbf1_{\{y_1=b_1\}}\big),
         \qquad 0\le z\le1.
$$
用 $I_t$ 表位置，$T^-,T^+$ 是切口两侧的时间表。在 $\{b=I_t\in D\}$ 上用 $d\pi=d\mu\,dt\,dz$，记 $U=T^-(v_{b,z})$。另取 $\pi'$ 用整个 $D'$。设
$$
     A(\lambda)=\int e^{-\lambda U}d\pi,\qquad
     B(\lambda)=\int\exp[-\lambda (T^-+T^+)(v_{b,z})]d\pi'.
$$
所有量先在充分大的有限偶周期图读。对固定 $R$ 一致选取所需的热力学聚点亦可，因 $T_{D'}\le |D'|$。每个 $\lambda>0$ 都有
$$
     \boxed{\qquad
     B(\lambda)=\int\frac{1-e^{-\lambda T_{D'}}}{\lambda}\,d\mu .
           \qquad}                                                  \tag{1}
$$
只需给定整条桥，按高度从大到小排 $D'$ 内的时间。每一高度的总时间乘 $dz$ 恰好填满它在有序表中的长度，重访也如此。分子 $\lambda B$ 是至少看见一次泊松标记的质量。$\lambda A$ 则在相同速率的泊松观察中，计位于内域 $D$ 且此前尚无更高观察值的标记期望数，平高时给每个标记独立均匀的次级序号。确实给定当前标记的次级序号，此前相同高度处能胜过它的标记保留比例是一个均匀 $z$。

若 $n$ 为固定 $\delta>0$ 的纪录，$0<\delta<1$，则
$$
       A(0)\lesssim M_R,\qquad B(0)\lesssim M_R,\qquad
       A(1)\gtrsim R g_R,\qquad \|\mu\|\asymp g_R .                 \tag{2}
$$
上界与总质量用[同一实验的上界](two.md#格点实验)，在 $D'$ 仍成立。首越下界同该证明，在每个首越停留内，此刻以前没有同高或更高位置，只有本次停留已读的部分可能贡献，故 $U\le1$。特别
$$
             \frac{A(1)^2}{A(0)B(1)}
                     \gtrsim R^2/m_R .
$$
同一张图的两条臂若硬按独立性作 Cauchy，会漏掉这个比值可能的增长。

## 对所有较小剂量的保留下界

沿某列 $\delta$ 纪录有 $y_n=\log_2 m_R\le(2-c_*)n$，$0<c_*<1$。下文取 $\delta=c_*/16$，也可更小。若 $\limsup_j y_j/j<2$，这样的 $\delta$ 纪录由[时间包络 (2)](../twoplane/budget.md#包络和磁化率)存在。令 $\epsilon=c_*/16$，$a=1/2-\epsilon$。对所有充分大的 $n$，至少 $c n$ 个互异的 $\delta$ 纪录 $j$，各能选到一个剂量 $\lambda$ 使得
$$
 \boxed{\begin{gathered}
       s=2^j,\qquad 1\le\lambda m_s\le8,\qquad
       \lambda\le 2^{-c n},\qquad
       \lambda m_R\ge 2^{c n},\\
       \frac{A(\lambda')}{A(\lambda)}
           \le (\lambda/\lambda')^a
                 \qquad\text{对全部 }1/m_R\le\lambda'\le\lambda .
      \end{gathered}}                                               \tag{3}
$$
常数 $c>0$ 可以改变。$\lambda$、所选纪录可随图改变。结论还可以要求 $\sqrt{\lambda m_R}\,A(\lambda)/M_R\ge 2^{c n}$。

证明直接考察 $u\in[0,y_n]$ 的函数
$$
      D(u)=a u+\log_2\frac{A(2^u/m_R)}{M_R}.
$$
由 (2)，$D(0)\le C$，$D(y_n)\ge n-(1/2+\epsilon)y_n-C\ge 3c_* n/8-C$。因 $A$ 不增，$D$ 每单位长度向上最多增加 $a$。所以
$$
  \mathcal R=\{u:D(u)=\max_{0\le t\le u}D(t),\
                               D(u)\ge c_*n/8\}
$$
的长度至少 $c_*n/2-O(1)$。例如历史最高值是单调且 $a$-Lipschitz 的函数，只在纪录集增加。去掉两端各 $\delta n$ 的长度仍有充足余量。任一保留的 $u$ 令 $\lambda=2^u/m_R$，纪录性质正给 (3) 第二行和附加要求。

令 $Y_j=\delta j+\max_{0\le i\le j}(y_i-\delta i)$，则 $Y_n=y_n$。把 $y_n-u$ 落在 $(Y_{j-1},Y_j]$。没有 $\delta$ 纪录的这些档总长至多 $\delta n$，而每档至多长三，因为 $b_r$ 不增。首端有界余量可舍去。因此仍有 $c n$ 个不同的纪录档，每个都有 $Y_j=y_j$，给 $0\le\log_2(\lambda m_s)\le3$。这就证明了 (3)。两端的截短也给 $j\gtrsim n,\ n-j\gtrsim n$。

## 条件时钟

记 $\mathbb P_\lambda=e^{-\lambda U}\pi/A(\lambda)$，$Z=\lambda U$。在 (3) 的每个剂量上有
$$
     \boxed{\qquad
        \mathbb E_\lambda e^{t Z}\le(1-t)^{-a}
                \quad\big(0\le t\le1-1/(\lambda m_R)\big),\qquad
                  \mathbb E_\lambda Z\le a<1/2 .
            \qquad}                                                \tag{4}
$$
第一式直接取 $\lambda'=(1-t)\lambda$，第二式从右侧微分。上界是形状 $a$、速率一的 Gamma 矩母函数。特别每个固定 $t<1$ 的正指数矩在所选全部剂量上一致有界，不需要任一时间矩的外层绝对质量作分母。

若 $0\le Z_1\le Z$，允许依赖整份格点记录，例如只取切口附近一座上方半盒，任一固定 $0<\eta<1$ 时，按权 $e^{(1-\eta)Z_1}$ 再归一化，其总质量因子至多 $\eta^{-a}$。对 $1<p<1/(1-\eta)$，该密度的 $p$ 次矩也有固定上界，用 (4) 代入 $p(1-\eta)$ 即得。因此可在任一部分把原剂量降至 $\eta$ 倍，仍把概率小量传给新律。这里说的是降低一部分剂量，未允许把它置零。

在同一筛选下，若独立读 $U$ 的速率 $\lambda$ 的泊松数 $K$，则 $\mathbb E_\lambda z^K\le (2-z)^{-a}$ 于 $1\le z\le 2-1/(\lambda m_R)$。另一个无需额外抽样的读法是在原桥与切口上，先用速率 $\eta\lambda$ 确认一次没有更高报告，再按剩余速率补报告。补完后仍然没有更高报告的条件概率至少为 $\eta^a$，由 (3) 即得。

## 固定剂量的参考上界

取 W。对每个固定 $t>0$，先在 $\delta$ 纪录取格距极限，有
$$
       \boxed{\qquad
            \limsup_R\frac{A(t/m_R)}{M_R}
                            \le \frac{C}{\sqrt{1+t}},
       \qquad
           B(t/m_R)\asymp\frac{M_R}{1+t}.
             \qquad}                                               \tag{5}
$$
第二项也适用于随 $R$ 变化的 $t\ge0$，常数与 $t$ 无关。事实上由[无场切口 (2)](../saturation/zero.md#宽纪录)，$A(0)\gtrsim M_R$，极限积分是正的普通位势乘积。各违例列都能取这样的共同子列。再用[远端时间矩 (2)](root.md#两种跨盒实验)得 $\int T_{D'}^2d\mu\lesssim g_R m_R^2$，故有至少 $c g_R$ 质量满足 $T_{D'}\ge c m_R$，代回 (1) 即得双侧两界。

对单侧取限时，如[半盒比较的格点应用](two.md#先固定已有尺度)处理固定窗和移动的切口。舍去同高度部分只增加读数。以 $R$ 为单位，在每个内域切口附近，前侧势包含 $\tfrac14D_0'$ 中第一坐标为正的部分上的常数 $t$，这里 $D_0'=(-1,1)^3$，以切口为心，因 $D'$ 已经加厚。对 $t$ 充分大，选 $0<d<1$ 使 $c_1/\Phi(d)=t$，其中 $c_1$ 是[半盒上界 (2)](ball.md#结论)中 $A=1$ 的常数。由 $W(\lambda)\to0$ 于无穷远及连续性可以这样选。前侧响应至多为未加势的 $C/\sqrt t$ 倍。用未筛选的 (2) 即得 (5)。这里 $W(\lambda)$ 指该页的谱函数。

(3)–(5) 给出另一个足以排除慢分支的具体目标。只需在 (3) 的某个剂量上，证明 $\mathbb P_\lambda$ 下 $Z$ 的均值至少 $1/2-o(1)$，也可以证明某个固定 $t\in(0,1)$ 的矩母函数超过 (4)。一个更局部的版本是找到 $Z_1\le Z$，使某个固定 $\eta>0$ 下 $\mathbb E_\lambda e^{(1-\eta)Z_1}>\eta^{-a}$。因筛选前的权实际给了切口一侧，不能用 (1) 直接当作该侧的上界。本页只得到这些失败时必须成立的相对约束，尚未将固定外尺度的 (5) 延伸至 (3) 中的中间剂量。
