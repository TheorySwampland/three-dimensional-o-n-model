# 球面边核对算术平均与几何平均之差的收缩

研究推导，待复核。$N\ge2$，$\sigma$ 为 $S^{N-1}$ 上的均匀概率。记
$$
      Af=\int f\,d\sigma,\qquad Mf=\exp\int\log f\,d\sigma,
      \qquad T_J f(u)=\int e^{J u\cdot v} f(v)\,d\sigma(v).
$$
取 $J\ge0$，$B_N(J)=T_J1$，$c_J=B_N(J)-1$。$B_2=I_0$ 是修正 Bessel 函数。先对严格正连续函数陈述。圆周的证明和[单边全纯平方](factor.md)同样使用全纯因子的常数项，但这里允许任意输入函数。

## 结论

$$
   \boxed{\qquad M(T_J f)\ \ge\ Af+c_J Mf .\qquad}                  \tag{1}
$$
等价地，令 $P_J=T_J/B_N(J)$，则
$$
       A(P_J f)-M(P_J f)
          \le \left(1-\frac1{B_N(J)}\right)(Af-Mf).
$$
常数最优。确实取 $Af=1$ 的连续密度趋于一点质量且 $Mf\to0$，例如用 $f(v)=e^{t e\cdot v}/B_N(t)$、$t\to\infty$。则 $T_J f$ 一致趋于 $e^{J u\cdot e}$，其几何平均为一。

证明使用下述对偶形式。当 $J>0$ 时，
$$
  T_J f(u)> Mf\quad\text{几乎处处},\qquad
      \boxed{\quad M(T_J f-Mf)\ge c_J Mf .\quad}                    \tag{2}
$$
逐点不严格的不等式由 Jensen 直接给出，取等只可能有 $f(v)$ 正比于 $e^{-J u\cdot v}$，至多一个 $u$。从 (2) 出发，对任意正连续 $g$，$Mg=1$，有
$$
     A(g T_J f)
         = Af+A\big(f(T_J g-1)\big)
         \ge Af+Mf\cdot M(T_J g-1)
         \ge Af+c_J Mf.
$$
取 $g=M(T_J f)/(T_J f)$ 即证 (1)。反过来，给定 $Mg=1$，由 (1) 得 $A(f(T_J g-1))\ge c_J Mf$。取 $f=(T_Jg-1+\delta)^{-1}$，令 $\delta\downarrow0$ 即证 (2)。$J=0$ 时 (1) 直接成立。

## 圆周

先假设 $\log f$ 是实三角多项式。用正频率及常数项的一半组成全纯多项式 $P$，使 $f(e^{\mathrm i\theta})=|e^{P(e^{\mathrm i\theta})}|^2$。记 $D(z)=e^{P(z)}$，则 $D(0)^2=Mf$。写 $w=e^{-\mathrm i\phi}$，$u=e^{\mathrm i\phi}$，由 Parseval
$$
     T_J f(u)-Mf=\sum_{k\ge1}|Q_k(w)|^2,\qquad
     Q_k(w)=[z^k]D(z)\exp\left(\tfrac J2 w z\right).
$$
$Q_k$ 是 $k$ 次多项式，最高次系数为 $D(0)(J/2)^k/k!$。由每个根的圆周对数平均，
$$
      M_u |Q_k(w)|^2\ge Mf\,\frac{(J/2)^{2k}}{(k!)^2}.
$$
对非负函数有 $M(a+b)\ge Ma+Mb$，例如在两项均有正几何平均时，以 $Ma,Mb$ 归一后取对数的凹性。先对任意有限段求和再取上确界即得 (2)。一般正连续函数用三角多项式一致逼近其对数。左侧的几何平均对函数的一致收敛上半连续，因为可先在对数内加任意小的正常数，再令它下降到零。因此不要求 $T_J f-Mf$ 一致离零。

## 由一张随机平面回到原球面

取均匀的二维线性子空间 $E$，令 $u$ 在 $E$ 的单位圆周上均匀。记 $M_{u|E}$ 为这次几何平均。对 $v\sim\sigma$ 先固定向 $E^\perp$ 的投影，再在剩余圆周上积分，半径 $r=|\operatorname{proj}_E v|$。以 $m_E(v)$ 记 $f$ 在该圆周上的几何平均。圆周结论 (2) 给
$$
 \begin{aligned}
 M_{u|E}(T_J f-Mf)
    &\ge A_v m_E(v)-Mf
        +A_v\big[(I_0(Jr)-1)m_E(v)\big]\\
    &\ge A_v\big[(I_0(Jr)-1)m_E(v)\big].
 \end{aligned}                                                       \tag{3}
