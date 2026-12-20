# 用两壳矩的正定性累积任意弱的单轴信号

取三维最近邻铁磁 XY 的零场自由态，固定 $\beta_\chi\le\beta\le\beta_m$。用[二次信号](signal.md)的真空和两种单源振幅律 $\mu,\eta_o^X,\eta_o^Y$，以及 $G,K,A,V_R,Y_R$。特别
$$
                V_R=1+\sum_{x\in Q_R}A(x)^2,\qquad
                Y_R=\sum_{x\in Q_R}K(x) .
$$
本文给出一个不要求空间倍增或一访比单调的检测条件。推导待复核。

## 结论

若
$$
                     \boxed{\quad\limsup_{R\to\infty} V_R/Y_R>0,\quad} \tag{1}
$$
则[任意弱二值报告](signal.md#结论)及[任意弱直线报告的变差无界](projective.md#结论)都成立。特别是只要 $K(x)\le C A(x)^2$，就不需要对 $G,A$ 再作任何假设。给定自旋后各点独立地报告 $B_x=\pm1$，若条件均值为 $\epsilon_x\cos2\theta_x$，还可取
$$
                0<\epsilon_x\le1,\qquad
                \epsilon_x\ge c\,Y_{1+|x|}^{-1/2}.
$$
在任意固定内窗之外，真空与两种单源的报告律仍两两互奇，且可用非负加权和截断作检测。直线报告的系数 $\delta_x$ 可以同样随距离减弱。这里 $|x|=|x|_\infty$。

本页也给出 (1) 的反方向上界 $V_R\le C Y_R$。所以若有哪怕一个非零固定强度的这种二值通道丢失了互奇，就必有 $V_R=o(Y_R)$，即同点二荷的磁化率盒和要严格压过两条独立普通单臂的平均共访量。

## 取有足够信号的尺度

记 $r_i=2^i$，$g(r)=G(r e_1)$，$k(r)=K(r e_1)$，
$$
 \begin{gathered}
 a_i=A(r_i e_1),\quad \alpha_i=r_i^{3/2}a_i,\qquad
 w_i=r_i^3 k(r_i),\qquad
 M_i(\eta)=\max_{0\le l\le i}2^{-\eta(i-l)}\sqrt{w_l}.
 \end{gathered}
$$
$a_i$ 的下标是尺度编号，若下标是整数荷表则 $a_P$ 仍指[一荷系数](../separation.md)。取 $0<\tau<\eta<1/2$。由轴向位置比较及[近腿估计](../../large-charge/nearleg.md)，
$$
 \alpha_i\le C_\eta M_i(\eta),\qquad
 V_{r_n}\asymp 1+\sum_{i\le n}\alpha_i^2,\quad
 \sum_{i\le n} M_i(\tau)^2\lesssim 1+\sum_{i\le n}w_i\asymp Y_{r_n}. \tag{2}
$$
第一式同[混合泡图的上界](../../large-charge/mixedbubble.md#带负幂的壳比较)，对闭温带的适用性见[温区估计 (4)](budget.md#所有内壳同时付费)。具体可在 $r_n^{5/2}g(r_n)$ 的历史纪录上送远端，因 $g(r)\gtrsim r^{-2}$ 这样的纪录趋于无穷。按壳求和得 $X_{r_n}/r_n^3\lesssim g(r_n)$，其中 $X_r=\sum_{Q_r}G$。对近端 $r_i e_1$ 用近腿界，除以 $g(r_n)$ 并送远，即得第一式。比较 $A$ 的不同位置用[同侧比较](../../embedding/association/relative.md#以访问概率抽点)，下界可取互不相交的一范数壳。几何权最大值放大为和给最后一个上界。这就证明了 $V_R\lesssim Y_R$，非二进半径用位置单调性及 $Y_{2R}\lesssim Y_R$。由[普通臂的平方和](../../embedding/association/arm-square.md)，两者都趋于无穷。

若 (1) 成立，可取固定常数 $D<\infty$，使
$$
     \mathcal I=\{i:M_i(\tau)\le D\alpha_i,\ a_i\ge r_i^{-7/4}\}
   \quad\text{满足}\quad
              \sum_{i\in\mathcal I}d_i=\infty,\qquad
              d_i=\alpha_i^2/Y_{r_i}\le C.                            \tag{3}
$$
事实上沿无穷多个 $n$，截至 $n$ 的 $\alpha_i^2$ 之和至少为 $cY_{r_n}$。不满足第一项的质量至多 $C D^{-2}Y_{r_n}$，不满足第二项的质量至多 $\sum_i 2^{-i/2}$。选好 $D$ 后，对任意起始指标将求和上限取为足够大的此种 $n$，再用 $Y_{r_i}\le Y_{r_n}$ 即得尾和有统一正下界。以下可只取一个奇偶类保持 (3)，使两不同指标至少相差二。

## 被选尺度的局部比较

在 $i\in\mathcal I$ 上，对任意固定 $0<c<C<\infty$，
$$
     K(x)\asymp_{c,C,D} a_i^2,\qquad G(x)\asymp_{c,C,D} g(r_i)
                          \qquad(c r_i\le |x|\le C r_i).             \tag{4}
$$
确实，由 (2) 第一式和 $M_i(\tau)\le D\alpha_i$，在 $M_i(\eta)$ 中距 $i$ 超过固定 $L$ 的指标都贡献至多 $2^{-(\eta-\tau)L}D\alpha_i$。故某个 $i-L\le l\le i$ 有 $k(r_l)\gtrsim_D a_i^2$，而 $k(r_l/2)\lesssim_D a_i^2$。轴向 $k$ 对数凸且不增，把下界从 $r_l$ 传到任意固定倍数，常数允许依赖于倍数。上界向内传递直接用 $M_i(\tau)$。由位置比较得到 $K$ 的断言。再用[横向辅助点给出的荷比界 (9)](../../large-charge/pointmirror.md#利用两个横向辅助点控制荷比)
$$
      K(y)/G(y)\le C k(\lfloor l/8\rfloor)/g(l)
                                   \qquad (|y|\ge l) .                \tag{5}
$$
取 $l$ 为一个小于 $c r_i$ 和 $r_i$ 的固定比例位置，再取 $y$ 为距离至少 $C r_i$ 和 $r_i$ 的轴点，$K$ 的比较给 $g(l)\lesssim G(y)$。这就证明 (4)。

后面还要用一个距离比无上界的三点估计。令 $H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$。对所选的 $i<j$，若近端距 $\asymp r_i$、远端距 $\asymp r_j$，则
$$
                         H_{uv}(x)\lesssim a_i g(r_j).               \tag{6}
$$
为处理普通二点曾在更早尺度急降的情形，先说明[近腿估计 (1)](../../large-charge/nearleg.md)中的远端因子 $X_l/l^3$ 可换成
$$
              p(l)=\max_{1\le m\le l}(m/l)^5g(m).
$$
该页证明的近壳到远壳的移动只用 $p(l)\ge g(l)$、固定倍率 $p(cl)\asymp_c p(l)$，后者由单调性直接得出。更具体地，其 (3)–(5) 每次镜像产生的远端距都至少为原远距 $l$ 的固定倍数，相应普通二点至多 $C p(l)$。其 (6)–(7) 对远端混合链的质量估计只在 $l/4\le |b|\le 2l$ 的环上求和，故可用 $\sum_b G(b)\le C l^3p(l)$。标记处至远腿的距离仍与 $l$ 可比，定义其中的 $U_e$ 时在所有远距一致换用 $p$，分格迭代及 $Z_i$ 的吸收均未改变。这里大、小距离可比的起始情形直接用逐腿反射及 $g(cl)\le C_c p(l)$。

对选定的 $j$，由 (5)、(4) 及 $M_j(\tau)$ 的上界，当 $1\le m\le r_j$ 时
$$
       g(m)/g(r_j)
          \le C k(\lfloor m/8\rfloor)/k(r_j)
          \le C_D (r_j/m)^{3+2\tau}.
$$
最初有限个 $m$ 用 $k(0)/k(1)<\infty$。故 $p(r_j)\lesssim g(r_j)$。近距部分若因固定倍数而改变近壳指标，$M_i(\eta)$ 也至多改变固定倍数，向前用 $k$ 单调性，向后用几何权。这就给出 (6)。另外，对于 $|x|\asymp r_i$ 总有 $A(x)\lesssim a_i$，由 (2) 的一访上界及同样的近壳比较即得。此处只用所选尺度的结论。

## 保留两壳间的主项

记 $U_x=\cos2\theta_x$，置
$$
     S_i=(r_i/4)e_1+Q_{\lfloor r_i/64\rfloor},\quad
     L_i=\sum_{x\in S_i}A(x)\asymp r_i^3 a_i,\qquad p_i=g(r_i)/a_i .
$$
$L_i$ 下界由 $|x|_1\le r_i$，上界见上一节。$p_i$ 不要求有任何单调性。取固定根 $o$，$i<j$ 为足够大的选定指标，$x\in S_i,y\in S_j$。由[六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)令一端送远，
$$
 \left|G(x-y)a_{o+2y-2x}-K(x-y)a_{o+y-x}\right|
                             \le A(x-y)H_{yo}(x).                   \tag{7}
$$
由 Ginibre 和复 Wick，
$$
     G(x-o)-G(y-o)\le a_{o+y-x}\le G(x-o)+G(x-y).
$$
下界对 $C_{o-x}$ 及 $C_{y-b}$ 用余弦正关联，再把另一和差项 $C(o+b-x-y)$ 以上界 $G(x-o)G(y-b)+G(y-o)G(x-b)$ 替代，最后除以 $G(b)$ 送远。这里 $C(P)$ 表示余弦均值。

因 $|y-x|\asymp r_j$，由 (4)、(6) 知 (7) 除以 $G(x-y)$ 后的误差至多 $C a_i a_j$。交换 $x,y$ 时，$H_{xo}(y)\lesssim a_j g(r_j)$ 由[逐腿反射](../../large-charge/pointmirror.md#反射和链)得到，故 $0\le a_{o+2x-2y}\lesssim a_j^2$。用[振幅矩 (3)](signal.md#单源振幅的二点核)以及 $a_j\le a_i$，得
$$
     c p_i/p_j-C
          \le \frac{\eta_o^X(U_x U_y)}{a_i a_j}
          =  \frac{\eta_o^Y(U_x U_y)}{a_i a_j}
          \le C(1+p_i/p_j).                                         \tag{8}
$$

取 $\epsilon_i^*=\inf_{x\in S_i}\epsilon_x$，有 $(\epsilon_i^*)^{-2}\le C Y_{r_i}$。令
$$
                    T_i=\frac{2}{L_i}\sum_{x\in S_i}\frac{B_x}{\epsilon_x}.
$$
由 (8) 以及[同壳二阶矩 (5)](signal.md#单源振幅的二点核)，在每个单源律下都有
$$
 \mathbb E T_i^2\le C/d_i,\qquad
          c p_i/p_j-C\le\mathbb E T_i T_j\le C(1+p_i/p_j)
                 \quad(i<j).                                        \tag{9}
$$
这里非对角项的两次报告系数都约去，对角噪声项为 $O((\epsilon_i^*)^{-2}/\alpha_i^2)$。真空的对角界相同，不同壳的绝对矩 $|\mathbb E T_iT_j|$ 至多为常数，因 $\mu(U_xU_y)=K(x-y)/2$。

## 由正定性控制三角求和

取任意有限个上述指标，按大小排列，要求 $\sum_i d_i\le C_0$。由 (9) 证明
$$
                     \boxed{\qquad
   \mathbb E\left(\sum_i d_i T_i\right)^2\le C(C_0)\sum_i d_i .
                     \qquad}                                        \tag{10}
$$
只需处理单源。按任意切口分为前段 $I$、后段 $J$，写
$$
 P=\sum_{i\in I}d_i p_i^2,\quad Q=\sum_{j\in J}d_j/p_j^2,\quad
 F=\sum_{i\in I}d_i p_i T_i,\quad H=\sum_{j\in J}d_j T_j/p_j .
$$
由 (9) 的上界，$\mathbb E F^2\le C(C_0)P$，$\mathbb E H^2\le C(C_0)Q$。例如在前段，$p_i/p_j$ 的项乘 $p_i p_j$ 后只留下 $p_i^2$，再对右指标求和至多付 $C_0$，常数项直接用 Cauchy–Schwarz。由 (9) 的下界又有
$$
              cP Q-C C_0\sqrt{P Q}\le\mathbb E FH\le C(C_0)\sqrt{P Q}.
$$
因而每个切口都满足 $PQ\le C(C_0)$。

给出从切口界到求和的离散 Hardy 估计。令 $P_j^-=\sum_{i<j}d_i p_i^2$，$P_i^+=\sum_{l\le i}d_l p_l^2$。则
$$
     \left(\sum_{i<j}d_i p_i\right)^2
      \le\left(\sum_{i<j}d_i\sqrt{P_i^+}\right)
          \left(\sum_{i<j}d_i p_i^2/\sqrt{P_i^+}\right)
      \le 2\sqrt{P_j^-}\sum_{i<j}d_i\sqrt{P_i^+}.
$$
固定 $i$，把 $j>i$ 按 $2^l P_i^+\le P_j^-<2^{l+1}P_i^+$ 分组。每一非空组从首项之前切开，组内 $d_j/p_j^2$ 之和至多为 $C/(2^lP_i^+)$。故
$$
       \sum_{j>i}\frac{d_j}{p_j^2}\sqrt{P_j^-}\le C/\sqrt{P_i^+},
       \qquad
       \sum_j\frac{d_j}{p_j^2}\left(\sum_{i<j}d_i p_i\right)^2
                                \le C\sum_i d_i .
$$
再用一次 Cauchy–Schwarz 得 $\sum_{i<j}d_i d_j p_i/p_j\le C\sum d_i$。代回 (9) 便是 (10)。

## 完成检测

按 (3) 把选定指标分成依次趋远的有限段，每段 $d_i$ 之和在 $1$ 与某固定常数之间。各段用 $\sum d_i T_i/\sum d_i$，由 (10) 在每个所需二阶空间一致有界。对固定报告柱函数的混合首项仍为[检测器的首项 (7)](signal.md#对任意固定测试的首项)，因为 $a_i\ge r_i^{-7/4}$，且每点的 $\epsilon_x$ 在首项中直接约掉。因此这些段均值在真空及有限多份单源的二阶空间直和中弱收敛到分量分别为 $0,+1,-1$ 的向量。与该文相同，取尾部有限凸组合再截断即得所需的强逼近，故有互奇。

对直线报告只须再按[旋转和交替乘积](projective.md#构造)构造即可。整个证明实际只需 (3) 中级数发散，无须 (1) 本身；在此较弱的条件下，可把报告强度的要求进一步换为所选尺度上
$$
       \sum_{i\in\mathcal I}
        \frac{\alpha_i^2}{Y_{r_i}+(\epsilon_i^*)^{-2}}=\infty .
$$
只须全程把 $d_i$ 改为这些项。证明尚未排除 $V_R=o(Y_R)$ 时检测同样成立，也没有将单轴报告与[独立径向边记录](equivalence.md)认作同一通道。
