# 两根远腿下的三标记和单链访问的局部聚集

三维最近邻零场铁磁 XY，$z_x=e^{\mathrm i\theta_x}$。在
$\beta_\chi=\inf\{\beta>0:\sum_x\langle s_0\cdot s_x\rangle_{\beta,\mathrm{free}}=\infty\}$
取全空间自由极限。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，距离用最大范数。置
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,
 \quad H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,
 \quad X_R=\sum_{Q_R}G,\quad a_R=X_R/R^3 .
$$
$G_{xy}=G(x-y)$，$K_{xy}=K(x-y)$，$g(r),k(r)$ 为相应轴值。固定 $0<\eta<1/2$，对 $l\ge1$ 定义
$$
 i(l)=\lfloor\log_2 l\rfloor,\qquad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)}\sqrt{2^{3j} k(2^j)},\qquad
 b_l=l^{-3/2}V_{i(l)},\qquad B_l=l^3 b_l .
$$
下文允许常数依赖 $\eta$ 和固定模型，允许将 $l$ 改为固定倍率。由 $k$ 不增，对 $1\le l\le r$，
$$
 b_r\le C b_l,\quad b_l\le C(r/l)^{3/2+\eta}b_r,\quad
 B_l\le C(l/r)^{3/2-\eta} B_r,\qquad \sqrt{k(\lfloor l/8\rfloor)}\le C b_l .
$$

## 结论

对 $R\ge1$ 及 $1\le |u|\le R$，有
$$
 \boxed{\quad \sum_{v\in Q_R}H_{uv}(0)\le C X_R b_{|u|}.\quad}       \tag{1}
$$
直接求和[近腿一访 (1)](nearleg.md)会在远端产生 $\sum_{2^j\le R}X_{2^j}$，这里保留了实际总质量 $X_R$。

令 $f$ 是 $Q_R$ 上等权窗，$M=\sum f_x z_x$ 归一为 $\langle |M|^2\rangle=1$。取[单链配对](orderhit.md)中按 $f_u f_v$ 混合的两个第一色外端，除以总质量 $1/2$。在点 $x$ 处，$L_x$ 是唯一开放链经过的接合数，$d_x$ 是全部接合数。令
$$
 P_x=\frac{L_x}{2+2d_x},\qquad T_D=\sum_{x\in D\cap Q_R}P_x,\qquad
 \Xi_R(r)=\frac{b_R}{b_r}+\min\{1,a_R/g(3r)\}.
$$
先在有限自由盒上用该盒方差归一。以下链估计的期望表示固定 $R$、给定各点和各盒后，有限体积期望的上极限。对每个格点立方体 $D$，边长 $1\le r\le R$，有
$$
 \boxed{\begin{aligned}
 \mathbb E T_D^3&\le C B_r^3\Xi_R(r),\\
 \mathbb E\sum_{x,y\in Q_R:\ |x-y|\le r} P_xP_y
 &\le C B_R^2(r/R)^{3/4}
       (V_{i(r)}/V_{i(R)})^{3/2}\sqrt{\Xi_R(r)} .
 \end{aligned}}                                                   \tag{2}
$$
第二行至多为 $C B_R^2(r/R)^{3/4-3\eta/2}$。例如在附加双边比较 $g(l)\asymp (1+l)^{-s}$、$k(l)\asymp(1+l)^{-3}$，$1\le s\le3/2$ 下，其中的幂可取 $3/4+s/2$。主估计 (1)、(2) 不要求幂律或内壳的正则增长。

作为应用，令 $0\le w_x\le1$ 支撑在 $Q_R$，$Q=\sum w_x z_x^2$，$A=\langle M^2\bar Q\rangle/2$，$d=1-\langle |M|^4\rangle/2$。有
$$
 \boxed{\quad
 0\le A^2-\frac{\langle M^4\bar Q^2\rangle}{24}
       \le C B_R^2 d^{2/5}.\quad}                                   \tag{3}
