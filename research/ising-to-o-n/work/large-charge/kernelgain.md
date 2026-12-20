# 保留浅层生存的三标记估计与两个泡图的乘积

**研究稿，待复核。** 在三维最近邻铁磁 XY 模型的零场自由态取 $\beta=\beta_\chi$。令 $z_x=e^{\mathrm i\theta_x}$，$|x|=|x|_\infty$，$Q_R=\{x:|x|\le R\}$，
$$
 \begin{gathered}
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 H_{ab}(y)=\langle z_y^2\bar z_a\bar z_b\rangle,\quad
 g(r)=G(re_1),\quad k(r)=K(re_1),\\
 X_R=\sum_{Q_R}G,\qquad \mathcal B_R=\sum_{Q_R}G^2,\qquad
 \mathcal K_R=\sum_{Q_R}K .
 \end{gathered}
$$
所有全格自旋矩先固定点位取自由盒穷竭极限。以下没有 Wick 分解假设。结论为
$$
 \boxed{\qquad \mathcal B_R\mathcal K_R\ge c\,\log^2(2+R) .\qquad}       \tag{1}
$$
例如若 $\mathcal K_R\le C(\log R)^{1-\xi}$ 沿某列成立，$0<\xi<1$，则同列 $\mathcal B_R\gtrsim (\log R)^{1+\xi}$。[此前的混合估计](mixedbubble.md)给出了超过 $1+\xi/3$ 次对数的小阶改进。下面的证明把浅层吸收和荷二一访放在同一个估计中。

## 逐尺度形式

采用[平滑荷比](bubblecomparison.md)的记号。固定 $\eta=1/1024$，$\delta=1/32768$。置
$$
 \begin{aligned}
 a_i&=2^{3i/2}g(2^i),& A_i&=2^{-3i/2}X_{2^i},&
 v_i&=2^{3i/2}\sqrt{k(2^i)},\\
 L_i&=\max_{0\le j\le i}2^{-\eta(i-j)} A_j,&
 V_i&=\max_{0\le j\le i}2^{-\eta(i-j)} v_j,&
 Q_i^*&=V_i/L_i .
 \end{aligned}
$$
将证对每个整数 $i\ge0$ 都有
$$
                \boxed{\qquad A_i L_i Q^*_{\lfloor\delta i\rfloor}\ge c .\qquad}        \tag{2}
$$
下文常数仅依赖于固定模型和这些数值。特别地，对任意固定 $p>0$，
$$
 \sum_{i=0}^n (Q^*_{\lfloor\delta i\rfloor})^{-p/2}
                  \lesssim_p \sum_{i=0}^n A_i^p .                    \tag{3}
$$
这是 (2)、Cauchy–Schwarz 与 $\sum L_i^p\lesssim_p\sum A_i^p$ 的直接结果。相对于[全列比较 (1)](bubblecomparison.md)，负幂由 $p/4$ 提到 $p/2$，代价是只用到 $\lfloor\delta n\rfloor$ 层且未得小阶。

先推出 (1)。由[平滑荷比 (1)](chargeratio.md)，$Q_j^*\lesssim Q_i^*$ 对 $j\ge i$ 成立。按一范数、最大范数分壳和几何求和，
$$
 B_n:=\mathcal B_{2^n}\asymp\sum_{i\le n} A_i^2\asymp\sum_{i\le n} L_i^2,
 \qquad Y_n:=\mathcal K_{2^n}\asymp\sum_{i\le n}V_i^2
                        \gtrsim (Q_n^*)^2 B_n .
$$
取 $m=\lfloor\delta n/2\rfloor$，对 (3) 的 $p=2$ 只保留 $n/2\le i\le n$，得
$$
             B_n\gtrsim n/Q_m^*\gtrsim n\sqrt{B_m/Y_m}.
$$
因 $Y_n\ge Y_m$，$T_n=B_nY_n$ 满足 $T_n\ge c_0 n\sqrt{T_m}$。大 $n$ 有 $m\ge\delta n/4$，归纳得 $T_n\ge c_1 n^2$，只须取 $\sqrt{c_1}\le c_0\delta/4$ 并兼顾有限个初值。一般半径由单调性得到 (1)。

## 允许削弱的三次矩

