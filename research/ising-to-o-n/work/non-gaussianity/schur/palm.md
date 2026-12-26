# 真首达点的加荷权与两枚二荷标签

**研究推导，待复核。** 在[真面加荷预测](../onset/translate.md)中，将真首达位置保留在权中。两份加荷权的乘积可在同一个总荷零的表上用一次相反的荷交换控制。求和后由两枚二荷的短距行为给出总密度的二阶界。全过程不需 W。

## 单个表

采用[首达分子](rotation.md#半图与端核)和[同窗首达权](align.md#两步的量)的有限图。取开侧非负窗 $f$，记
$$
 \begin{gathered}
   Z_i(q)=\psi_{z_f;q+\delta_i},\qquad Q(q)=\psi_{|z_f|^2;q},
        \qquad \Gamma(q)=\psi(q)+Q(q),\\
   \lambda_i(q)=r_i U_i(q) Z_i(q),\qquad
         b_i(q)=\lambda_i(q)/\Gamma(q)^2 .
 \end{gathered}
$$
这里 $q$ 是总荷零的整数表，$i$ 在面上，$U_i$ 为未扣面端停留的裸首达分子。面可见坐标略去，先取所有 $r_i>0$。$\psi,Q$ 和 $U_i$ 关于 $q$ 为偶，$r_i U_i(q)\le Z_i(q),Z_i(-q)$。令 $d=\delta_i-\delta_j$。有
$$
 \boxed{\begin{aligned}
   Z_i(q) Z_j(-q)&\le
       \big(\sqrt{Q(q)\psi(q+d)}+\sqrt{\psi(q)Q(q+d)}\big)^2\\
        &\le\Gamma(q)\Gamma(q+d),\\
   b_i(q)b_j(q)\Gamma(q)^2
        &\le \Gamma(q+d)\Gamma(q-d).
 \end{aligned}}                                                     \tag{1}
$$
特别 $0\le b_i\le1$。允许 $i=j$。取不同的开侧非负首达起窗及终窗时，将 $f$ 取作两者的共同上界即可。能逐点放大，是因为只对首达分子及一荷分子用这个上界。

### 四个系数的交换

用[移荷计数的齐次稳定逼近](count.md#把计数保留在稳定式中)，面上相位变量用 $t_p$。两个开侧磁源取
$$
                     \exp(s^{-1} z_f+u\bar z_f).
$$
在乘去单项式分母以前，基本指数取为面上的 $q-\delta_j$ 和 $(s,u)$ 上的 $(-1,0)$。还须加两次单位指数才有总次数零。考虑在四个位置 $i,j,s,u$ 中各挑两个添一，所得系数记为 $c_{ab}$。有
$$
 \begin{array}{c|cccccc}
  ab&ij&su&is&ju&js&iu\\ \hline
  c_{ab}& Z_i(q)&Z_j(-q)&\psi(q+d)&Q(q)&\psi(q)&Q(q+d).
 \end{array}
$$

以基本指数清去分母后的阶数作微分，按[三层系数](metric.md#保留紧邻三层系数)的缩放，各变量再多乘任意高次单项式后取极限。因剩余次数恰是二，每对变量的 Hessian 元都是该对添一所给的 Laurent 系数，包括同变量添二。每个逼近的二次式 Hessian 至多有一个正特征值。确实沿全部坐标严格正的方向过任一实点作限制，实稳定给实根性，在该方向的 Hessian 正交补上二次式非正。惯性上界传到极限。

选所需四行四列，重复位置可复制。对角元非负，减去整个对角后仍至多一个正特征值。由[四标签的行列式](../../large-charge/labelexchange.md#只有四变量的齐次核)即得
$$
           \sqrt{c_{ij}c_{su}}
                      \le \sqrt{c_{is}c_{ju}}+\sqrt{c_{js}c_{iu}} .
$$
代入上表再用 Cauchy 得 (1) 前两行。分别对 $i,j$ 及 $j,i$ 用一次，利用裸首达分子在两种朝向的上界得到末行。

## 二阶密度

现在拼回真面镜像图，取三维零场最近邻单位球面、固定有限 $N\ge3$，在[偶周期点积磁化率端点](../../continuity/endpoint.md)先取[指定周期极限态](../../continuity/sphere.md)，再沿[宽二荷纪录](../twoplane/regular.md#结论)取格距极限。取 $3/2<\rho<2$，用该纪录的
$$
     B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\qquad
                 b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle .
$$
$f$ 为归一后的体磁窗，支在距真面至少 $cR$ 的固定倍盒中，逐点权至多 $C R^{-3}/\sqrt{g_R}$。$P_R$ 是主镜面上边长不超过 $C R$ 的任意方片。令 $d\lambda$ 为面可见先验投影乘 $q$ 的计数测度，
$$
            d\nu=\Gamma^2 d\lambda,\qquad L=\sum_{i\in P_R} b_i(q).
$$
下文对这些积分都先在偶周期图上求值，再取热力学上极限。$\nu$ 的总质量有统一上界，由 Parseval 还原的固定阶磁矩即得。$L\,d\nu$ 是真首达落在方片内的无归一化边缘，故 $\int L\,d\nu\le \langle z_f\bar z_{\theta f}\rangle\lesssim1$。

对 $i,j\in P_R$ 有
$$
    \boxed{\qquad
          \int b_i(q)b_j(q)\,d\nu
               \lesssim B(1\vee |i-j|_\infty)^2 .
           \qquad}                                                 \tag{2}
$$
确实 (1) 右端乘 $r_i^2r_j^2$ 后用 Parseval，即
$$
         \langle\bar z_i^2 z_j^2
                         (1+|z_f|^2)(1+|z_{\theta f}|^2)\rangle .
                                                                    \tag{3}
$$
去掉两份平方半径只需固定倍数。给定所有可见坐标先作角展开，指定的相位插入模为一，每份合法计数非负。对 $i,j$ 的可见坐标积分时，其余因子仅有两处半径的非负次幂及这两颗星的可见相互作用。后者的指数有固定上下界。先验下乘任意高的非负幂只会增加 $r_i^2,r_j^2$ 均值，同点用四次幂。这样可逐计数比较，也避免要求带负次幂的可见先验矩。

由[分离多点 (1)](../twoplane/envelope.md#分离多点)，两份二荷各取距离 $1\vee |i-j|_\infty$ 再截短至 $cR$，所付至多为 (2) 右边。剩下的普通腿均可把距离截短至 $cR$，每枚除去磁单位后只付 $C(R/d_a)^{\rho/2}$，$d_a$ 为该截短后的最近距离，下截为一。这里用[普通增长 (1)](../twoplane/regular.md#结论)。在体窗上这些因子的乘积有一致有界的平均。可对每枚选出的最近邻画有向边，达到截短值时只用常数。先积没有入边的点，余下的环用矩阵的 Hilbert–Schmidt 范数，因为核 $(R/(1\vee |x-y|_\infty))^{\rho/2}$ 关于归一体积的二阶矩有界。这样同点带多个磁腿也已包括。$i=j$ 可直接用 $b_i\le1$。

任取整数 $1\le d\le R$，记 $D=3-p$，$p=\limsup_{l\to\infty}\log_l(l^3 b_l)$。若 $1<D<2$，则任取充分小的 $\epsilon>0$，
$$
 \boxed{\quad
    \int L^2 d\nu
      \ \lesssim\ d^2 + R^2\!\!\sum_{\substack{l\ {\rm 二进}\\ d/2\le l\le CR}}
                           l^2 B(l)^2
      \ \lesssim_\epsilon\ d^2+R^2d^{\,2-2D+2\epsilon} .
       \quad}                                                       \tag{4}
$$
事实上距 $d$ 以内的部分逐表至多 $C d^2 L$，余项用 (2)。该无限纪录给 $D\le\rho$，故 $B(l)\lesssim_\epsilon l^{-D+\epsilon}$。取 $d$ 为 $R^{1/D}$ 取整，重命名 $\epsilon$，有
$$
             \|L\|_{L^2(\nu)}
                          \lesssim_\epsilon R^{1/D+\epsilon}.
$$
同样的拆分还给任一可测事件 $E$ 的上界
$$
        \int_E L\,d\nu\lesssim_\epsilon
           d^2\nu(E)+R d^{1-D+\epsilon}\sqrt{\nu(E)} .               \tag{5}
$$
确实在 $L>2C d^2$ 的部分逐表的远项至少为 $L^2/2$。所以 $\nu(E)=O(R^{-\alpha})$，$\alpha>4/(D+1)$ 时，首达权下质量趋零。这里可以先选 $(2-\alpha)/(2D-2)<a<\alpha/2$，再取 $d=R^a$ 取整。若 $\alpha\ge2$，也可用更小的 $\alpha$。

在 $p=2$ 时，仍有 (2) 和 (4) 第一处上界。只用 $b_l=o(1/l)$ 可取 $d=\delta R$ 再令 $\delta\downarrow0$，得到 $\|L\|_{L^2(\nu)}=o(R)$。这份条件在相应的二荷轴幅消失时适用。

式 (5) 不给任意消失事件的转移。尤其[预定面窗的移荷比较](../onset/translate.md#逐位置改变整数荷)只保证无速度的趋零，不能直接替换为上述首达位置权。
