# 保留两枚远磁腿，只在一条普通桥上作标记

**研究推导，待复核。** 三维零场最近邻自由 XY，取 $\beta_\chi$。排除三半端点只需**单端**同号点裂非零。因此可把远处的两枚正腿分开到宏观距离，直接使用普通桥的二次矩。不需要在已标出远访问以后再估计三枚近标。一般的[两团独立宽度](../exact.md)仍给出更精确的双端比较。

## 格点下界

取最大范数，点名代表整数荷表中的单位正荷。写
$$
 C(P)=\langle z^P\rangle,\quad G_{xy}=C(x-y),\quad
 H_{uv}(x)=C(2x-u-v),\quad
 a_l=l^{-3}\sum_{Q_l}G_{0z},\quad b_l=\sqrt{C(2le_1-2\cdot0)},\quad
 d_l=b_l/a_l .
$$
在二进半径 $r,R$ 只假设
$$
      B(n)=\max_{1\le l\le n}(l/n)^\rho b_l\le C_* b_n
                   \quad(n=r,R),\qquad 3/2<\rho<3.
$$
记 $a=a_r,b=b_r,A=a_R,B=b_R$。取 $r/R$ 小于固定常数，$r$ 充分大。令 $f$ 为支在 $Q_{3r}$ 的概率窗，在 $Q_{5r/2}$ 上至少为 $c_0 r^{-3}$。令 $g$ 为远端概率窗，在一个固定宏观环带上至少为 $c_0R^{-3}$，支在与近团分离的固定扩大环带。下面指定可用的环带。置 $Z(f)=\sum_i f_i z_i$，
$$
                 M=\left\langle Z(g)^2\overline{Z(f)}^2\right\rangle .
$$
对每个固定 $p>1$ 有
$$
        \boxed{\qquad M/A^2\ \gtrsim_p\
                          (d_R/d_r)^{p/(p-1)} .\qquad}               \tag{1}
$$
常数可依赖 $C_*,\rho,c_0$ 和固定几何。特别在 $d_R\gtrsim d_r$ 时只用 $p=2$ 就得到 $M\gtrsim A^2$。

