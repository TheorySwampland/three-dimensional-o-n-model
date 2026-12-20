# 用四点的行列式下界跨越任意间距的纪录

三维最近邻零场铁磁 XY，取 $\beta=\beta_\chi$ 的自由盒热力学极限，$z_x=e^{\mathrm i\theta_x}$。记 $G(x)=\langle z_0\bar z_x\rangle$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，轴值为 $g(r)=G(re_1)$、$k(r)=K(re_1)$。令 $|x|=|x|_\infty$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$X_R=\sum_{Q_R} G$，$a_R=X_R/R^3$。

## 结论

不假设普通二点或荷二二点的尺度增长、倍增或指数存在。若按方差定标的磁场的每个子列极限的四点都满足 Wick 分解，则
$$
 \boxed{\qquad \limsup_{R\to\infty}\frac{\log X_R}{\log R}
                 \le \frac53 .\qquad}                              \tag{1}
$$
特别地，$G(x)\le C_\epsilon (1+|x|)^{-4/3+\epsilon}$ 对每个 $\epsilon>0$ 成立。反过来，只要 $\limsup \log X_R/\log R>5/3$，便存在非高斯重构子列。

[远端传递](outerleg.md)在普通二点有统一下增长时将右端降到 $3/2$，[纪录跳跃](recordjump.md)在荷二和至多对数时也降到 $3/2$。这里同时去掉这两个前提。核心是对两个尺度 $r<s$，即使它们之间的普通二点质量几乎不再增加，也能在传递时只付一次 $r/s$。紧接着的普通二点增长受到滑动红外界限制，因而能把所有长距离传递的总代价计入指数预算。

## 纪录处的轴差分

固定 $0<\rho<1$。称二进指标 $i$ 为纪录，如果
$$
                 2^{-\rho i}X_{2^i}=\max_{0\le l\le i}
                                      2^{-\rho l}X_{2^l}.
$$
以下常数可依赖 $\rho$ 和固定模型，不依赖纪录、纪录间距。记 $s=2^j$ 为任意纪录半径，由定义和向上取整有
$X_l/X_s\le C(l/s)^\rho$（$1\le l\le s$）。由[位置比较](../infrared/scale.md)和[单尺度下界 (3)](localcost.md)中普通二点的证明，对每组固定 $0<c_1<C_1<\infty$ 有
$$
             G(v)\asymp_{c_1,C_1} a_s
                 \quad(c_1s\le |v|\le C_1s).                       \tag{2}
$$
另外 $a_d\le C(s/d)a_s$ 对所有 $d\ge s$ 成立，$a_s$ 在固定倍率内可比，这两条无须任何纪录。

写 $\nabla_1^- G(t,h)=G((t-1,h))-G((t,h))$，$h\in\mathbb Z^2$。对充分大的纪录半径 $s$，存在 $\delta>0$、$c>0$，使
$$
 \nabla_1^- G(t,h)\ge c\,a_s/s
      \qquad(s/4\le t\le 2s,\ |h|_\infty\le 2\delta s).             \tag{3}
$$
先在轴上，由[单点预测 (6)](../continuity/prediction.md)取大固定整数 $B$ 使 $g(Bt)\le g(t)/2$。轴值凸性和 (2) 给
$g(t-1)-g(t)\ge g(t)/(2(B-1)t)\ge c_0 a_s/s$。

离轴的误差由[联合谱锥](../ward/flux/cone.md)给出。具体地，取单点自旋的正转移和两个横向平移的联合谱测度 $\nu$，有
$G((t,h))=\int e^{-tE+\mathrm i p\cdot h}\,d\nu(E,p)$，$|p|_\infty\le C E$，其中 $p$ 取主值，$t\ge1$。因此
$$
 \begin{aligned}
 |\nabla_1^-G(t,h)-\nabla_1^-G(t,0)|
 &\le C |h|_\infty\int e^{-(t-1)E} E^2\,d\nu\\
 &\le C |h|_\infty t^{-2}g(\lfloor t/2\rfloor)
 \le C' |h|_\infty a_s/s^2 .
 \end{aligned}
$$
取 $0<\delta<1/8$ 充分小，得 (3)。

## 一次行列式损失

固定末纪录 $n$，令 $D=2^n$，
$$
 \mathcal Y=\{y:-102D\le y_l\le -98D,\quad l=1,2,3\},\qquad
 S_r=\{u:r\le u_1<5r/4,\quad \delta r\le u_2,u_3< 2\delta r\}.
