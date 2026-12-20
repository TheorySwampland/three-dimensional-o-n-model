# 只用普通二点的增长，从一个远端逐壳传递到荷二

三维最近邻零场铁磁 XY，$z_x=e^{\mathrm i\theta_x}$，取磁化率阈值 $\beta_\chi$ 的自由态。距离为最大范数。写
$$
 G_{xy}=\langle z_x\bar z_y\rangle,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\quad
 g(R)=G_{0,Re_1},\quad k(R)=\langle z_0^2\bar z_{Re_1}^2\rangle,\quad
 q_R=\sqrt{k(R)}/g(R),\quad X_R=\sum_{v\in Q_R}G_{0v},
$$
其中 $Q_R=[-R,R]^3\cap\mathbb Z^3$。假设仅有某个 $\rho>0$ 和常数 $C_0$ 使
$$
 X_r/X_R\le C_0(r/R)^\rho\qquad(1\le r\le R).                       \tag{1}
$$

## 定理

若规范方差下每个磁场子列极限的四点满足 Wick 分解，那么对每个 $\epsilon>0$ 有
$$
 \boxed{\qquad q_R\ge c_\epsilon R^{-\epsilon},\qquad
 g(R)=R^{-3/2+o(1)},\qquad k(R)=R^{-3+o(1)}.\qquad}                 \tag{2}
$$
这里没有荷二二点的比较假设。特别地，由以下**只涉及普通二点和**的条件即可得到非高斯重构子列，
$$
 \boxed{\qquad \text{(1) 成立},\qquad
       \limsup_{R\to\infty}\frac{\log X_R}{\log R}>\frac32 .\qquad}   \tag{3}
$$
例如 $G_{0x}\asymp (1+|x|)^{-s}$，$1\le s<3/2$，即满足 (3)。这里不假设指数存在，也不要求所有大尺度上 $X_R$ 都快于 $R^{3/2}$。

证明的关键是始终保留一个远端。把 $\sqrt{k}$ 的问题转到背景开迹的一访核上，在内壳和外壳之间使用二访。每步的固定倍数 $T$ 可任意大，而损失与 $T$ 无关。直接用两个端点的一访乘积下界会多付一整个内壳二点因子。以下先选取用于给定 $\epsilon$ 的 $T$，再要求起点充分大。

## 临界输入与一个远端的相对 Wick 误差

由[位置比较](../infrared/scale.md)和 (1)，对每组固定 $0<c<C<\infty$，
$$
 G_{xy}\asymp_{c,C}g(s)\asymp X_s/s^3\qquad(cs\le |x-y|\le Cs).     \tag{4}
$$
确实 $g(|x-y|_1)\le G_{xy}\le g(|x-y|)$。由 (1) 可删去小固定倍率的内盒保留一半质量，故在该倍率上轴值至少为 $c' X_s/s^3$，更小一半处的轴值至多为常数倍的同一量。由轴向对数凸向外推即得。还用固定倍率 $X_{Cs}\le C'X_s$ 和临界[折叠下界 (2)](../os/reflection.md)。下文未注明的常数只依赖 (1) 的参数和模型。

令 $s\to\infty$，取 $|y_0|\ge 100s$，允许随 $s$ 移动。写
$$
 F(x,u;y,v)=\langle z_x z_u\bar z_y\bar z_v\rangle,\qquad
 \mathcal E(x,u;y,v)=G_{xy}G_{uv}+G_{xv}G_{uy}-F(x,u;y,v)\ge0 .
$$
不等式是[复 Wick 上界](../sector/matching.md)。有一致估计
$$
 \sum_{x,u,v\in Q_{4s}}\mathcal E(x,u;y_0,v)
                  =o\big(s^9 g(|y_0|) g(s)\big).                    \tag{5}
$$