记 $G^J,H^J$ 为有限自由图上相应的矩。设有限图耦合 $J'$ 在全格临界耦合以下，允许逐边削弱到零。以 $b$ 为远端，另一端为 $t$，$|t-b|\asymp R$。在该图上取两端各一枚第一色外腿的球面配对展开，除以真空配分，测度记为 $\mu^{J'}_{tb}$，质量 $G^{J'}_{tb}/2$。按[单链有序访问 (3)](orderhit.md)，令 $P_y$ 为开链在 $y$ 处的接合数除以 $2+2d_y$，其中 $d_y$ 为总接合数。对 $r=2^j\le R^{\delta}$，$S_r(t)=\{y:r\le |y-t|<2r\}$，有
$$
 \int P_y\,d\mu^{J'}_{tb}=H^{J'}_{tb}(y)/8,\qquad
 \int\left(\sum_{y\in S_r(t)}P_y\right)^3 d\mu^{J'}_{tb}
          \le C\,(X_R/R^3)r^{9/2}V_j^3 .                             \tag{4}
$$
常数另可依赖 $|t-b|/R$ 所在的固定紧区间 $[c,C]\subset(0,\infty)$，$R$ 充分大。若端点不连通则两式直接成立。

具体核对 (4) 的第二式。三个互距至少 $l=2^e$、直径至多 $r/64$ 的壳内标记 $x,y,z$，按[三标记 (10)](threemark.md)在同一开链上切三次并交替换色，积分 $\int P_xP_yP_z$ 至多为
$$
                  C\sum_{\rm 排列} C_{J'}(2x+2y-2z-t-b) .
$$
$C_{J'}$ 表示该图上的归一化 Fourier 矩。此时才用 Ginibre 把各项放大到未削弱的全格。按照[近腿 (7) 的证明](nearleg.md#保留混合链的总质量)，每项至多
$$
             C\,(X_R/R^3)l^{-9/2}(r/l)^{3\eta}V_j^3 .
$$
确实，所引三标记交换中，含 $b$ 的二点均至多 $C X_R/R^3$，仅剩的含 $b$ 的三点用[近腿 (1)](nearleg.md)已证的最终界，故该文的 $Z_j$ 可取常数。这里只用壳内各点与 $t$ 距离在 $[r,2r)$，壳的内外径相对于该文改动固定倍数，涉及 $V_{j+O(1)}\lesssim V_j$ 由 $k$ 不增即得。

为便于核对，取充分大的固定二次幂 $M$，将壳按边长 $s=M^h\le r/64$ 的格分割。记每格内的 $P_y$ 之和为 $U_E$，令 $F(s)=\sum_E\int U_E^3d\mu^{J'}_{tb}$。若按 $P_y/U_E$ 独立抽三点时，有至少一半概率某对距离小于 $l=s/M$，则某个直接子格的份额至少为 $1/162$。否则用上段的三标记界。格子数至多 $C(r/s)^3$，每格至多 $s^9$ 个三元组，故
$$
 F(s)\le C_1 F(s/M)+C_M(X_R/R^3)r^3s^{3/2}(r/s)^{3\eta}V_j^3 .
$$
$C_1$ 与 $M$ 无关。$F(1)\lesssim(X_R/R^3)r^3$ 由 $P_y\le1/2$ 及总质量上界得到。取 $C_1<M^{3/2-3\eta}$，用 $V_j\ge 2^{-\eta j}\sqrt{k(1)}$ 吸收底项，迭代至只余 $O_M(1)$ 格，得到 (4)。有界 $r$ 直接用总质量。

关键在于，若 $J'$ 随机且 $\mathbb E G^{J'}_{tb}\le C u X_R/R^3$，$0<u\le1$，则对图和配对一起用 Hölder，得
$$
 \mathbb E\sum_{y\in S_r(t)}H^{J'}_{tb}(y)
      \le C u^{2/3}(X_R/R^3)r^{3/2} V_j .                            \tag{5}
$$
三次矩用全格，另两份质量仍从削弱图取得。指数 $2/3$ 将使浅层的深度和收敛。

## 首次切开不损失平方根

采用[一臂带生存权的同号三角](shallowtriangle.md)的记号。普通链指有向流逐点均匀配对所得单份开链。$W_J$ 是[步列权 (3)](twotrail.md)，以真空配分为分母。给定 $0\le T_x\le1$，记 $J_T=\sqrt T J\sqrt T$，$T(\alpha)$ 为路径各次访问的 $T_x$ 之积。$N_T(u,v;y)$ 为 $u\to v$ 的普通链经过 $y$，且在首次到达 $y$ **以前**保留生存权的总质量。置
$$
 M_T(u,v;y)=\sum_{\alpha:u\to y,\ \xi:v\to y}
                           W_J(\alpha,\xi)T(\alpha) ,
$$
这里两枚 $y$ 标签的配法指定。若 $T_y=1$，则
$$
                    N_T(u,v;y)\le C M_T(u,v;y).                      \tag{6}
$$
事实上，切在首次 $y$，反读后段。若原步列在 $y$ 共出现 $k$ 次，新的第一臂在 $y$ 恰好出现一次，**第二臂在 $y$ 出现 $k$ 次**。映射单射，原权至多为新权乘 $e^{6\beta_\chi}(k+1)$，由步列权中仅 $y$ 的阶乘及真空比发生变化得出。先固定第一臂及其逐步删除标记。按[指定开链的删除](firstsurface.md#证明与精确余项)，第二臂在剩余图上是普通 $v\to y$ 链，另有只依赖第一臂和标记的两个端点因子。求和时可取第二臂全部步列。由[有源重数矩](twotrail.md#单点次数与访问概率)，在任意这类逐边削弱图上 $k+1$ 的平均有一致上界。保留第一臂的生存积并积分，再放松第一臂的首次限制，得 (6)。

## 选择辅助腿及两个截断距离

以下证 (2)。令 $R=2^i$，$\ell=\lfloor\delta i\rfloor$，$q=Q_\ell^*$。有 $q\gtrsim R^{-\delta}$，因为 $V_\ell\ge 2^{-\eta\ell}\sqrt{k(1)}$，而 $L_\ell\lesssim 2^{\ell/2}$ 由[临界红外上界](../infrared/scale.md)得到。

先排除 $L_i\ge R^{1/512}$ 的情形。由[临界反射下界 (12)](../sector/fold.md)分壳，
$$
 1\lesssim A_i\sum_{k=0}^i 2^{-k/2}a_{i-k}.
$$
因 $a_{i-k}\lesssim A_{i-k}\le\min(2^{3k/2}A_i,2^{\eta k}L_i)$，在 $2^{(3/2-\eta)k}=L_i/A_i$ 处分开几何和，有
$$
           1\lesssim A_i^{2-\theta}L_i^\theta,\qquad
                            \theta=1/(3/2-\eta).
$$
因此当 $L_i\ge R^{1/512}$ 时，$A_iL_i\gtrsim L_i^{(2-2\theta)/(2-\theta)}\ge R^{2/(5\cdot512)}$，已给 (2)。以下设 $L_i<R^{1/512}$。这就给出同一 $R$ 内的幂次上界
$$
       g(t)\le C t^{-3/2}R^{3/1024}\qquad(1\le t\le R) .             \tag{7}
$$
只须向下取最近二进数并用 $a_j\lesssim 2^{\eta(i-j)}L_i$。

选 $j\le\ell$ 达到 $L_\ell$ 的最大值，令 $r=2^j$。由定义 $L_j=A_j$，$V_j/A_j\le q$。又
$$
          G(p)\gtrsim X_r/r^3=A_j r^{-3/2}
                              \qquad(r\le |p|<2r).                  \tag{8}
$$
这是[纪录的固定倍率比较 (2)](conedrop.md#纪录处的轴差分)中的普通二点比较，所需纪录来自 $X_t/X_r\lesssim(t/r)^{3/2-\eta}$ 对 $t\le r$ 成立。该比较无需四点假设。也可在半径 $c r$ 截掉至多 $X_r/2$ 的质量，得 $g(\lfloor cr\rfloor)\gtrsim X_r/r^3$，再用半径 $cr/2$ 处的上界和轴向对数凸性推至 $6r$，有界 $r$ 调整常数。

取 $h=\lfloor R^{1/64}\rfloor$，$m=\lfloor R^{1/8}\rfloor$。对 (8) 的全部 $p$，在 $Q_h$ 的自由子图有
$$
                 G^{Q_h}(0,p)\ge G(p)/2 .                            \tag{9}
$$
确实，按[普通链首达分解 (4)](firstsurface.md)或[子图访问界](fartriangle.md#任意子图内的单点访问)，删去盒外所损失的二点至多是从零至 $p$ 的普通链到过 $\partial Q_h$ 的质量。对该面逐点用 $H_{0p}(x)\le G(x)G(x-p)$，和至多
$C h^2 g(\lfloor h/2\rfloor)^2\lesssim R^{-1/64+6/1024}$。而[临界下界 (2)](../infrared/scale.md)给 $G(p)\gtrsim r^{-2}\ge R^{-2\delta}$。这证明了 (9)，从而可以对整个辅助壳平均。

## 浅层的定量估计

在 $Q_{R/4}$ 的六个面各取三份独立[折叠参数](../sector/fold.md)，独立于一条从零到 $v$ 的普通链。先固定 $R$ 和充分远的 $v$，取各自由盒穷竭，随后送 $v$ 至无穷，最后才令 $i$ 增大。可取 $v=2^ne_1$，$n$ 沿 $a_n$ 的历史纪录趋于无穷。这样的纪录由[严格端点](strictendpoint.md)存在，并给 $X_{|v|}/|v|^3\lesssim G(v)$。于是 $G(v-y)\le C G(v)$ 对 $|y|\le 2R$ 一致成立。

固定镜面 $x_1=R/4$。记
$$
 D=\{y\in Q_{R/4}:d\le R/4-y_1<2d\},\quad
 u=d/R,\quad a=X_R/R^3,\quad B_d=ua ,
$$
其中 $d$ 二进且 $R^{1/2}\le d\le R/128$。面上三份参数中先留下两份，乘积记为 $T$，面及外侧取零。$J$ 为普通链所在自由盒的原耦合。下文每个带盒上极限的式子先固定所有点位，折叠盒够大以覆盖链盒。将证
$$
 \limsup_{\rm box}\sum_{y\in D}\mathbb E N_T(0,v;y)
                 \lesssim |D|\,a G(v) u^{2/3}q .                     \tag{10}
$$
由[浅层差分 (8)](shallowtriangle.md#浅层平均)，任一份或两份的乘积 $T'$ 都满足
$$
     \limsup_{\rm box}\mathbb E G^{J_{T'}}_{0x}\lesssim B_d
                       \qquad(\operatorname{dist}_\infty(x,D)\le 2m).
                                                                         \tag{11}
$$
这里仅用被测点深度在 $[d/2,3d]$、横向坐标至多 $R/2$。具体地在两端各走一步，保留邻点的生存因子，再用一份折叠将均值控制于镜像差，其上界为 $C(d/R)g(\lfloor R/32\rfloor)\le C B_d$。

称 $y+Q_m$ 内两份参数均恒一为好事件。坏事件上去掉出问题的一份，另一份用[入边切开 (4)](stopcluster.md)与 (11) 保留生存。按[触面概率 (5)](../sector/residue/fold-moment.md)和独立性，每个 $y$ 的坏事件代价至多
$$
             C m^3 g(\lfloor d/2\rfloor) B_dG(v)
                          \lesssim R^{-1/8} B_dG(v).
$$
末步只用 $g(t)\lesssim1/t$。在好事件上应用 (6)，再在 $M_T$ 中让两臂从首次进入 $y+Q_h$ 后都留在 $y+Q_m$。按[两臂留盒估计](shallowtriangle.md#浅层平均)，每点丢失至多
$$
 C h^3 m^2 g(\lfloor m/2\rfloor)^2 B_dG(v)\lesssim R^{-1/16}B_dG(v).
$$
明确地，违例臂反读时从 $y$ 经 $y+\partial Q_m$ 的一点再到 $y+Q_h$ 的一点，两次首次抵达的切开上界为两个 $g(\lfloor m/2\rfloor)$ 及最后一条腿的二点。前两个位置分别有 $O(m^2), O(h^3)$ 种选择。按[单臂事件 (4)](shallowtriangle.md)先控制另一臂，两腿分别在 $J_T$ 和 $J$ 中，故 (11) 可用于含零的那条腿。最后用 (7)。上面两个误差均满足 (10) 所需的界。

记 $t=y+p$。按[一臂生存三角 (6)](shallowtriangle.md#保留第一臂的生存权)，好事件上留下的总质量对每个 $r\le |p|<2r$ 至多
$$
           \frac{C}{G(p)}
        \left[H^{J_T}_{0t}(y)G^J_{vy}
                      +G^{J_T}_{0y}H^J_{vt}(y)\right] .              \tag{12}
$$
所引证明中 $p,h,m$ 的条件恰是 $h>|p|+2$、$m>4h$ 及 (9)。两条外段走至首次进入 $y+Q_h$，余图在此内盒未削弱，故三角式分母仍至少为 $G(p)/2$。在两个乘积项中按不同次序拼回外段，常数不依赖这些半径。

去掉好事件指示，对 $p$ 作等权平均。第二项由[近腿 (1)](nearleg.md)有 $H^J_{vt}(y)\le C G(v)r^{-3/2}V_j$，故用 (8)、(11) 得其平均至多 $C B_dG(v)q$。对第一项交换 $y,t$ 的求和次序。此时 $t$ 在 $D$ 的 $2r$ 加厚内，至多 $C|D|$ 种取值，$|t|\asymp R$。给定 $t$，用 (11) 于 $t$，再用 (5) 于 $J'=J_T,b=0$，得到
$$
 \limsup_{\rm box}\mathbb E\sum_{y\in S_r(t)} H^{J_T}_{0t}(y)
                                \lesssim u^{2/3}a r^{3/2} V_j .
$$
因 $p$ 的个数与 $r^3$ 可比，结合 (8)，第一项对 $p$ 平均后在 $y\in D$ 的总和至多
$$
       C |D| G(v)u^{2/3}a \frac{r^{3/2}V_j}{r^3 A_j r^{-3/2}}
          \le C |D| G(v)u^{2/3}a q .
$$
这就证明了 (10)。

## 六面求和

沿普通链每次到点独立试验所有生存参数，至迟到达面上必有一次失败。按[首次失败分解](shallowtriangle.md#浅层平均)，若第一份导致首停于 $y$，则 $y$ 在该份触面集内，且同面另两份在首次到达 $y$ 前均生存。前一事件概率至多 $2g(2d)$，与链及另外两份独立。故 (10) 给每个深度组的首停概率上极限至多
$$
           C g(d) R^2 d\,u^{2/3} a q
                = C A_i q\, 2^{-k/6}a_{i-k},\qquad d=2^{i-k}.
$$
由 $a_{i-k}\lesssim 2^{\eta k}L_i$，这些项之和至多 $C A_i L_i q$。

对于 $1\le d<R^{1/2}$，在首次入边保留一份生存，用 (11) 的同一镜像差界，得上界 $C A_i 2^{-k/2}a_{i-k}$。面上按 $d=1$ 合并，常数吸收 $1/g(1)$。此处 (11) 只需在入边前点使用，深度至多 $2d+1$。因 $k>i/2$，总和至多 $C A_i L_i R^{-(1/2-\eta)/2}\lesssim A_i L_i q$。

余下深度均至少 $R/128$，触面概率至多 $Ca$。直接去掉两份生存，从零到 $v$ 的访问概率是 $H_{0v}(y)/G(v)$。由[近腿 (1)](nearleg.md)在全部内壳求和，含起点在内至多 $C R^{3/2}V_i$，见[混合下界 (3)](mixedbubble.md)。因此深部至多 $C A_i V_i\lesssim A_i L_i q$，末步用 $Q_i^*\lesssim Q_\ell^*$。六个面每面三份只改变常数。总概率为一，得 (2)，有界半径由严格正性处理。

临界性用于反射下界、滑动红外与全格二点下界，以及平滑荷比、近腿等研究稿输入。特别是 (7) 由同一半径内的分支选择得到，未预设临界指数。由[零融合](../xy-threshold/zero.md)还知 $\mathcal K_R=o(\mathcal B_R)$。这些结论仍允许 $\mathcal B_R$ 与 $\mathcal K_R$ 都为次幂增长，尚缺 $\mathcal B_R\lesssim X_R^2/R^3$ 或能推出非高斯子列的替代估计。