由[二荷纪录的普通增长及壳平均 (1)–(3)](../../non-gaussianity/twoplane/regular.md)或[有限桥的同尺度三点](../../embedding/association/harmonic-bridge.md)，有 $d_R\lesssim d_r$。对每个 $y\in Q_r$，
$$
              \sum_{x,x'}g_x g_{x'} H_{xx'}(y)\gtrsim AB.          \tag{2}
$$
用壳平均时，把所引 (2) 的 $S_R$ 取固定倍率加厚，覆盖 $y+S_R$，即为所需环带。也可直接取两个固定小窗在 $Re_1,2Re_1$ 附近，各自半径 $R/16$，用有限桥三点的逐点下界，此时两枚远腿分别用这两窗且不必相同。只有此处需要同尺度下界。以下每条远近普通边只付 $C A$。

## 完整抽出通往指定近端的桥

取 $u,v$ 在 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$ 中独立均匀，令
$D_v=\{y:\epsilon r\le|y-v|\le 2\epsilon r\}$，$\epsilon$ 为充分小的固定正常数。取
$$
       U(i,j)=C(x+x'-i-j),\qquad K_y=H_{xx'}(y).
$$
在有限自由盒内，用 $\mu$ 表荷 $x+x'-u-v$ 的真实配对测度，只除以真空配分。它有两条开路。取通往指定 $v$ 的那一条，$P_y$ 表它在 $y$ 的接合数除以 $2+2d(y)$，其中 $d(y)$ 为该点总配对数。置 $T=\sum_{y\in D_v}P_y$。按[一枚近标 (4)–(5)](../exact.md#直接标记通往指定负腿的一条路)，
$$
    a\,\operatorname{av}_{y\in D_v}K_y
        \lesssim r^{-3}\limsup_{\rm vol}\int T\,d\mu
                      + b\,\operatorname{av}_{y\in D_v}U(u,y).
                                                                     \tag{3}
$$
这一步只用 $G_{x\cdot},G_{x'\cdot}\asymp A$、短偶极下界及 $H_{xv}(y)\lesssim Ab$，没有使用两枚远腿的贴合。具体地，$J_y=C(x+x'-2y+v-u)$ 中若 $v$ 直配 $u$，至多付 $K_yG_{uv}$；否则在 $y$ 接回得到 $4\int P_y\,d\mu$。在 $K_yC(x-y+v-u)$ 中作差向交换，得到 $G_{xy}J_y+H_{xv}(y)U(u,y)$ 的上界，而所乘四点至少为 $2G_{xy}G_{uv}+cAa$。

令 $D$ 为包含所有 $v,D_v$ 的固定格点立方胞，边长 $r$，可取以零为中心的半开胞。给定配对后在每点对各段及一个空位作参数一的单纯形分配，$\tau_D$ 表上述指定路在 $D$ 的总份额。于是 $2T\le\mathbb E(\tau_D\mid\text{配对})$。用 $\mu_{wv}^{(1)}$ 表一条普通桥的未归一测度，带相同的实际时间。由 Jensen 和[实际时间的逐路抽取](../../os/vector/suffix.md#时间密度)，
$$
      \int (2T)^p\,d\mu
           \le \sum_{(w,w')=(x,x'),(x',x)}
                  G_{w'u}\int \tau_D^p\,d\mu_{wv}^{(1)} .           \tag{4}
$$
事实上先按 $v$ 的伙伴 $w$ 分为两类。完整读出 $w\to v$ 的路径及时间，另一条的两端有剩余半径因子，耦合相应削弱。余二点至多为 $G_{w'u}$，由 Ginibre。这里始终先读带时间的那条路，不把它在已删除另一条后的图上当成原桥。

对普通桥直接用[近终点的相对矩 (1)](../../non-gaussianity/interiorbox/envelope.md)。原列固定 $r,R$，取自由盒充分大，$D$ 内二点可与全格比较。于是
$$
       \sum_{v\in D}\int\tau_D^p\,d\mu_{wv}^{(1)}
           \lesssim_p\left(\sum_{z\in D}G_{wz}\right)(r^3 B(r))^p
           \lesssim_p r^3 A(r^3 b)^p .
$$
这项既有的**单桥**输入不要求磁场 Wick 假设。其证明内部使用一般的奇次矩。本页无需再为双远端的测度证明任何高阶交换或分格。将对 $x,x',u,v$ 的平均记为横线，对 (4) 平均后取体积上极限便得
$$
           \limsup_{\rm vol}\overline{\int T^p\,d\mu}
                                  \lesssim_p A^2(r^3 b)^p .         \tag{5}
$$
在 (3) 中可直接用同一体积的平均再取上极限，因为最初有限图不等式逐项成立，其余项均为收敛磁矩。

## 两次普通抽样即可

$\mu$ 的质量在热力学极限是 $U(u,v)$。两组负端 $(u,v)$ 和 $(u,y)$ 的联合律均受 $C f\otimes f$ 支配。由 (2)–(5) 及 Hölder，
$$
               a AB\lesssim_p b\big(M^{1-1/p}A^{2/p}+M\big).
$$
用 $M\lesssim A^2$，除以 $bA^2$ 即得 (1)。

若[非零全格距极限](../normalization.md)的 $\Delta=3/4$，按[慢变端点的外纪录选择](fusion.md#在慢变端点选择外尺度)，对每个固定充分大 $j$ 可取 $r/R=2^{-j}$、$d_r\lesssim d_R$，常数一致。那里对 $B(r)$ 的估计直接是 $B(r)\lesssim a_r d_R$，配合 $d_R\lesssim B(r)/a_r$ 即可在上式中把 $b$ 换成 $B(r)$。也可由[全半径近纪录](../pole/history.md#迫使真二荷跟上历史上界)先取得 $B(r)\asymp b_r$。固定平滑概率窗，按各自尺度取格点近似。先送格距极限，再令 $j\to\infty$，(1) 迫使一端同号点裂非零，与[伸缩协变子列上的消失](../kelvin/one.md)矛盾。远窗可取前述两枚固定小窗，使平面严格隔开两团；使用整个环带时，几乎每对远点与原点亦有隔面，互离两团间的 Wick 上界可作支配。

在[复返场的两个返回尺度](../drift/recurrence.md#同号点裂及正下界)上，$d_r\asymp d_R$ 及两处近纪录已同时成立。因此这里同样只需 (1) 的 $p=2$，无需[已标远点后另作多次访问](../drift/visits.md)。取两枚固定远窗后，对隔面使用反射 Cauchy，单端的下界即给同号平方反射范数的一致正下界。
