# 整行响应对事后选择的非负测试

**研究推导，待复核。** 在[反向实场](../plateau/current.md)中先截去配分比很小的少量桥样本，其余部分保留二次型估计。这样可以处理看完同一条桥以后所选的非负探针。与[两份后验](reveal.md)不同，这里只需要一条普通桥，所有分量都用同一个物理余图。

## 有限图

取有限零场铁磁单位球面图，固定整数 $N\ge3$，$X_i=\sqrt2\,s_i^1$、$z_i=s_i^1+\mathrm i s_i^2$，$G(i,j)=\langle X_i X_j\rangle$。取 $F\ge0$ 满足 $G(F,F)=1$，记
$$
       m_i=G(i,F),\qquad d=1-\langle X_F^4\rangle/3 .
$$
按[实际时间](../traceaxis/active.md#普通链的绝对时间)抽普通桥 $F\to F$，记其概率期望为 $\mathbb E$，$T_i$ 为占时，$q=\mathbf1-T$，用 $G_q$ 表含实际半径的末图磁核。给定可以依赖于整条桥的非负向量 $Y$，支撑包含在 $F>0$ 上，令
$$
       \Lambda=\sum_i Y_i m_i,\qquad
       B=\sup_{i:F_i>0}\frac{\mathbb E Y_i}{F_i},\qquad
       D=\mathbb E\sum_{i:F_i>0}\frac{m_i Y_i^2}{F_i}.
$$
对每个实数 $t>0$，
$$
 \boxed{\quad
   \mathbb E\sum_i Y_i(m_i-G_q(i,F))_+
        \le C\left(\frac{\sqrt D}{t}+B t^2 d
                           +t\sqrt{d\,\mathbb E\Lambda^2}\right).
      \quad}                                                        \tag{1}
$$
特别在 $B,\mathbb E\Lambda^2$ 一致有界时，若左边有固定正下界，必有 $dD\gtrsim1$。只须取 $t$ 为 $1/\sqrt d$ 的充分小的固定倍数。若 $d=0$，在 $D<\infty$ 时直接送 $t$ 趋无穷。

记 $R_t=\langle e^{tX_F}\rangle_q/\langle e^{tX_F}\rangle$，$m_i(t)$、$m_i^q(t)$ 为加同一实场后的横向磁二点 $i,F$，$m_i(0)=m_i$。由[两场亲和度 (2)](../plateau/affinity.md#两个实场)，$\Pr(R_t<1/4)\le2t^2 d$。在这一部分用 $\Lambda$ 支付并作 Cauchy，即得末项。在其余部分用[弱腿的交错及整行二次型 (1)](../plateau/current.md#带场的二次型界)，
$$
 \begin{aligned}
   m_i^q(0)&\ge m_i^q(t),\qquad
   0\le m_i-m_i(t)\le m_i t^2\epsilon_i/2,\\
   \epsilon_i&=1-\frac{\langle X_i X_F^3\rangle}{3m_i}\ge0,
                  \qquad \sum_i F_i m_i\epsilon_i=d,\\
   \mathbb E R_t |m_i^q(t)-m_i(t)|^2&\le 2m_i^2/t^2 .
 \end{aligned}
$$
只须用在 $F_i>0$ 处。第二项只花 $\sum_i\mathbb E Y_i m_i\epsilon_i\le Bd$ 乘 $t^2/2$。最后一行先乘 $F_i/m_i$ 再求和，和 $D$ 作 Cauchy，在 $R_t\ge1/4$ 上即给 (1) 首项。

### 一次标记的严格损失

有
$$
 \boxed{\qquad
   \mathbb E\,T_iG_q(i,F)\le\frac{N}{N+4}\,m_i\,\mathbb E T_i .
        \qquad}                                                     \tag{2}
$$
记 $H_{ij}=\langle z_i z_j\bar z_F^2\rangle$，$C_{ij}=\langle z_i^2 z_j\bar z_F^3\rangle$。由[真实时间切口](../tensor/cut.md#原格点恒等式)和[同号源比较](../arrival/planes.md#两条桥的一访上界)，
$$
          \mathbb E T_i=\tfrac12 H_{ii},\qquad
          \mathbb E T_i G_q(j,F)=\tfrac16 C_{ij},\qquad
          C_{ij}/6\le H_{ii} H_{ij}/(4m_i).                        \tag{3}
$$
末式在 $m_i>0$ 时用。前两式分别有 $2!$ 和 $3!$ 种到相同窗腿的接法。末式对 $\langle\exp(s z_i+t z_j+\bar z_F)\rangle$ 先作一次 $s$ 导数，再用 $s,t$ 两者的 Rayleigh 比较。若 $j=i$，由[钉点比较 (2)](../reconnect/pin.md#钉点后的同号源)，$A_i(F,F,F)\le A_i(F,F)A_i(F)$，且 $\kappa=N/2$ 时
$$
        A_i(F)=\kappa m_i,\quad A_i(F,F)=(\kappa)_2 H_{ii}/2,\quad
        A_i(F,F,F)=(\kappa)_3 C_{ii}/6 .
$$
代入即得 (2)，零相关的情形按分量处理。

## 三维二荷纪录

取三维最近邻，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。下文的桥概率界都先对每个固定 $R$ 在充分大的有限偶周期图上使用，用该图方差归一，常数统一。此后取热力学上下极限。以下不要求 W。在充分大的二进半径 $R$ 假设
$$
 b_h\le C_0(R/h)^\rho b_R\quad (1\le h\le R),\qquad 1<\rho<3,
       \qquad b_h^2=\langle z_0^2\bar z_{he_1}^2\rangle,\quad
       g_R=G(0,Re_1).
$$
取固定非零非负光滑紧支窗或实心盒的指标，在 $R$ 尺度依上述单位归一为 $F$，记 $d_R=d$。有
$$
 \boxed{\quad
    d_R\gtrsim b_R,\qquad
    d_R\gtrsim_\epsilon R^{-\epsilon}
          b_R\left(\frac{g_R}{b_R}\right)^{(3-p)/2}
                 \qquad(\epsilon>0),
       \quad}                                                       \tag{4}
$$
$p=\limsup_{h\to\infty}\log_h(h^3 b_h)$。因为 $p\ge1$ 且 $b_R\lesssim g_R$，若只取 (4) 的两条数值下界，已有[同窗三腿 (1)](../bubble/probe.md#三条相同的场腿与一条任意远的探针)给 $d_R\gtrsim g_R$，更强。保留 (1) 的事后选窗与 (2) 的响应损失，还可给出[带号窗的相对放大](energy.md)及[先在邻域平均的版本](neighborhood.md)。

### 取内盒

在 $F$ 有正底的一座小盒内再取一座边长可比 $R$ 的内盒 $I$，离前者的边界有固定比例间隔。在 $I$ 的一座固定比例扩大盒内
$$
         F_i\asymp(R^3\sqrt{g_R})^{-1},\quad
         m_i\asymp\sqrt{g_R},\quad
         H_{ii}\asymp b_R .
                                                                    \tag{5}
$$
这是[内盒一访下界](../replica/visit.md#三荷与三维)、[普通增长及厚壳](../twoplane/regular.md#结论)和[盒内一访上界 (2)](../twoplane/average.md#结论)。用这些估计时可另把纪录指数增至 $(3/2,3)$ 中的固定数。令 $m_R^T=R^3 b_R$，
$$
              Y_i=\mathbf1_I(i)T_i/(m_R^T\sqrt{g_R}) .
$$
有 $B\lesssim1$，$\mathbb E\Lambda\asymp1$，$\mathbb E\Lambda^2\lesssim1$。最后一项用[内窗桥的胞时间高矩](../arrival/planes.md#内外尺度)，即任意充分大的固定整数 $m$ 和边长 $h\le R$ 的小盒 $J$ 满足
$$
             \|\textstyle\sum_{i\in J}T_i\|_m
                     \lesssim_m m_R^T (h/R)^{3-\rho}.              \tag{6}
$$
这里只用分离标记后分格的部分，也见[真实时间高阶界](../offdiagonal/separate.md#先处理固定桥数和纵场)固定桥数的证明。若 $\rho\le3/2$，在 (6) 及以下仅使用该式的地方也可统一采用稍大的 $(3/2,3)$ 指数。(6) 不用极限的 Wick 识别。由 $T_i\le1$ 有 $D\lesssim 1/b_R$。由 (2) 知 (1) 左边有固定正底，故得 (4) 首式。

### 将记录位置在附近均匀展开

令 $Y^{(l)}$ 是 $Y$ 与 $Q_l$ 上的均匀概率卷积，$l\le cR$，使支撑仍在 (5) 内。对应的 $B,\mathbb E\Lambda^2$ 仍有常数上界。对 $i\in I$、$|i-j|_\infty\le l$，按[同号两腿的换点](fusion.md#同号二腿的换点)，
$$
                    H_{ij}\lesssim(1+l)^2 b_R .
$$
具体在该页取两枚共同反号窗腿 $F$。三角不等式的分母变为 $m_i,m_j$，由 (5) 在最短格路上可比，每段移动一格后用同点二荷上界。故这里无任意小幂损失。由 (3) 有
$$
   \mathbb E\,T_i G_q(j,F)
         \lesssim (1+l)^2\frac{b_R}{g_R}
                                  m_j\,\mathbb E T_i .              \tag{7}
$$
当 $g_R/b_R$ 足够大，取 $l=\lfloor c_1\sqrt{g_R/b_R}\rfloor$，$c_1>0$ 固定充分小，保证 (7) 的系数至多 $1/2$。这给 $Y^{(l)}$ 的 (1) 左边固定正下界。确实 $l/R\to0$，因为[角流下界](../twoplane/current.md#结论)给 $b_R\ge R^{-2-o(1)}$，且 $g_R\lesssim R^{-1}$。

对 $D_l=\mathbb E\sum_i m_i (Y^{(l)}_i)^2/F_i$，有
$$
     D_l\lesssim
      \frac{R^3}{(m_R^T)^2 l^3}
          \sum_{\substack{i,j\in I\\|i-j|_\infty\le2l}}
                            \mathbb E\,T_i T_j
             \lesssim_\epsilon R^\epsilon l^{p-3}/b_R .            \tag{8}
$$
第一步是两个平移窗的内积上界。第二步用[两次真访问 (4)](../returnpath/triangle.md#一条内边的两次真访问)，在 $h=1\vee |i-j|_\infty$ 上得 $\mathbb E T_iT_j\lesssim_\epsilon R^\epsilon b_R h^{p-3}$，已在使用上指数以前减小损失幂；同点由 $T_i\le1$。逐档求和时 $p>0$。由 $d_R D_l\gtrsim1$ 得 (4) 次式。$g_R/b_R$ 有界时首式已够。

另记一个在尺度比上付费的上界。取 $3/2<\rho<3$ 时，对任意 $\eta>0$，
$$
                D_l\lesssim_\eta (R/l)^{\rho+\eta}.               \tag{9}
$$
事实上 (8) 首行中的近对和至多为常数乘总时间与最大局部时间之积的均值。用 $O((R/l)^3)$ 个边长可比 $l$ 的胞，(6) 给最大时间的二阶范数至多 $C_\eta m_R^T(l/R)^{3-\rho-\eta}$。这就证明 (9)。上面只在明确用 (7) 时才需把 $l$ 取到 $\sqrt{g_R/b_R}$ 以下。(9) 可用于比它更大的 $l$，但此时没有从 (7) 得到固定正比例的响应损失。
