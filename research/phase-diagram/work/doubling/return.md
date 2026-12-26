# 闭迹每个访问位置的平均步数

研究推导，待复核。固定整数 $N\ge2$，三维最近邻偶周期立方盒，真实零场，$\beta$ 取任意正紧区间。写 $\alpha=N/2,\ z=X+\mathrm i Y$，
$$
 \begin{gathered}
    G_{iu}=\langle s_i\cdot s_u\rangle,\qquad
    H_{iu}=\frac{N\langle(s_i\cdot s_u)^2\rangle-1}{N-1}
           =\frac{\langle z_i^2\bar z_u^2\rangle}{u_2},
    \qquad u_2=\frac8{N(N+2)},\\
    A_{ij;u}=\frac{\langle z_i z_j\bar z_u^2\rangle}{u_2},\qquad
    \chi_2=\sum_u H_{iu},\qquad
    \lambda_2=3\beta\frac{\sum_u A_{ij;u}}{\chi_2},\qquad j\sim i .
 \end{gathered}
$$
在[开迹与闭迹的比较](dimension.md#三维周期盒的真实温度)中，$\chi_2=n_2$ 为从均匀点回到该点的完整闭迹平均不同访问点数，$\lambda_2=(\alpha+1)m_2/n_2$，$m_2$ 为平均步数。确实该文 $S_{iB}=m_2/\alpha$，按同一平面旋转只留异号缩并，即 $S_{iB}=3\beta\sum_u A_{ij;u}/[\alpha(\alpha+1)]$。

## 结论

存在只依赖 $N$ 和给定逆温区间的 $c>0,C<\infty$，使
$$
 \boxed{\qquad
     3\beta+\tfrac12+c-\frac{C}{\chi_2}
                 \ \le\ \lambda_2\
                 \le\ 3\beta+1-c+\frac{C}{\chi_2}.
        \qquad}                                                     \tag{1}
$$
当 $\chi_2\to\infty$ 时，和[两枚均匀标签的下界](../neutrality/bisector.md#结论)及[上界](upper.md#固定荷数时星伸缩增量的严格上界)给出的 $\lambda_1=(\alpha+1)m_1/n_1$ 落在同一严格区间内。这里没有给出 $\lambda_1-\lambda_2$ 的符号。

## 上界

由[根荷的逐阶比较](charge.md#逐阶比较)有 $0<H_{iu}\le G_{iu}^2$。在该式取唯一外点 $u\ne i$，根星上第二阶超额由[指定外腿的严格上界](upper.md#指定外腿的位置)至多为第一阶超额减去 $\epsilon>0$。故
$$
       \beta\sum_{j\sim i} A_{ij;u}
          \le (2-\epsilon) H_{iu}
                     +\beta\frac{H_{iu}}{G_{iu}}\sum_{j\sim i}G_{ju}.
$$
上述两项对 $N=2$ 也成立，证明只需同号源稳定性和球面分部。用[偶周期红外界](../../../ising-to-o-n/work/phase-diagram/normal.md#一有限周期界)，正格点 Laplace 算子 $\mathcal L$ 的乘子乘 $\widehat G$ 一致有界，零频乘积为零。Parseval 给 $\sum_u|(\mathcal L G)_{iu}|^2\le C$。于是
$$
   \sum_u\frac{H_{iu}}{G_{iu}}\,|(\mathcal L G)_{iu}|
                        \le C\sqrt{\chi_2}.
$$
求和再补上 $u=i$ 的有界项得上界，用一半严格余量吸收 $\sqrt{\chi_2}$。

## 反对称键的测试

固定有向边 $ij$，取 $x=s_i\cdot s_j$，$U=(s_i+s_j)/\sqrt{2+2x}$，
$V=(s_i-s_j)/\sqrt{2-2x}$。以 $W=s_u$ 表示第三个自旋，先取 $u\ne i,j$。写 $m_U,m_V$ 为给定 $s_i,s_j$ 后 $W$ 在两方向上的均值，都是 $u,x$ 的函数。

对每个 $\delta>0$，有与周期无关的 $C_\delta$，使
$$
 \boxed{\quad
      \sum_{u\ne i,j:\ \sup_{-1<x<1}|m_V(u,x)|>\delta G_{iu}}
                      G_{iu}^2\le C_\delta .
     \quad}                                                          \tag{2}
$$
这个比较保留了两端之间的角条件。第三个格点通常不被对换 $i,j$ 的反射固定，未使用 $m_V=0$。

### 有限周期上的平方和

对任意固定实多项式 $P$、固定内部单位方向 $D$，有
$$
 \sum_u
 \left|\left\langle P(x)e^{-\beta x}\,
             ((s_i-s_j)\cdot D)\,(s_u\cdot D)\right\rangle\right|^2
                                                          \le C_P .  \tag{3}
$$
这是[反对称的单步插入](../../../ising-to-o-n/work/continuity/local-wave.md#反对称部分)在普通有限周期上的版本，直接给出证明。令 $F=P(x)e^{-\beta x}((s_i-s_j)\cdot D)$，以 $ij$ 方向为时间。单点核 $K(v,w)=e^{\beta v\cdot w}$ 的球谐特征值都严格正。反对称多项式核 $Q(v,w)=P(v\cdot w)(v-w)\cdot D$ 只用有限多个球谐次数，故 $J=K^{-1/2}Q K^{-1/2}$ 是反对称的有界有限秩算子，范数对给定逆温区间一致有界。因此
$$
    K+tQ=K^{1/2}(I+tJ)K^{1/2},\qquad
                   \|I+tJ\|\le\exp(C_P t^2).
$$
整层一步转移为 $T=B K^{\otimes L^2}B$，$L$ 为周期边长，$B$ 为层内半权乘子。每条时间边同时插入 $1+t_y F_y$，其中 $F_y$ 是相应平移，$t_y$ 是任意实数。每一步的新算子由极分解写成 $T^{1/2}R T^{1/2}$，$\|R\|\le\exp(C_P\sum t_y^2)$，和只取该步时间边。按周期取迹，Schatten Hölder 用 $L$ 份 $T$ 与 $L$ 份有界乘子，故新旧配分比的绝对值至多 $\exp(C_P\sum_y t_y^2)$，没有面积因子。将 $t$ 同乘一小参数，比较二阶系数并补回有界的对角项，得
$$
       \left\langle\left(\sum_y t_y F_y\right)^2\right\rangle
                                    \le C_P\sum_y t_y^2.
$$
对 $s_u\cdot D$ 用 Cauchy 和平移对称立得 (3)。

### 固定两点的展开

去除 $ij$ 直边，固定 $s_i,s_j$，对其余图积分，以再删去两端的自由配分归一。记所得角核为 $K_0(x)$，有 $K_0\asymp1$。令平面坐标使 $s_i,s_j$ 分别读作 $1,w$，$w=e^{\mathrm i\theta}$，$x=\cos\theta$，$0<\theta<\pi$。再插入 $W$ 在此平面上的复坐标的 $l$ 次幂，积分记为 $K_l(w)$，$l=1,2$。有
$$
       K_l(w)=\sum_{d\ge0}\sum_{r=0}^l b_{l,d,r} x^d w^r ,
       \qquad b_{l,d,r}\ge0,\qquad
       \sum_{d,r} 2^d b_{l,d,r}\le C K_l(1).                         \tag{4}
$$
事实上用球面配对展开，$l$ 枚同号标签必须各抵达一个固定端，抵达 $j$ 的数目是 $r$。其余路在两端之间每连一次给 $x$，同一端返回给一。两端合并为一个沿首轴的点时，$2d$ 至多为该点的入射数。按[星占用 (1)](occupancy.md#无场多荷)将反号的 $l$ 枚标签放在合并点，即得所需指数矩，合并点总入射强度至多 $10\beta$。

并且
$$
              K_1(1)\asymp G_{iu},\qquad K_2(1)\asymp H_{iu}.        \tag{5}
$$
确实固定 $s_i$，取首轴为 $s_i$，横轴预先固定。对 $s_j$ 积分时 (4) 的 $w$ 换成 $s_j$ 在该固定平面的复坐标，$x$ 仍为 $s_i\cdot s_j$。每项再乘 $e^{\beta x}$ 后的积分严格正，展开指数并按配对将 $r$ 枚同号腿接到 $x$ 即知。由 (4)，有界 $d$ 已占固定正比例，这些积分有统一正下界，上界显然。除以有界正归一量即得 (5)。同一展开还给出 $G_{ju}\asymp G_{iu}$，$H_{ju}\asymp H_{iu}$。

将 $K_1(w)=b(x)+w c(x)$ 分开。因 $V$ 指向 $s_i-s_j$，
$$
           m_V K_0=\sqrt{(1-x)/2}\,(b(x)-c(x)).
$$
由 (4)、(5)，$(b-c)/G_{iu}$ 在 $[-1,1]$ 上构成相对紧的连续函数族。(3) 先取共同内部转动平均，再对 $x$ 用独立均匀球面内积律 $\omega_N$ 积分，得到
$$
       \sum_{u\ne i,j}\left|\int P(x)(1-x)(b(x)-c(x))\,d\omega_N(x)
                                                   \right|^2\le C_P.
$$
对 (2) 左侧的点，$(b-c)/G_{iu}$ 的一致范数至少为 $c_0\delta$。其闭包紧且不含零函数，由多项式稠密性，存在固定有限个多项式，使这些归一函数的上述积分至少有一个的绝对值有一致正下界。否则取使全部固定单项式积分依次趋零的子列，极限必须恒零。代入平方和证明 (2)。

## 不对称的两端

继续对 $s_i,s_j$ 条件化。写 $a,b,d$ 为 $W$ 在 $U,V$ 和任一垂直轴 $Z$ 上的条件二阶矩，$D$ 为 $U,V$ 的混合矩。这里 $b$ 不再指上节函数。$N=2$ 时省略 $d$。由 (4)、(5)，
$$
         |a-b|+|D|+(N-2)|b-d|\le C H_{iu}.                          \tag{6}
$$
前两项就是平面二荷的实部与半虚部。第三项取 $V+\mathrm i Z$ 作同号标签方向，在 (4) 展开中两端投影模仍至多一，故也有同一上界。

令 $t=\sqrt{(1+x)/2},\ s=\sqrt{(1-x)/2}$。对 $l=1,2$，记
$$
        e^{-\mathrm i\theta/2}\frac{K_l(w)}{K_{l-1}(w)}
                        = t h_l(x)-\mathrm i s g_l(x).
$$
其中 $K_0(w)$ 指 $K_0(x)$。成立
$$
       h_l(x)\ge h_l(1)>0,\qquad |g_l(x)|\le h_l(x).                 \tag{7}
$$
按[两点钉住后的逐阶比](../neutrality/bisector.md#固定一条边的两端)，取上一阶同号导数后的两荷源稳定逼近。这里只用正极点分解，不作两端交换对称化。近似比为 $1,w,w/(w+a)$ 的非负线性组合，$a>0$。前两项显然满足 (7)，末项乘 $e^{-\mathrm i\theta/2}$ 后为
$$
                   \frac{(1+a)t+\mathrm i(a-1)s}{1+a^2+2ax}.
$$
先取 $l=1$ 的极限，正实部确保 $K_1(w)\ne0$，于是 $l=2$ 同样可取极限。特别 $m_U=t h_1\ge c t G_{iu}$，$m_V=s g_1$，且
$$
       a-b=t^2 h_1 h_2-s g_2 m_V .
$$

称未计入 (2) 的 $u\ne i,j$ 为好点。固定 $0<\eta<1$，在 $x\ge-1+\eta$，由 (6) 和 $|K_1(w)|/K_0\ge m_U$ 得 $|s g_2|\le C_\eta H_{iu}/G_{iu}$。因此在好点有
$$
       a-b\ \ge\ c(1+x)H_{iu}- C_\eta\delta H_{iu}.                 \tag{8}
$$
这里 $h_1(1)h_2(1)=K_2(1)/K_0(1)$，故首项的常数与 $\eta$ 无关。

$N\ge3$ 时再用一次[留一根空轴的同号源稳定性](../neutrality/bisector.md#固定一条边的两端)。对平面内任一方向 $\xi$，以它和 $Z$ 作两荷平面，另一实轴的场只是实背景。单独在 $u$ 加一枚正荷变量，实根性给
$$
           \mathbb E[(W\cdot\xi)^2\mid s_i,s_j]-d
                          \le \mathbb E[W\cdot\xi\mid s_i,s_j]^2
$$
对单位向量 $\xi$ 成立。取 $\xi$ 平行于 $V-(m_V/m_U)U$，得
$$
           b-d\le 2(m_V/m_U)D-(m_V/m_U)^2(a-d).
$$
据 (6)，好点在 $x\ge-1+\eta$ 时有
$$
                     b-d\le C_\eta\delta H_{iu}                    \tag{9}
$$
其中取 $\delta\le1$。选择正交于条件均值的方向使右侧保留 $H_{iu}$ 的因子，单用 $b-d\le m_V^2$ 会失去这一点。

## 对第三点求和

令
$$
      P_i=\frac{N(W\cdot s_i)^2-1}{N-1},\qquad
      P_{ij}=\frac{N(W\cdot s_i)(W\cdot s_j)-x}{N-1}.
$$
按共同旋转，$\mathbb E P_i=H_{iu}$，$\mathbb E P_{ij}=A_{ij;u}$。写 $p,q$ 为 $(P_i+P_j)/2,P_{ij}$ 的条件均值。由[同一角恒等式](../neutrality/bisector.md#相邻二荷与单点二荷)，混合矩在平均后消去，
$$
    N(q-p)-(q-xp)=
       \frac{N}{N-1}(1-x)
          \left[\frac{1-x}{2}(a-b)+(N-2)(d-b)\right].              \tag{10}
$$
在好点，先取 $\eta$ 充分小，使 $x<-1+\eta$ 上 (6) 支付的损失小于 (8) 首项在 $0\le x\le 1/2$ 所给增益的四分之一。可行因 $x$ 的密度相对 $\omega_N$ 有一致正上下界。再取 $\delta$ 充分小，用 (8)、(9) 控制其余损失。于是 (10) 的期望至少为 $c H_{iu}$。其它点用 (6) 给下界 $-C H_{iu}$，由 (2) 及 $H_{iu}\le G_{iu}^2$ 总损失有界。$u=i,j$ 直接用有界性。因此
$$
       \sum_u\mathbb E[N(q-p)-(q-xp)]\ge c\chi_2-C.
$$
另一方面，根 $i$ 的球面分部给
$$
           6\beta\sum_u\mathbb E(q-xp)= N(\chi_2-1).
$$
确实用[根荷分部](charge.md#逐阶比较)的 $k=2$，取唯一端点 $u$，端点与根相同时补项为 $N$。在邻点与 $u$ 上求和再用交换 $i,j$ 的对称性即得此式。代入上式，利用 $\sum_u\mathbb E p=\chi_2$ 与 $6\beta\sum_u\mathbb E q=2\lambda_2\chi_2$，得 (1) 下界。
