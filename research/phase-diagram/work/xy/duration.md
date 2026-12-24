# 普通链的平均时间控制易轴阈值

研究推导，待复核。取三维最近邻铁磁 XY，自由极限，$\beta<\beta_\chi$ 从高温侧趋近。沿用[易轴定量下界](segment.md)和[时间标记](peak.md)的记号。写 $|x|=|x|_\infty$，位置兼表单位荷，
$$
 \begin{aligned}
  c(P)&=\langle z^P\rangle,\quad
  G(x)=c(x-o),\quad K(x)=c(2x-2o),\quad H_{ab}(x)=c(2x-a-b),\\
  g(r)&=G(r e_1),\quad k(r)=K(r e_1),\quad
  \chi=\sum_xG(x),\quad B=\tfrac12\sum_{a,b}H_{ab}(o),\quad
               F=B/\chi.
 \end{aligned}
$$
$W_{ab}$ 是总质量 $G(a-b)$ 的普通链，含终点的时间计作 $L=\sum_x T_x$。从 $o$ 出发，按 $G(b)/\chi$ 抽终点再抽归一链，$F$ 正是平均总时间。记 $\xi=\max(2,1/\mu)$ 为轴向指数长度，$Z_j$ 为[任意余图上的时间矩](segment.md#任意余图上的时间矩)，$\rho=\inf_{n\ge1}Z_{n-1}^{1/n}$。

## 结论

对每个固定 $\epsilon>0$，
$$
 \boxed{\qquad
    \rho\le C_\epsilon \xi^\epsilon F,\qquad
    \inf_{0\le\alpha\le1}a_c(\beta,\alpha)
             \ge c_\epsilon \xi^{-\epsilon}\frac\chi B .
 \qquad}                                                        \tag{1}
$$
这里 $a_c$ 为[易轴起点](onset.md#有序起点)。证明还给出普通链各固定阶矩的控制，以及**同一高温侧温度**的二荷轴值与平均时间的比较，
$$
 \boxed{\qquad
     \sup_{r\ge1} r^3\sqrt{k(r)}\le C_\epsilon \xi^\epsilon F,\qquad
     \frac1\chi\sum_b W_{ob}(L^j)
               \le C_{j,\epsilon} \xi^\epsilon F^j\quad(j\ge1).
 \qquad}                                                        \tag{2}
$$
对 $\beta$ 充分接近 $\beta_\chi$，$\xi\le C\chi$。因而若 $B=\chi^{1+\gamma+o(1)}$，则 $a_c\ge\chi^{-\gamma-o(1)}$。在 $\gamma<1$ 情形相较[严格平方根界](peak.md)有幂次改进。两界可以同时取，不要求 $\gamma$ 存在。尚未得到匹配上界。

## 分开的时间标记

固定奇数 $m\ge3$。普通端 $a,b$ 可以重合。令 $x_1,\ldots,x_m$ 两两距离至少 $d\ge1$，且各自离 $a,b$ 也至少 $d$。记
$$
 h=\lfloor d/8\rfloor,\qquad U=g(h),\qquad J=\sqrt{k(\lfloor h/8\rfloor)} .
$$
对任意有限自由子图、任意初始半径 $0<p\le1$，均有
$$
            W^p_{ab}\left(\prod_{i=1}^m T_{x_i}\right)
                    \le C_m U J^m .                                \tag{3}
$$
左边使用该图的相对单位时间。给定链和时间后，第一色振幅中的 $\cos 2\theta_x$ 按 $T_x+(1-T_x)\cos 2\theta'_x$ 读取，余图中的每个乘积矩非负，见[有限桥的驻留公式 (2)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#保留两根普通腿)。对奇数枚标记，按 Fourier 展开再由 Ginibre 增到原全格，故只须估计
$$
    c\left(\sum_{i=1}^m 2\sigma_i x_i-a-b\right)
                   \le C_m U J^m,\qquad \sigma_i=\pm1,\quad\sum_i\sigma_i=1 .
$$
$h=0$ 时用一作界即可。

说明[多标记的辅助偶极](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#多枚二荷的有限端费用)在这里不需要临界假设。每根普通腿给权 $\sqrt U$，每枚双荷给权 $J$。在每个中心 $x_i$ 预留辅助点 $x_i+h e_1$，各处位置互距至少 $h$，两原端除外。普通腿允许同号同址，两个原端同时出现总是同号。对只含普通腿的表，普通配对上界即给总权乘只依赖腿数的常数。只含一枚双荷时，若有与双荷同号的普通腿，就在本表与真空两份流的差方向从这根腿交换到反号普通腿，去掉一对，付 $U$。最后两根伙伴用[逐腿反射 (1)](../../../ising-to-o-n/work/large-charge/pointmirror.md)付 $C U J$。若有两枚异号双荷和若干对普通腿，且全部位置两两相距至少 $h$，同样从普通腿交换。到双荷就减为一枚双荷，到普通腿就去掉一对，直到剩两枚双荷和一对普通腿，用该文 (2) 付 $C U J^2$。若只剩异号双荷本身，用 $k(h)\le J^2$。

一般情形按双荷数归纳。每个中心至多放原符号的一枚双荷、一枚普通腿或空白，辅助点只放与中心原符号相反的普通腿。可以把全表反号。选正双荷 $2x$，各负双荷记为 $-2y_i$，辅助点分别为 $u,v_i$。对原表 $P$ 取
$$
               Q=x-u+\sum_i(v_i-y_i),\qquad l=1+\#\{y_i\}.
$$
有 $c(Q)\ge c_m U^l$。确实，每个辅助偶极矩为 $U$，逐对合并时用[双副本乘积下界](../../../ising-to-o-n/work/infrared/charged.md#证明) $c(A+B)c(A-B)\ge c(A)^2c(B)^2$，反取一对的表由普通配对至多为 $l! U^l$。

在 $P-Q$ 中从 $x$ 交换一根，按负端 $t$ 计数，
$$
               c(P)c(Q)\le\sum_t c(P-x+t)c(Q+x-t).
$$
按净荷约掉同址正负腿即可。第一份中 $x$ 留一根普通腿，若 $t=y_i$ 再少一枚双荷，若 $t=v_i$ 则在该辅助点多一根允许符号的普通腿，其余情形删除 $P$ 中一根普通负腿。因此第一份可用归纳。第二份只在 $t=y_i$ 时含一正一负两枚双荷和若干对彼此分开的普通腿，用上段的估计。其余情形只有一枚双荷，$t=u$ 时把 $u$ 处的两根负腿仍作普通腿计。这些操作均使两表总权等于原表所取权乘 $U^l$。辅助重数和总步骤只依赖 $m$，除去 $c(Q)$ 即得 (3)。

## 从平均时间控制二荷轴值

记 $f(x)=\sum_b H_{xb}(o)$，故 $\sum_x f(x)=2B$。由[移动单个普通端](../../../ising-to-o-n/work/large-charge/shellcost.md#把固定端的访问换成同窗访问)，$f(x)$ 不超过 $f(y)$，只要 $|y|_1\le |x|$。确实可把第二根普通腿的权取全格常数一，先从关于所用镜面对称的有限权穷竭即可。因此 $f(x)\le C B/(1+|x|)^3$。对[三点交换三角式 (3)](../../../ising-to-o-n/work/large-charge/collisionlimit.md#两条格点比较)中的辅助端求和得
$$
 \begin{aligned}
       \chi H_{ab}(x)&\le G(a-x) f(b-x)+G(b-x) f(a-x),\\
       H_{ab}(x)&\le C F\left[
        \frac{G(a-x)}{(1+|b-x|)^3}+\frac{G(b-x)}{(1+|a-x|)^3}\right].
 \end{aligned}                                                     \tag{4}
$$

固定 $0<\eta<1$，称二进 $R\ge1$ 为纪录半径，若
$$
         R^{3-\eta}\sqrt{k(R)}
                =\max_{r\le R,\ r\text{ 二进}} r^{3-\eta}\sqrt{k(r)} .
$$
证明一致有
$$
                       R^3\sqrt{k(R)}\le C_\eta F.                 \tag{5}
$$
设反之，取一列比值无界的温度和纪录半径。因 $F\ge1/2$（在 $B$ 保留 $a=o$），必有 $R\to\infty$。写 $g_R=g(R)$，$k_R=k(R)$，$D_R=R^3\sqrt{k_R}$。从纪录、轴向对数凸和[荷比 (9)](../../../ising-to-o-n/work/large-charge/pointmirror.md#利用两个横向辅助点控制荷比)，沿此列有
$$
 \begin{aligned}
 & G(v)\asymp g_R,\qquad K(v)\asymp k_R
                  &&(cR\le |v|\le C R),\\
 & \sqrt{k(\lfloor d/64\rfloor)}\le C_\eta\sqrt{k_R}(R/d)^{3-\eta},\qquad
   g(\lfloor d/8\rfloor)\le C_\eta g_R(R/d)^{6-2\eta}
                  &&(1\le d\le R).
 \end{aligned}                                                     \tag{6}
$$
确实先对 $K$ 向内用纪录及单调，向外用对数凸。再在所引 (9) 中取大位移 $R e_1$ 和小半径 $l\le R$，得 $g(l)/g_R\le C k(\lfloor l/8\rfloor)/k_R$。有限小半径用 $k(1),g(1)$ 的一致正下界。$G$ 向外同样用对数凸，最后用一范数与最大范数的位置比较。特别地，在两根腿离中心都是固定倍 $R$ 时，(4) 给
$$
                    H_{ab}(x)=o(g_R\sqrt{k_R}).                     \tag{7}
$$
这里不要求 $R$ 与磁化率半径可比。

取 $a=o,b=Re_1$ 的归一普通桥。固定充分小的 $\delta>0$，在 $a+\delta R e_2,b+\delta R e_2$ 各取半径 $\delta R/100$ 的小窗 $E,D$。对 $x\in D,y\in E$，令 $P=x-y$，$A=a-b$。由[逐点尺度下降](../../../ising-to-o-n/work/continuity/prediction.md#结论)，
$$
           G(a-y),G(b-x)\ge c g_R/\delta .
$$
这里使用的尺度下降对高温侧一致，因为单自旋的反射正性、统一转移谱锥和零远点极限都成立。由[反向取偶极的乘积界](../../../ising-to-o-n/work/infrared/charged.md#证明)和普通配对，
$$
 c(P+A)\ge
 \frac{G(a-y)^2G(b-x)^2}
      {G(a-y)G(b-x)+G(a-x)G(b-y)}
                \ge 4G(a-b)G(x-y).
$$
末步取 $\delta$ 充分小，(6) 在 $[R/2,2R]$ 的比较常数与 $\delta$ 无关。于是[六点交换 (7)](../../../ising-to-o-n/work/large-charge/pointmirror.md#两个方向的六点交换)给
$$
 \begin{aligned}
 G(x-y)c(2P+A)
      &\ge K(x-y)c(P+A)-H_{yb}(x)H_{xa}(y)\\
      &\ge (4-o(1))K(x-y)G(a-b)G(x-y),
 \end{aligned}
$$
用了 (7)。由[有限桥的驻留公式 (2)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#保留两根普通腿)舍去另一取向的非负项，
$$
 \mathbb E T_x T_y\ge \frac{c(2P+A)}{4G(a-b)}-\frac{K(x-y)}2
                                          \ge c_\delta k_R .
$$
故对 $S=\sum_{E\cup D}T_x$，有 $\mathbb E S^2\gtrsim D_R^2$，而 $\mathbb E S=o(D_R)$ 由 (7) 及 $\mathbb E T_x=H_{ab}(x)/(2G(a-b))$。这里可对固定温度和位置先送自由盒极限，有限组时间取任一弱极限即可。

补证 $\|S\|_3\le C_\eta D_R$。选固定奇数 $m$ 使 $m\eta>10$。对窗内 $m$ 个互距至少 $d$ 的标记，$1\le d\le \delta R/4$，由 (3)、(6) 有
$$
 \mathbb E\prod_{i=1}^m T_{x_i}
        \le C_{m,\eta} k_R^{m/2}
                (R/d)^{m(3-\eta)+6}.
$$
把包含两窗、边长为固定大倍 $R$ 的立方格逐层按每边 $A_0$ 份分格，$A_0$ 取大整数。记 $V(l)$ 为边长 $l$ 一层内，各格窗中总时间的 $m$ 阶矩之和。格内按时间独立抽 $m$ 点，若至少一半概率有距离小于 $l/A_0$ 的一对，就有一个子格至少占本格的 $1/(54m^2)$，因为一个点的近邻只碰至多 $27$ 个子格。否则只用分离的元组即可支付本格矩的一半。取 $A_0$ 大到第一层所需距离也小于 $\delta R/4$，由此在 $l\ge A_0$ 有
$$
 V(l)\le (54m^2)^m V(l/A_0)
        +C_{m,\eta,A_0,\delta}D_R^m (l/R)^{m\eta-9}.
$$
这里有 $O((R/l)^3)$ 格，每格至多 $C_m l^{3m}$ 个元组。底层 $1\le l<A_0$ 用 $V(l)\le C_{m,A_0}R^3$。由纪录 $D_R\ge c R^\eta$，取 $\log_{A_0}(54m^2)^m<m\eta-9$ 后反复代入即得 $\mathbb E S^m\le C D_R^m$。格子可取实边长的半开立方体，格点计数在 $l\ge1$ 上同样成立。

这给出所需三阶矩，与 $(\mathbb E S^2)^2\le\mathbb E S\,\mathbb E S^3$ 矛盾。于是 (5) 得证。同一温度下对每个二进 $r$ 在 $[1,r]$ 中取纪录，再用单调性填补中间半径，可得
$$
                  \sqrt{k(r)}\le C_\eta F (1+r)^{-3+\eta}
                            \qquad(r\ge0).                          \tag{8}
$$
而 $\sqrt{k(r)}\le g(r)\le e^{-r/\xi}$。在 $r\le \xi^2$ 用 (8)，更大半径用指数界，取 $2\eta<\epsilon$ 即得 (2) 首式。

## 任意余图上的大阶时间矩

仍固定 $0<\eta<1$ 和奇数 $m\ge5$，要求 $m\eta>12$。取任意初始余图和普通端 $a,b$。现在对互距 $d\ge1$ 的标记不再要求离普通端远。距 $a$ 或 $b$ 不足 $d/3$ 的标记一共至多两个。删去它们并视需要再删至总共去掉两枚，$T_x\le1$。由 (3)、(8)，舍去 $U\le1$ 后有
$$
     W^p_{ab}\left(\prod_{i=1}^m T_{x_i}\right)
            \le C_{m,\eta} F^{m-2} d^{-(m-2)(3-\eta)} .            \tag{9}
$$
当 $d$ 有界时由质量至多一及 $F\ge1/2$ 直接得出。

令 $R=\lceil\xi^2\rceil$。对 $a+Q_R$ 中总时间 $S$，在测度 $W^p_{ab}$ 下做上节的分格。由 (9)，这次递推右边的分离项为
$$
 C_{m,\eta,A_0} F^{m-2} R^3 l^{3+(m-2)\eta}.
$$
底层仍至多 $C_{m,A_0} R^3$，取 $\log_{A_0}(54m^2)^m<3+(m-2)\eta$ 即得
$$
               W^p_{ab}(S^m)\le C_{m,\eta}
                               F^{m-2} R^{6+(m-2)\eta}.
$$
对 $b\in a+Q_R$ 求和。其余部分，即至少一枚标记或终点出盒，用[逐次切开的指数尾 (8)](segment.md#多个标记只在一个盒中计时)，在 $m$ 固定时至多 $e^{-R/(2\xi)}(C\xi^3)^{m+1}$。故
$$
          Z_m\le C_{m,\eta} F^{m-2}\xi^{18+2(m-2)\eta}.             \tag{10}
$$
这里无需把初始余图上的链律和未削弱的链律逐条比较。涉及余图的一步只在 (3) 用了非负 Fourier 矩。

取 $\eta$ 充分小再取 $m$ 充分大，$\rho\le Z_m^{1/(m+1)}$ 给 (1) 首式。对全格归一的链再用
$$
       \left(\chi^{-1}\sum_b W_{ob}(L^j)\right)^{1/j}
                     \le (m! Z_m/\chi)^{1/m}\qquad (j\le m).
$$
固定 $\beta<\beta_\chi$ 时可用 (10) 直接取自由盒极限，也可由各次指定标记后点积乘积支配。对指定 $j,\epsilon$ 取 $2j\eta<\epsilon/2$ 再增大 $m$，得 (2) 末式。

由[纵向倾斜](segment.md#纵向路径多出的指数)及常数项的[压强扣除](mark.md#纵横两点的展开)，$u<2/\rho$ 时纯单点易轴的正场纵向磁化除以场强有一致上界，即所有有限盒均用 $\tfrac12\sum_{l\ge0}(u/2)^l Z_l$ 控制。由[时间分组](segment.md#任意余图上的时间矩)及 $\rho$ 的定义该级数收敛。对其它比例用[纵横响应逐键比较](../axis/comparison.md#结论)，把 $t$ 降到零并把单点系数提高到 $u+C t$，即得 (1) 第二式。

最后，由 $\sum_r\sum_{|x|=r}G(x)=\chi$，可在 $r\le C\chi$ 取一层，使其点积和乘 $6\beta$ 至多为 $1/2$。按[普通链首次越界](../../../ising-to-o-n/work/infrared/scale.md)在 $Q_r$ 的边界切开，将余图放大到原图，从而
$$
          \sup_{|y|>n+r+1}G(y)\le \tfrac12\sup_{|y|>n}G(y)
                          \qquad(n\ge0).
$$
反复使用即得 $\xi\le C\chi$。相应地 (1)、(2) 中的任意小幂都可用 $\chi^\epsilon$。结合[平均时间超过中位半径](mark.md#一阶时间超过磁化率半径)，$F\gg\sqrt\chi$，也可以把这些任意小幂写成 $F^\epsilon$。

## 反向比较和一阶展开

令 $D=\sup_{r\ge1}r^3\sqrt{k(r)}$。则还有
$$
       F\le C_\epsilon\xi^\epsilon D .                              \tag{11}
$$
确实 (9)、(10) 的证明可以把 $F$ 换成 $D$，因为 (8) 对 $D$ 由定义直接成立，且 $D$ 有一致正下界。对全格用 $F\le(m!Z_m/\chi)^{1/m}$ 即可。于是 $F$ 和 $D$ 在任意小幂精度内互相确定，在没有 $\beta_\chi$ 点幂律输入时也可以在 (1) 中彼此替换。

固定 $\epsilon>0$，在 $0<uF\le\xi^{-\epsilon}$ 的整个窗内，有
$$
 \begin{aligned}
    &\sum_b W_{ob}(e^{uL})=\chi+uB+o(uB),\\
    &\sum_b\left|\langle X_o X_b\rangle_u-\tfrac12G(b)
                         -\tfrac18 u\sum_v H_{ob}(v)\right|\\
    &\qquad+
      \sum_b\left|\langle Y_o Y_b\rangle_u-\tfrac12G(b)
                         +\tfrac18 u\sum_v H_{ob}(v)\right|=o(uB).
 \end{aligned}                                                     \tag{12}
$$
下标 $u$ 只加单点易轴项 $u X^2$，用零场自由态。取 $\eta<\epsilon/8$、$m$ 固定充分大，使 (10) 给出 $u^{m+1}Z_m\le1/2$。对 $j=2,\ldots,m+2$ 用 (2) 的末式取损失 $\xi^{\epsilon/2}$，而后每 $m+1$ 个间隔用 $Z_m$ 控制。这样 $u^2$ 起的总和至多为 $C\chi(uF)^2\xi^{\epsilon/2}=o(u B)$。按[纵横两点展开](mark.md#纵横两点的展开)中的双曲函数式及同一几何尾即可得第二个式子。若 $\xi$ 保持有界，$G\le e^{-|x|/\xi}$ 使 $\chi$ 有界，与 $\beta_\chi$ 上按固定窗口下半连续的发散矛盾。因此这里 $\xi\to\infty$。
