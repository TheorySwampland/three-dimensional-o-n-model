# 两次相遇之间的访问长度与逐壳荷二代价

取三维最近邻零场铁磁 XY，$\beta=\beta_\chi$，先取自由盒热力学极限。沿用[两根远腿](crossgap.md)的 $G,K,H,X,a,b,V,Q_R$，固定 $0<\eta<1/2$。记
$$
 D_l=l^3 a_l^2,\quad Y_R=\sum_{u\in Q_R}K(u),\quad
 U_l=\min\{V_{\lfloor\log_2 l\rfloor}^{\,2},D_l\},\quad
 W_l=l^3 k(\lfloor l/64\rfloor).
$$
取 $M=\sum f_u z_u$，$f\ge0$ 支撑在 $Q_R$，$\langle |M|^2\rangle=1$，$\|f\|_\infty\le C_0/(R^3\sqrt{a_R})$。写 $H_M(x)=\langle M^2\bar z_x^2\rangle$ 和 $P=\sum_{Q_R}H_M(x)^2$。

在有限自由盒内按本盒方差定标。在[相遇实验](encounter.md)中，两份独立流分别有源 $a-b,c-e$，四端分别按 $f$ 乘权。在红减蓝方向逐点均匀配对，得到两条开迹。对 $x,z\in Q_R$，$r=|x-z|\ge3$，各在两条开迹上选一处位于 $x$ 的接合和一处位于 $z$ 的接合。枚举所有四个接合的选择 $\pi$，允许开迹重访。对每个 $\pi$，令 $L_i(\pi)$ 为第 $i$ 条开迹严格介于所选两处之间的接合中落在
$$
 A_{xz}=\{y:r/3\le |y-x|\le 2r/3\}
$$
的个数，计重数。不限制两路端头的连接方式。

## 带长度权的二阶矩

对二次幂 $l\le 2R$，壳 $\mathcal D_l$ 取上述点对中 $l\le r<2l$ 的部分。则
$$
 \boxed{\quad
 \limsup_{\rm vol}\sum_{(x,z)\in\mathcal D_l}
 \mathbb E\sum_\pi\frac{L_1(\pi)L_2(\pi)}{X_r^2}
 \le C\left[P W_l+D_R\frac{U_l^2}{D_l}\right].
 \quad}                                                            \tag{1}
$$
特别地，对全体 $r\ge3$ 求和，右端可取 $C D_R Y_R$。常数只依赖 $C_0,\eta$ 与固定模型。这里把[共同门 (4)–(6)](midgate.md)的普通平方泡图换成荷二和，同时去掉[两种长度 (1)](lengthcharge.md)对两条二点函数和两个指数的假设。式 (1) 保留混合配对项中 $U_l/D_l$ 的额外因子。即使没有该因子，$D_R Y_R$ 也可能比 $D_R\sum_{Q_R}G^2$ 小。

## 证明

先给出允许计入全部接合和全部端头连接的[中间标记式 (2)](midgate.md)。在两条开段上各选一个环内接合，分别记为 $y,w$，两者允许重合。每路都按给定次序切开三个接合。保持和方向不变，把差方向四个磁端都转为正，在 $x,z$ 各接四个负端，在 $y,w$ 各接两个正端。每路切口按负、正、负出现，所以每个切段均可按要求定向，不依赖端头间原来的连接。新增端有标签，记录各段次序与原方向，逆像数受绝对常数控制。若一处共切 $j$ 个接合，原来有 $m$ 对，则输入权除输出权有因子 $(m+j)!/m!$。此处 $j\le2$。输出两份源的总正荷各不超过四，利用[固定荷下的边重数矩](twotrail.md#单点次数与访问概率)及 Hölder，这些至多四处的因子之积在输出源下有统一的一阶矩界。因而
$$
 \limsup_{\rm vol}\mathbb E\sum_\pi L_1(\pi)L_2(\pi)
 \le C\sum_{y,w\in A_{xz}}
       \langle M^2 z_y z_w \bar z_x^2\bar z_z^2\rangle^2 .              \tag{2}
$$
这里先固定 $R$ 和所有标记，有限盒归一常数收敛后只出现全空间的矩。该式没有在同一位置选取不同接合时额外假设独立性。

令 $m_l=\min(b_l,a_l)$。对 $p=x,z$ 和 $y,w\in A_{xz}$，两个距离 $|p-y|,|p-w|$ 均在 $[l/3,4l]$。由[逐腿反射 (1)](pointmirror.md)及临界位置比较 $g(l)\le C a_l$，
$$
 H_{yw}(p)\le C a_l\sqrt{k(\lfloor l/64\rfloor)}.
$$
由[两根远腿 (1)](crossgap.md)，平移后把磁腿扩至半径 $8R$，得到
$$
 \sum_u f_u H_{uy}(p)\le C\sqrt{a_R}\,b_l .
$$
这一步只要 $X_{8R}\le C X_R$。另一界用 $H_{uy}(p)\le G_{up}G_{yp}$ 与 $\sum f_u G_{up}\le C\sqrt{a_R}$，故右端可换成 $C\sqrt{a_R}\,m_l$。

将 (2) 中的两枚负双荷分别与四根正腿作[负端拆分](chargestar.md)。若两个磁腿同去一处，剩下一处付 $H_{yw}$。若两个磁腿分开，则各付一次刚才的混合估计。因此
$$
 \langle M^2 z_y z_w \bar z_x^2\bar z_z^2\rangle
 \le C\left[(H_M(x)+H_M(z))a_l\sqrt{k(\lfloor l/64\rfloor)}
                    + a_R m_l^2\right].
$$
平方后在 (2) 求和，两标记至多 $C l^6$ 种，除以 $X_r^2\asymp l^6 a_l^2$。每个 $x$ 可配 $O(l^3)$ 个 $z$，每个 $z$ 也同样。故整壳至多
$$
 C P l^3 k(\lfloor l/64\rfloor)
        + C R^3 l^3 a_R^2 m_l^4/a_l^2,
$$
即为 (1)。

最后 $P\le C D_R$ 由 $H_M(x)\le(\sum f_uG_{ux})^2$。又 $U_l^2/D_l\le U_l\le V_{i(l)}^2$。由[近腿一访 (2) 的壳求和](nearleg.md)及位置比较，$\sum_{l=1,2,4,\ldots\le2R}(W_l+V_{i(l)}^2)\le C Y_R$。临界性用于上述远腿估计与位置比较，不要求普通二点或荷二二点的幂律存在。

例如，若 $G(x)\le C(1+|x|)^{-3/2}$，则 $D_R\le C$，且由 $K\le G^2$ 得 $Y_R\le C\log(2R)$。对任意固定 $c>0$，只计 $L_1(\pi)L_2(\pi)\ge c X_r^2$ 的相遇对，期望总数至多 $C_c\log(2R)$。在这个例子中仅用普通平方泡图也能得到相同的对数。即使如此，短于该条件的两段仍可能承担主要贡献。这里没有去掉长度权，未证无权二阶矩的相同上界，也未得非高斯性。