$$
这里去掉了[当前壳重配估计](shellmark.md)对 $X$ 和 $k$ 两个序列的尺度要求，改用单向包络 $V$，保留一个固定的亏损幂。

## 先对远腿求和

使用[近腿估计 (1) 和 (8)](nearleg.md)以及[三标记](threemark.md)中列明的反射、交换与配对输入。临界性在这里用于位置上界 $g(l)\le C a_l$、固定倍率 $a_{cl}\asymp_c a_l$ 和近腿估计。所有自旋矩取全空间值，换色和标记操作先在有限自由盒内实施。

令
$$
 Z_i=\max\left(1,\sup_{1\le |u|<2^{i+1},\ R\ge |u|}
 \frac{\sum_{v\in Q_R}H_{uv}(0)}{X_R b_{|u|}}\right).
$$
由 $H_{uv}(0)\le G(u)G(v)$ 知每个 $Z_i$ 有限。取 $r=2^i\le |u|<2r$。固定小 $r$ 用这一普通配对即可。$|v|<64r$ 的贡献至多 $C X_r b_r$。确实，[近腿估计](nearleg.md)给每项至多 $C a_r b_{\max(1,\min(r,|v|))}$，按壳求和并用 $B_l/B_r$ 的正幂界即得。

对 $64r\le |v|\le R$，取 $D_r=\{y:r/8\le|y|<r/4\}$。由[近端三角式 (3)](nearleg.md)在放大远腿前的一步，
$$
 H_{uv}(0)\le C G(v)b_r+2 H_{-y,v}(0) .
$$
这是因为 $G(-y)\ge G(u)$ 且 $H_{u,-y}(0)\le C b_r\sqrt{G(u)G(-y)}$。故只需证明
$$
 \frac{1}{|D_r|X_R}\sum_{y\in D_r}\sum_{32r\le|v|\le2R}H_{0v}(y)
       \le C b_r Z_i^{1/3}.                                        \tag{4}
$$
此处已平移 $y$ 并扩大远腿区域。

令 $\mu_{0v}$ 是固定两个第一色外端 $0,v$ 的单链测度，只除以真空配分函数。对上述远腿求和后除以 $X_R$，得测度 $\nu$。极限总质量至多 $C$，又 $\int P_y\,d\mu_{0v}=H_{0v}(y)/8$。对 $D_r$ 内直径不超过 $r/64$、互距至少 $l$ 的三个标记 $x,y,z$，有
$$
 \limsup_{\rm vol}\int P_xP_yP_z\,d\nu\le C b_l^3 Z_i .             \tag{5}
$$
为见此，在[三标记 (7)、(10)](threemark.md)中只把 $g_R$ 当作 $G(p-v)$ 的公共上界，取为 $\max_{p\in\{0,x,y,z\}}G(p-v)$。逐个 $v$ 的上界为常数乘
$$
 b_l^2\left[b_l \sum_p G(p-v)+\sum_{p\ne q} H_{pv}(q)\right],
$$
第二个和取 $q$ 为任一标记、$p$ 为原点或另一标记。对 $v$ 求和后第一项括号内至多 $C b_l X_R$。第二项平移 $q$ 到零，用 $l\le |p-q|\le r/2$ 和 $X_{3R}\le C X_R$，至多付 $C b_l Z_i X_R$。这证明 (5)。