$$
只用充分大的二进半径，$|S_r|\asymp r^3$。取纪录 $i<j\le n$，写 $r=2^i,s=2^j$。在[带背景开迹](../switch/background.md)取背景 $0-y$，其中 $0$ 为原点的一枚正电荷，置
$$
 D^y_{uv}=\frac{\langle z_0 z_u\bar z_y\bar z_v\rangle}{G(y)},\qquad
 h_y(u)=\frac{D^y_{0u}}{G(u)} .
$$
则对任意 $y\in\mathcal Y,u\in S_r,v\in S_s$，
$$
                   D^y_{uv}\ge c(r/s)a_s .                         \tag{4}
$$

确实，[差方向交换 (3)](dipole.md)取两份物理源 $0-y,u-v$，差荷为 $0+v-y-u$，从原点出发只能到 $y$ 或 $u$。前一项为四点，后一项为交叉二点积，故
$$
 D^y_{uv}\ge G(v-u)-G(v)G(y-u)/G(y).
$$
交换 $y,v$ 还可将右端加绝对值。这是保留行列式的下界。由逐坐标单调，$G(y-u)\le G(y)$。又 $0<u_l\le v_l$ 对全部坐标成立，所以
$G(v-u)\ge G(v-u_1 e_1)$。把 (3) 从 $v_1-u_1$ 到 $v_1$ 逐步相加即得 (4)。坐标符号的选择同时控制了远端和壳上点对的误差，$D/s$ 无须有界。

令
$$
 p_r=\max\{p:\#\{u\in S_r:\min_{y\in\mathcal Y}h_y(u)\ge p\}
                    \ge |S_r|/2\},\qquad B_D=\sqrt{k(D/8)}/a_D .