$$
第一步是先减去各条件圆周的几何平均，应用 $M$ 的超可加性及其积分版本。对于非负连续被积函数，积分版本可由 $M a=\inf_{Mg=1} A(ag)$ 直接得到，等号用 $g$ 正比于 $(a+\delta)^{-1}$ 取极限。$A_v m_E(v)\ge Mf$ 因为 $M_v m_E(v)=Mf$。

对每个 $E$，$A_v(I_0(Jr)-1)=c_J$，因为在 $E$ 内转动 $u$ 后原边权的球面平均不变。故 (3) 的对数至少为
$$
     \log c_J+c_J^{-1} A_v\big[(I_0(Jr)-1)\log f(v)\big].
$$
这里权在给定的圆周内恒定，故已把 $\log m_E$ 换成 $\log f$。再对 $E$ 平均。固定 $v$ 后，同一个权关于 $E$ 的平均仍为 $c_J$，由旋转不变性和前一平均式即可。另一方面 $u$ 的无条件律就是原球面均匀概率。由此得到 (2)，从而 (1) 对所有 $N\ge2$ 成立。

## 真实星和任意外界

取有限铁磁球面图，一点 $o$ 及其所有邻点集合 $B$，假设邻点之间无边，$o$ 没有外场。其余点外场允许任意实向量。以 $Z_{-D}$ 记删去点集 $D$ 及相接边和场后的配分，所有单点先验均归一。记 $J_i=J_{oi}$。则
$$
      \boxed{\quad Z\ge \sum_{D\subseteq B}
                 \Big(\prod_{i\in D} c_{J_i}\Big) Z_{-(\{o\}\cup D)} .
         \quad}                                                      \tag{4}
$$
给定 $o,B$ 之外的所有自旋，令 $f_i(v)$ 是点 $i$ 仅由其余邻点和外场产生的指数权，故 $Mf_i=1$。对 $o$ 的积分先取几何平均，再用 (1)，得
$$
     A_u\prod_{i\in B} T_{J_i} f_i(u)
              \ge\prod_{i\in B}(A f_i+c_{J_i}) .
$$
展开并还原其余积分即得 (4)。三维最近邻在每个内点满足此几何条件。

对于任意零场 Gibbs 态 $\eta$ 和自由参考态 $\pi$，用[删点比](fringe.md)记号，点积换成实际 $N$ 分量点积。将 (4) 除以条件配分并平均外界得
$$
        \sum_{D\subseteq B} \Big(\prod_{i\in D} c_{J_i}\Big)
               D_\pi(\{o\}\cup D)\,L_\eta(\{o\}\cup D)\le1 .
$$
在自由有限图，普通实配对图中按使用过的边取无向根簇。该簇恰为 $\{o\}\cup D$ 的概率是上式在 $L_\eta=1$ 时的相应项。事实上所有穿边都没有副本，簇内是树，每条在用边除去空项给因子 $B_N(J_i)-1$，逐片叶积分即可。这也辨认了自由极限的各有限局部事件。对 XY 就是未另补开边的普通 Taylor 流。[两个相邻方格的反例](../radial/cycle.md)表明不能直接把 (4) 换成对所有无向根簇的相同陈述。

## 多层树

更一般地，从 $o$ 起有一棵有限诱导树 $H$，除底层叶点外各点都没有树外邻点和外场。给定外部后，在底层允许任意正连续权 $f_x$，若由原自旋及向量场产生则其几何平均为一。令 $\mathcal T$ 为所有包含 $o$ 的连通子树的点集。对真实向量场有
$$
       Z\ge\sum_{D\in\mathcal T}
                \left(\prod_{ij\in E(H[D])}c_{J_{ij}}\right)Z_{-D} .   \tag{5}
$$
证明时给定树外，令 $F_x$ 为以 $x$ 为根的后代含根权，叶点即 $f_x$。在非叶点，
$$
     F_x=\prod_{y\text{ 是 }x\text{ 的孩子}} T_{J_{xy}} F_y,
       \qquad M F_x\ge
             \prod_y(A F_y+c_{J_{xy}} M F_y).
$$
从 $A F_o\ge M F_o$ 展开，选 $A F_y$ 就停止于该边，选 $M F_y$ 就连入孩子并支付 $c_{J_{xy}}$。到叶点时 $M f_x=1$，所以每一项恰给 (5) 的删点配分。最后积分树外。若树内各点也有任意向量外场，或还接着已固定的外部自旋，因它们只使相应的 $F_x$ 多乘一个几何平均为一的因子，(5) 仍成立。一般正连续点权时在相应项另乘被删点权的几何平均。