下文共用如下分格推论。在边长 $s$ 的一格中取非负质量 $P_x\le1$，也可只在格内某集合上取值，测度总质量的上极限一致有界。若对所有互距至少 $l$ 的三点有三次乘积积分上界 $C b_l^3 F$，$1\le l\le s$，且单点三次积分至多 $CF$，则整格总质量的三次积分至多 $C B_s^3 F$。先设 $s$ 是大二次幂 $L$ 的整数幂，按 $L$ 进嵌套分格。对一格内按质量独立抽取三点，若两两距离至少子格边长的概率不到一半，则某子格至少占总质量的 $1/162$，由三对求并及每子格至多接触 $27$ 个邻格得出。否则总质量立方至多为合格乘积和的两倍。因此直接子格立方和的递推系数为绝对常数 $C_1$，单格合格项积分至多 $C_L B_s^3 F$。选择 $L$ 使
$C_1 L^3 (B_{s/L}/B_s)^3\le C C_1 L^{-3/2+3\eta}<1/2$，归纳即得。一般边长用不超过它的最大 $L$ 幂格覆盖，只需 $O_L(1)$ 格，每格取原集合交集。

把 $D_r$ 切成有界多个直径不超过 $r/64$ 的格，用 (5) 和上述推论，常数 $F=Z_i\ge1$。Hölder 即给 (4)。于是编号不超过 $i$ 的每层均满足 $Z_i\le C(1+Z_i^{1/3})$ 所需的相同上界，证得 (1)。

## 两根外腿都在格外

在边长不超过 $r$ 的格 $D$ 内取三个互距至少 $l$ 的点 $x,y,z$，设它们的直径为 $h$。这一步限制两个外端 $u,v$ 到三个标记的距离均至少 $4h$，此事件记作 $E$。证明
$$
 \mathbb E[1_E P_xP_yP_z]\le C b_l^3 \Xi_R(r).                       \tag{6}
$$
与 (5) 同样，沿链切开三处接合并交替换色，只需对 $C(2x+2y-2z-u-v)$ 及标记的排列求上界。这里 $C(P)=\langle z^P\rangle$，点名在表内表示一单位正荷。置 $A_0=G_{xz},\ D_0=G_{yz}$，两者都至少 $g(3r)$，每个标记到任一外端的二点均不超过三标记间任一二点。用[三标记 (7) 的首次交换](threemark.md)，再对余下的六点用[逐腿反射 (7)](pointmirror.md)，得到以下上界，另加 $u,v$ 互换项，
$$
 \begin{aligned}
 &K_{xz}H_{uv}(y)+\frac{K_{xz}}{A_0} H_{uz}(y)G_{xv}\\
 &\quad+\frac{H_{zv}(x)}{A_0}\left[
 K_{yz}G_{xu}+\frac{K_{yz}}{D_0}G_{yu} A_0
             +\frac{H_{zu}(y)H_{yx}(z)}{D_0}\right].
 \end{aligned}                                                      \tag{7}
$$
具体地，首交换的另一份流取 $x-z$，从 $x$ 出发，终端为 $z,v,u$。到 $z$ 时从剩余的 $x+2y-z-u-v$ 抽出 $2y$ 的两个伙伴，得到首行及对称项。到 $v$ 时余下 $2y-2z+x-u$，乘 $G_{yz}$ 后交换并用普通四点上界即得方括号。到 $u$ 同理。

写 $\sum f_u$ 表示对相应外端的加权求和。由窗方差、(1) 与[同窗估计 (8)](nearleg.md)，对标记 $p\ne q$ 有
$$
 \sum_u f_u\asymp a_R^{-1/2},\qquad
 \sum_u f_u G_{pu}\le C\sqrt{a_R},\qquad
 \sum_u f_u H_{qu}(p)\le C b_l\sqrt{a_R},\qquad
 \sum_{u,v}f_uf_v H_{uv}(p)\le C b_R .
$$
第三项平移 $p$ 后用 $X_{2R}\le C X_R$。于是 (7) 首项付 $C b_l^2 b_R$。其余各含 $K$ 的项均为 $K$ 乘一组三点，再乘外腿二点除以某一标记间二点。这个比在事件 $E$ 上至多一，求和也可保留分母 $g(3r)$，取小后付 $C b_l^3\min(1,a_R/g(3r))$。