$$
由[同号三角式 (3)](collisionlimit.md)、[逐腿反射 (1)](pointmirror.md)和 (2)，
$$
 h_y(u)\ge K(u)/(2G(u)^2),\quad
 |h_y(u)-h_{y'}(u)|\le C B_D,\quad p_D\le C B_D .                   \tag{5}
$$
所以每个固定且充分大的 $r$ 都有与末纪录无关的 $p_r$ 正下界。

对任意上述两个纪录，无须高斯性，有
$$
                     p_s\ge c(r/s)p_r .                            \tag{6}
$$
实际上，固定 $v,y$，取定义 $p_r$ 的好点集 $S\subset S_r$，简记 $D'=D^y$。按[窗口二访 (3)](../switch/window.md)取 $\omega_u=\mathbf1_S(u)/D'_{0u}$，得
$$
 \left(\sum_{u\in S} D'_{uv}\right)^2
 \le 4D'_{0v}\sum_{w\in S}\frac{D'_{wv}}{D'_{0w}}
                              \sum_{u\in S}D'_{uw}
 \le C D'_{0v}\frac{r^3}{p_r}\sum_{w\in S}D'_{wv} .
$$
末步用 $D'_{0w}\ge c p_r a_r$，而复 Wick 上界给
$D'_{uw}\le G(w-u)+G(w)G(y-u)/G(y)\le G(w-u)+G(w)$，故列和至多 $C X_r$。**约去一次同一求和**，再用 (4) 和 $|S|\ge c r^3$，得到 $D'_{0v}\ge c p_r(r/s)a_s$。最后用 (2)，所有 $v,y$ 都满足所需下界，故得 (6)。这样避免了对 $r/s$ 取平方。

## 有界间距处用高斯四点

假设各极限的磁四点满足 Wick 分解。对任意固定正整数 $M$，当 $i<j\le n$ 为纪录，$i$ 超过只依赖 $M,\rho$ 和模型的门槛，且 $j-i\le M$ 时，
$$
                          p_s\ge c p_r-C B_D .                     \tag{7}
$$
这里 $c,C$ 与 $M$ 无关。为说明[远端传递 (7)](outerleg.md)对上述小盒的适用，取 $y_0=(-100D,-100D,-100D)$。由[同号插入 (1)](uniformtilt.md)和[临界磁场矩紧性](../os/field.md)，
$$
 \sum_{x,u',v'\in Q_{4s}}
 \left[
 G(y_0-x)G(v'-u')+G(v'-x)G(y_0-u')
     -\langle z_x z_{u'}\bar z_{y_0}\bar z_{v'}\rangle
 \right]=o(s^9 a_D a_s).
$$
取非负光滑磁窗覆盖 $Q_{4s}$，支撑于 $Q_{5s}$，方差归一后窗内权至少 $c s^{-3}a_s^{-1/2}$。它与远端的协方差至多 $C a_D/\sqrt{a_s}$。上式加窗权后受该协方差乘以 $2\sqrt d$ 控制，其中 $d$ 为磁窗四阶亏损，高斯假设使亏损趋零。去掉窗权时用方括号逐项非负。整个估计只用 $s,D$ 两处的 (2)。

限制为 $x\in Q_s,u'=x+u,v'=x+v$，其中 $u\in S_r,v\in S_s$。这些三元组的数量至少 $c 2^{-3M}s^9$。因 $G(y_0-x)G(v-u)\ge c a_D a_s$，平移后除相对数量 $o_M(1)$ 的三元组外，均有 $D^{y_0-x}_{uv}\ge c a_s$。故可固定 $x$ 使至少半数 $v$ 各有至少四分之三的 $u$ 合格。对这些 $v$ 使用 (6) 的二访计算，把 $S$ 改为好点与合格点的交集，仍有 $|S|\ge c r^3$。得到 $h_{y_0-x}(v)\ge c p_r$，再用 (5) 更换远端即得 (7)。

## 计算长步的总长度

若 (1) 失败，取 $1/6<\sigma<\limsup \log X_R/\log R-3/2$。令 $A_i=2^{-3i/2}X_{2^i}$。向上取整到二进半径，并取 $2^{-\sigma n} A_n$ 的向上纪录，得到一列满足 $A_n\ge2^{\sigma n}$ 的末纪录 $n$。这些指标对每个固定 $0<\rho<1$ 都是前述纪录。

固定 $\rho,M$，从超过 (7) 门槛的一个固定纪录出发，走到末纪录 $n$。每步若前方 $M$ 个指标内有纪录，就走到其中最远者，称为短步。若没有，就跳到下一个纪录，称为长步。相邻两步的总长度大于 $M$，所以步数至多 $2n/M+2$。记所有长步的总长度为 $L_n$。

短步用 (7)，长步用 (6)，将两式中固定的乘法系数减小到同一 $0<c\le1/2$。迭代时加性损失由几何级数控制，用 (5) 的首尾界得到
$$
                     c(M,\rho)c^{2n/M+2}2^{-L_n}\le C B_D .
$$
由[荷二增长判据](chargecriterion.md)得 $\sum_{Q_D}K=D^{o(1)}$。一范数球内按轴值从下比较，即有 $B_D\le 2^{o(n)}/A_n$。因此沿该末纪录列
$$
                 \sigma n\le L_n+C(\rho)n/M+o_{M,\rho}(n).          \tag{8}
$$

另一方面，短步 $i\to j$ 由滑动红外给
$\log_2(A_j/A_i)\le (j-i)/2+C$。在长步中，$j-1$ 尚未成为纪录，故 $X_{2^{j-1}}\le 2^{\rho(j-1-i)}X_{2^i}$。用一次固定倍率比较得
$\log_2(A_j/A_i)\le -(3/2-\rho)(j-i)+C$。对所有步相加，
$$
                 \sigma n\le n/2-(2-\rho)L_n+C n/M+O_{M,\rho}(1).
                                                                        \tag{9}
$$
合并 (8)、(9)，先令末纪录 $n\to\infty$，再令 $M\to\infty$，得 $(3-\rho)\sigma\le1/2$。最后令 $\rho\downarrow0$，与 $\sigma>1/6$ 矛盾。这就证明 (1)。由 $G(v)\le g(|v|)\le C a_{|v|}$ 得点态推论。

全部格点交换与背景开迹二访先在有限自由图进行，固定位置、尺度后过自由穷竭极限。临界性用于滑动红外界、磁场紧性、荷二增长判据和零磁化混合态的单点预测。没有使用普通二点的纯幂律。若 (1) 失败，按[重构](../os/field.md)与[四点判别](../os/gaussian.md)得到非高斯重构子列。这一结论仍留出 $3/2\le\limsup\log X_R/\log R\le 5/3$，没有排除其高斯性，也没有证明固定端刚度上界。