为证 (5)，取一个非负光滑窗，在 $[-4,4]^3$ 上至少为一，支撑于 $[-5,5]^3$，将格点磁窗 $M=\sum f_i z_i$ 按方差一归一。由 (4)，窗内小盒上 $f_i\gtrsim s^{-3}g(s)^{-1/2}$，全窗有相应上界。由[磁场矩紧性](../os/field.md)和反设，$d=1-\langle |M|^4\rangle/2\to0$。由[固定同号插入 (1)](uniformtilt.md)取一枚 $y_0$ 标签，
$$
 0\le\sum_{x,u,v}f_x f_u f_v\mathcal E(x,u;y_0,v)
 \le 2\sqrt d\,\langle M\bar z_{y_0}\rangle
 \le C\sqrt d\,g(|y_0|)/\sqrt{g(s)} .
$$
逐项非负，故得到 (5)。这一步即使 $|y_0|/s$ 无界也有效。

## 一个带背景的传递量

固定大整数 $D$，令 $\mathcal Y=\{y:98D\le |y|\le102D\}$，$y_0=100D e_1$，
$$
 B_D=\sqrt{k(\lfloor D/8\rfloor)}/g(D).
$$
对 $y\in\mathcal Y$ 取[背景开迹](../switch/background.md)的荷 $0-y$，这里 $0$ 指原点的一枚正标签。相应核为
$$
 D^y_{uv}=F(0,u;y,v)/G_{0y},\qquad
 D^y_{0u}=H_{yu}(0)/G_{0y},\qquad
 h_y(u)=D^y_{0u}/G_{0u}.