最后的三组三点中，$H_{yx}(z)\le C b_l\sqrt{A_0D_0}$，故求和后至多 $C b_l^3 a_R/g(3r)$。另一上界用
$H_{zv}(x)\le C b_l\sqrt{A_0G_{xv}}$、
$H_{zu}(y)\le C b_l\sqrt{D_0G_{yu}}$
消掉两个分母。由 $\sum_v f_v\sqrt{G_{xv}}\le C$ 得 $C b_l^3$。这就证明 (6)。

## 逐级处理含端点的格子

固定原格 $D$，先设 $r$ 为二次幂。逐样本把距任一外端小于本格边长四倍的格叫作近格。若 $D$ 不是近格就保留它，否则八等分，只继续细分近格，直到边长一。保留首批离开近格的各格和最后仍属近格的单点。各层近格数至多一个绝对常数，因为只有两个外端，所以每一层的保留格数也一致有界。

对任一候选格 $F$，边长 $s\le r$。若它被保留且不是近格，则 (6) 对其中所有互异三点均可用，上界中的 $\Xi_R(r)$ 固定不变。又单点 $\mathbb E P_x^3\le \mathbb E P_x\le C b_R\le C\Xi_R(r)$，因为 $b_r$ 一致有界。用前述分格推论，乘上保留事件的指示后，$T_F^3$ 的积分至多 $C B_s^3\Xi_R(r)$。末层的近格同样成立。注意每一层**候选**格有 $(r/s)^3$ 个，不能用样本中保留格的个数代替它。先在样本内用保留格数控制该层总量的立方，再对所有候选格求和，最后用三范数三角不等式，有
$$
 (\mathbb E T_D^3)^{1/3}\le C \Xi_R(r)^{1/3}
    \sum_{s=r,r/2,\ldots,1}(r/s) B_s
 \le C \Xi_R(r)^{1/3} B_r .
$$
末式用 $3/2-\eta>1$。一般 $r$ 可用不超过 $r$ 的最大二次幂格覆盖，依然在 (6) 使用原 $r$。这证明 (2) 第一式。

把 $Q_R$ 按边长 $r$ 分格，距离不超过 $r$ 的两个点在相同或相邻格。逐样本近对总量至多 $27\sum_D T_D^2$。由 $\mathbb E T_D\le C r^3 b_R$，Cauchy–Schwarz 给出总期望至多
$$
 C (R/r)^3 (r^3 b_R B_r^3\Xi_R(r))^{1/2}.
$$
化简得 (2) 余下结论。所有分格和均在固定尺度上有限。

## 同号重配

沿用[两链重配 (3)–(6)](rejoining.md)。单链披露的随机份额 $p_x\in[0,1]$ 在给定配对图后各点独立，均值 $L_x/(1+d_x)=2P_x$。对 $Z=\sum w_x p_x$，由 (2) 取 $r=R$、有界个格覆盖，以及 $p_x^j\le p_x$ 分别处理三个不同位置、两个位置及一个位置，得
$$
 \|Z\|_3\le C B_R,\qquad A=\mathbb E Z\le C B_R .
$$
这里 $B_R\ge c$。对任意整数 $n\ge2$，$n^2d<1$ 时，所引 (6) 在有限图中取 $p=3$ 再过自由极限，得
$$
 0\le A^2-\langle M^4\bar Q^2\rangle/24
 \le C B_R^2\big[(nd)^{2/3}+1/n\big].
$$
小正 $d$ 取 $n=\lfloor d^{-2/5}/2\rfloor$，$d=0$ 时先固定 $n$ 过极限再送 $n\to\infty$，其余情况用 $A^2$ 即得 (3)。

(2) 控制一条链的近距离二访，(3) 控制不同链各取一处标记后的重配亏损。将两条独立链的二访概率逐点相乘再求和，还需要空间上的平方可和估计。此处尚不能在临界荷二壳的边界情形排除相遇集中，未证明严格的荷二增长幂、非高斯性或固定端刚度上界。
