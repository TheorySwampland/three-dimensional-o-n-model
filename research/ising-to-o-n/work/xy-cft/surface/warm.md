# 一次足够小的正场压强给标准柱曲率

**原格条件定理，研究推导待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。记 $Q_s=[-s,s]^3\cap\mathbb Z^3$，$G(x)$ 为真自由态点积二点，$X_s=\sum_{x\in Q_s}G(x)$，$a_s=(X_s/s^3)^{1/2}$。对两组不交点 $A,B$ 及外加非负纵场 $w$，写
$$
             F(A,B\mid w)=\log
             \frac{\Pr_w(A+,B+)}{\Pr_w(A+)\Pr_w(B+)} .
$$
正号以全零角的 Haar 密度理解。采用[整格正场压强](../wall.md)的两组点 $A=Q_s,\ B=\partial Q_{8s}$。

存在固定 $\eta_*>0$ 使得只要某个有限 $T$ 满足
$$
 \boxed{\quad
   \limsup_{s\to\infty}
   \ \inf_{\substack{0\le w_i\le T/(s^3a_s)\\
           \operatorname{supp}w\subset Q_{6s}\setminus Q_{2s}}}
                   F(A,B\mid w)<\eta_* ,
              \quad}                                               \tag{1}
$$
就有
$$
           \sup_s \frac{m_s^+}{a_s}<\infty,\qquad
           \sup_s F(A,B\mid0)<\infty,\qquad
           \sup_s\mathcal T_s<\infty .                            \tag{2}
$$
$m_s^+$ 为 $\partial Q_s$ 全正时中心磁化，$\mathcal T_s$ 是[标准柱曲率](../../os/vector/twist.md#把三维环带压到一个标准柱体)。无需磁场收敛。若有[全格距非零磁场极限](../normalization.md)，此处的 $a_s$ 与 $\sqrt{G(s e_1)}$ 可比，故原[整格压强条件 (1)](../wall.md)或[有限自由环的压强条件 (1)](../winding/replace.md)均已给出 (2)。

## 一枚普通腿的递推

先固定 $s$ 充分大，取 $w$ 使 $F<\eta_*$。平移不变性允许整份几何任意平移。给定 $B$，内部硬钉扎 $A+$ 的条件密度在 $B+$ 时最大，由[全对齐比较](../../ising-ii/annulus/twist.md#给定分隔界面)逐项用于正 Fourier 展开，$w$ 等价于额外固定的零角端点。故给 $w$ 再加上 $A+$ 使 $B$ 的边缘密度比至多为 $e^{\eta_*}$，总变差至多 $e^{\eta_*}-1$。对 $B$ 外一点 $x$，记 $M_x(u)$ 为纵场 $u$ 下第一分量均值。由[硬端的一次替换](../wall.md#一端锁角另一端保留真三荷)的单腿情形，
$$
             M_x(A)\le M_x(w)+
                       2(e^{\eta_*}-1) M_x(B).                       \tag{3}
$$
事实上加 $w$ 先用 Ginibre 单调性，给定 $B$ 后外部条件律不改，其中心读数模由 $B$ 全正值控制。这里没有在原图上预先删去别的面。

给大整数 $r$，令 $s=\lfloor r/32\rfloor$。用中心在 $\partial Q_r$ 的 $N$ 个半径 $s$ 的立方体覆盖 $\partial Q_r$，$N$ 可取绝对常数。由[正场次可加](../../lee/response.md#正场与分离源)，$m_r^+$ 至多是各块全正时中心磁化之和。每一块在原图上单独使用 (3)。左侧的 $A$ 即当前块，$x=0$。右边有
$$
   M_0(w)\le \tfrac12\sum_i w_i G(i)
             \le C T a_r,\qquad
   M_0(B)\le m_{\lfloor r/2\rfloor}^+ .
$$
首项由正场响应及[两尺度界 (1)](../../infrared/scale.md#结论与临界点)，因为 $X_{2r}\lesssim X_s$，且 $a_s\le (r/s)^{3/2}a_r$。第二项由硬钉扎 $\partial Q_{\lfloor r/2\rfloor}$ 后的分隔。故
$$
   \frac{m_r^+}{a_r}
       \le C N T +2 N \cdot 3^{3/2} (e^{\eta_*}-1)
                     \frac{m_{\lfloor r/2\rfloor}^+}{a_{\lfloor r/2\rfloor}} .
$$
取 $\eta_*$ 使递推系数小于一，得到 (2) 首项。

## 撤掉中间场并分割一张柱面

回到原来的 $s,A,B$。写 $P(u)=\log E\exp(\sum u_i \Re z_i)$，先以有限场近似硬端。由正场单调性和次可加，
$$
 \begin{aligned}
     F(A,B\mid0)-F(A,B\mid w)
     &\le P(A+w)-P(A)-P(w)\\
     &\le \sum_i w_i M_i(A)\le C T .
 \end{aligned}
$$
第一行丢去的是
$P(A+B+w)-P(A+B)-P(B+w)+P(B)\ge0$。
第二行沿 $[0,w]$ 积分，对支撑内每个 $i$ 先以 $m_{\lfloor s/2\rfloor}^+$ 控制，已证第一项给 $M_i(A)\le C a_s$。由 (1) 得 (2) 第二项。各有限场论证都可先在大自由盒内进行。对固定 $A,B,w$ 送体积及硬场极限时，固定角表的密度由有限邻域的 Gibbs 核给出，是连续函数且有固定几何下的正下界。

按[相对角的反向压强界 (4)](../../lee/phase/angle.md#反向控制与等价判据)，零场相对角曲率满足
$$
                     \tfrac12\log(1+2T(A,B))\le F(A,B\mid0).
$$
硬端按相同极限即可，曲率只看两端之间的有限环。现将半长 $r$、横向半宽 $4r$ 的标准柱两端各接一层全正硬面，硬面在第一坐标 $\pm(r+1)$。这正给 $\mathcal T_r$。仍取 $s=\lfloor r/32\rfloor$，按[曲率分片 (2)](../../lee/series.md#串联与分片)把左端分成固定个半径 $s$ 的片。每片单独与右端取曲率。由[曲率的 Rayleigh 比较](../../lee/phase/rayleigh.md)，可将图补到大自由盒，将该片扩至以片内一点为心的 $Q_s$，右端扩至相应 $Q_{8s}$ 外的全体点连同表面。分片时可取各片直径至多 $s$。硬端分隔后，相对角曲率正是刚才的 $T(A,B)$。相加得 (2) 末项。

若改用自由环测试，先按[内外接回时的单调性 (4)](../winding/replace.md#环内换一次)把 (1) 转到整格，不使用柱曲率。结合 (2) 及[整格至自由盒的传递](../winding/pressure.md)，在全格距非零磁极限下，整格与自由环两种任意小的压强检验彼此等价，两者均蕴涵标准柱曲率有界。这里仍未从柱曲率有界推出任意小的压强检验。