$$
由[同号三角式 (3)](collisionlimit.md)，对所有 $u$，
$$
 |h_y(u)-h_{y'}(u)|
 \le\frac{H_{yy'}(0)}{G_{0y}G_{0y'}}\le C B_D
 \qquad(y,y'\in\mathcal Y).                                        \tag{6}
$$
末步用[逐腿反射 (1)](pointmirror.md)与 (4)。这使固定远端的比较可在每一壳重新利用平移平均。

令 $A_r=\{u:r\le |u|<2r\}$。用半数点上的一致下界度量壳，定义
$$
 p_r=\max\big\{p\ge0:
 \#\{u\in A_r:\min_{y\in\mathcal Y}h_y(u)\ge p\}\ge |A_r|/2\big\}.
$$
在每个固定 $r$，$p_r$ 对 $D$ 有严格正常数下界。事实上在同号三角式的两端都取 $u$，中间取 $y$，得到 $h_y(u)\ge K_{0u}/(2G_{0u}^2)$，其中 $K_{0u}=\langle z_0^2\bar z_u^2\rangle>0$。

## 每步的损失与倍率无关

固定任意整数 $T\ge8$。存在 $r_0(T)$，使 $r\ge r_0(T),\ s=Tr\le D$ 时
$$
                p_s\ge c_*p_r-C_* B_D,                             \tag{7}
$$
其中 $0<c_*<1$ 和 $C_*<\infty$ 与 $T,r,D$ 都无关。

由 (5) 将三点限制为 $x\in Q_s,\ x+u,\ x+v$，$u\in A_r,\ v\in A_s$。此时 $G_{x,y_0}\asymp g(D)$，$G_{x+u,x+v}\asymp g(s)$。这些常数与 $T$ 无关。由非负性和除去的体积比至多 $C T^3$，当 $T$ 固定，除相对数量 $o_T(1)$ 的三元组外，平移 $-x$ 后都有
$$
 D^{y_0-x}_{uv}\ge c g(s).
$$
右侧用的是 Wick 配对中保留 $G_{x,y_0}G_{x+u,x+v}$ 的一项。故可选一个 $x$，使至少半数 $v\in A_s$ 各有至少 $3|A_r|/4$ 个合格的 $u$。固定该 $x$ 和一个这样的 $v$，记 $y=y_0-x\in\mathcal Y$。合格集与定义 $p_r$ 的好点集之交 $S$ 有 $|S|\ge |A_r|/4$。

令 $D_{uw}'=D^y_{uw}$。由[窗口二访 (3)](../switch/window.md)，对任意有限非负权 $\omega$，
$$
 \left(\sum_u \omega_u D'_{0u}D'_{uv}\right)^2
 \le 4 D'_{0v}
       \sum_{u,w}\omega_u\omega_w D'_{0u}D'_{uw}D'_{wv}.
$$
此式先在有限图用一访与二访、Cauchy–Schwarz 得到，再固定位置和权过自由极限。取
$\omega_u=\mathbf1_S(u)/D'_{0u}$。此时 $D'_{0u}\ge c p_r g(r)$ 于 $S$ 上，且
$$
 D'_{wv}\le G_{wv}+G_{0v}G_{wy}/G_{0y}\le Cg(s),\qquad
 \sup_{w\in S}\sum_{u\in S}D'_{uw}\le X_{4r}+C r^3g(r)\le Cr^3g(r).
$$
这两处只用 Wick 上界和 (4)。代回，得到
$$
 c r^6 g(s)^2
 \le 4D'_{0v}\sum_{u,w\in S}D'_{uw}D'_{wv}/D'_{0w}
 \le C D'_{0v} r^6 g(s)/p_r .
$$
于是 $h_y(v)\ge c_*p_r$。由 (6) 恢复所有远端的下界，已选的 $v$ 至少占一半，这证明 (7)。倒数权使内壳的 $g(r)$ 完全消去。没有在整个传递过程中对坏点比例作累加。

## 到达外壳

给定整数 $R$，取 $D=8TR$，从固定整数 $r_0=r_0(T)$ 开始，令 $n$ 为使 $r_n=T^n r_0\le D$ 的最大整数。对充分大的 $R$，$8R<r_n\le8TR$。由逐腿反射，
$$
 p_{r_n}\le C_T\sqrt{k(R)}/g(R),\qquad B_D\le C_T\sqrt{k(R)}/g(R).
$$
第一式因两腿到原点的距离都至少为 $8R$，分母的两个普通二点都至少为 $c_T g(R)$。第二式因 $D/8\ge R$。反复用 (7)，
$$
 c_*^n p_{r_0}
 \le p_{r_n}+\frac{C_*}{1-c_*} B_D
 \le C_T q_R .
$$
对给定 $\epsilon>0$，先取 $T$ 使 $-\log c_*/\log T<\epsilon$，再固定起点，最后令 $R$ 增大。这给出 (2) 的首式，有限个小 $R$ 由严格正性补齐。特别地，没有对 $k$ 在任何两个半径间的下降速度作假设。

由[荷二增长判据](chargecriterion.md)，高斯假设给 $\sum_{u\in Q_R}K_{0u}=R^{o(1)}$，故 $k(R)\le R^{-3+o(1)}$。由已证首式 $g(R)\le R^{-3/2+o(1)}$。再用
$$
                  1\le C R g(R)\sum_{i=1}^R i g(i)
$$
得到相反方向的 $g(R)\ge R^{-3/2-o(1)}$，于是有 (2) 的全部结论。最后这个折叠输入在磁化率阈值使用了磁化率发散，(5) 与荷二增长判据则使用临界磁场的紧性和滑动红外界。一般有序相不在这些前提内。

在 (3) 下，(4) 与 (2) 矛盾。故按[场的构造](../os/field.md)和[四点判别](../os/gaussian.md)，存在非高斯重构子列。

## 还剩两种可能

(1) 等价于存在一个固定整数 $A>1$，对充分大的 $r$ 有 $X_{Ar}\ge2X_r$。一向选取 $A$ 即可，另一向逐步迭代并吸收有限个起始尺度。如果 (1) 失败，可取 $r_j\to\infty$ 使 $X_{2^{2j}r_j}\le 2 X_{r_j}$。将这段分成长度趋于无穷、段数也趋于无穷的互不重叠二进区间，必有一段的对数增量趋零。取其中间半径 $s_j$，则对每个固定 $c>0$ 有 $X_{\lfloor cs_j\rfloor}/X_{s_j}\to1$。因二点非负，按 $s_j$ 缩放、除以 $X_{s_j}$ 的二点测度局部弱收敛到原点单位质量，故磁场在该列有纯接触协方差。

所以若没有非高斯重构子列，要么存在纯接触协方差子列，要么 (2) 成立。本文没有排除这两种可能，也没有得到固定端刚度上界。
