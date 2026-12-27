# 两枚远窗直接给真实零场的二荷下界

研究推导，待复核。取[两平面温带 (A)](interior.md#结论)，对几乎处处的 $q\in(0,q_*)$。写
$$
   u_R=R^{-3}\!\sum_{x\in Q_R}G_q(x),\qquad
   g_R=G_q(Re_1),\qquad
   b_R^2=E[P_0^2\bar P_{Re_1}^2],\qquad P_i=X_i+\mathrm iY_i.
$$
$E$ 是真实零场活动律，$|\cdot|$ 为欧氏范数。$b_R$ 不负，轴向插值同 $g_R$ 用正谱。

## 结论

对任意固定 $\eta>0$，在所有二进半径 $R$ 满足 $g_R\ge\eta u_R$ 时，
$$
       \boxed{\qquad
                b_R\gtrsim_{\eta,q}
                         R g_R^2/\log^3(2R).
             \qquad}                                                \tag{1}
$$
因此若一个幂律带具有严格的反向差，例如 $g_R=R^{-p+o(1)}$、$b_R=R^{-d_2+o(1)}$ 且 $d_2>2p-1$，则不能同时满足 (A)。实际上沿无穷多二进半径有 $g_R\gtrsim u_R$。否则 $X_R=R^3u_R$ 的倍增上界 $X_{2R}\le X_R+C R^3 g_R$ 将违反 $X_R\gtrsim R$。这里每一条幂律只作若存在时的推论，没有指定指数。

证明取两份真实状态，一份无场，另一份加两枚有界增压的**局部磁窗**，用[无序对带权 Gram 比较](cross.md#结论)。这样允许把二荷放在无场的整面反射空间中，保留其原格单位，不先假设二荷在正齐场中的尺度关系。

## 任意固定窗宽的费用

取固定大整数 $B>10$，令 $f_R$ 为两只平移立方盒
$$
                    4R e_2+Q_R,\qquad B R e_1+4R e_2+Q_R
$$
的并集指标。记 $S=\sum_x f_R(x)X_x$，
$$
              h=h(q,R)=1/(R^3\sqrt{u_R}),\qquad
              E_h T= E[T e^{hS}]/E e^{hS}.
$$
因为取无限体积后的每一个 $R$ 固定，都是有限支撑改权。盒内磁和在零场下有
$$
                  0\le\log E e^{2hS}\le C,\qquad
                                   0\le h E_h S\le C                 \tag{2}
$$
且常数与 $B$ 无关。由[荷源上盖 (2)](../../../ising-to-o-n/work/phase-diagram/charge.md)及 $E S^2\lesssim R^6u_R$ 即得，两个盒子的交项用 Cauchy，不读盒距。对数导数用凸性。

记 $D_i=E_h a_i-E a_i$。对几乎每个 $q$，固定 $B$，全部二进半径有
$$
                            \sum_i D_i\le C_{q,B}\log^3(2R).         \tag{3}
$$
为证先在周期 $\Lambda$ 上，把 $u_R$ 也换成该周期的值。沿 $q$ 保持场系数不动时，
$$
               \partial_q\log E^\Lambda e^{h S}\ge c\sum_i D_i^\Lambda .
$$
这是[真实参数积分](flow.md#真实参数积分)中的同一比较，不要求场齐次。让 $h$ 随 $q$ 改变时还要加上 $h'(q) E_h^\Lambda S$。在任一内闭区间，$u_R^\Lambda$ 非降，且下界 $c R^{-3}$ 只须用原点，自旋有界给出上界常数。因此 $|\log h|$ 的总变差至多 $C\log(2R)$。结合 (2)，积分得到 $\int\sum_i D_i^\Lambda\,dq\lesssim\log(2R)$。先送周期趋于无穷用[活动极限](interior.md#空间位置)及 Fatou，再用 Markov 及二进可和性即得 (3)。可以同时取所有整数 $B$。

## 在转移的两侧

固定满足前提的 $R$，略去 $q$。由 $g_R\ge\eta u_R$、轴向对数凸及[定量转角 (2)](interior.md#结论)，在任意固定的 $0<c<C$ 上
$$
                    G(z)\asymp_{\eta,c,C} u_R
                              \qquad(cR\le |z|\le C R).
$$
从 $R$ 向内取上界先用 $g_{cR}\lesssim_c u_R$，向外下界用 $g_{R/2}$ 的上界和对数凸。还用 $g_{BR}\le C g_R/B$。这个[轴向预测 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)的证明用在单点 $X_0$ 上只须其自配对趋零，以排除 $E=0$ 的谱原子，坐标、面对角反射及谱锥来自[活动极限](interior.md#空间位置)。

令 $W=B R e_1+4R e_2+Q_R$ 为第二只盒。取
$$
             i=n e_1+z,\quad z_1=0,\quad |z|_\infty\le R/4,\quad
                           0\le n\le BR,\quad x\in W .
$$
写 $m_i=E_h X_i$，$F_{xi}=E_h[P_x\cdot P_i]$，以波浪号表示[只带一头的核](cross.md#结论)。置
$$
                       U(x,i)=\widetilde G_{xi}/\widetilde F_{xi}.
$$
以下是同一份非齐场，移动的是 $i$，始终在两盒的下方。

有
$$
       m_i,\ m_x\le C\sqrt{u_R},\qquad
           m_x\ge c_\eta\sqrt{u_R},\qquad
           m_i\ge c_{\eta,B}\sqrt{u_R}.
$$
取 $n=0,BR$ 时，$m_i$ 下界常数不读 $B$。给出估计细节。对任一 $y$，
$$
     c h\sum_s f_R(s)G(y-s)\le m_y\le C h\sum_s f_R(s)G(y-s).
$$
下界展开指数留一次项，分母用 (2)。上界将零场所有平衡荷的期望用[有限阶配对 (2)](../../../ising-to-o-n/work/phase-diagram/slot.md#二切平面与重复度)上估。对 $k$ 对荷，额外系数 $k^k/k!\le e^k$，故在所有非负系数的项中可直接换成协方差 $eG$ 的复圆对称高斯场。高斯增压有固定上界，由 (2) 所用方差界，均值即上述和乘常数。对 $G$ 在任一盒上的和，一致上界为 $C R^3 u_R$，用近盒固定倍体积比较及远盒 $g_R\lesssim u_R$。下界在对应的一个盒内保留固定比例的、距离是一倍至固定多倍 $R$ 的点即可。

由[真场两头界 (7)](cross.md#两头相距时的单点界)及有权、无权端点可比，在整段上有
$$
               c_{\eta,B} u_R\le \widetilde F_{xi}\le C u_R .
$$
两端还满足
$$
        U(x,BR e_1+z)\ \ge\ c_\eta,\qquad
        U(x,z)\ \le\ C_\eta/B .
$$
首式用 $\widetilde G\ge G$ 及与 $W$ 间的固定距离比例，次式用轴向预测下降及 $m_xm_z$ 的下界。现固定整数 $B$ 足够大，使首尾差至少 $c_\eta/2$。

## 由无场的一份反射读取二荷

对 $n\ge1$，记 $j=i-e_1$。对 $x,y\in W$，有
$$
              E_h[P_x P_y\bar P_i\bar P_j]\le C b_R u_R .          \tag{4}
$$
先把 $j$ 的角腿移到 $i$。在给定除 $i,j$ 外其余半径后，角矩在两个端点均递增，故上界可取该两半径为一。此时 $ij$ 实际角键为 $\beta$，接场到鬼点后用[有界荷换位 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)。再用[单星的相对比较 (6)](cross.md#两个端点足以积分倒数)所用的有界倍数估计与两点条件密度下界，将角腿带回真实表，加回 $r_i^2$。因此只须估计
$$
       E_h[P_x P_y\bar P_i^2]
                           \le E[P_xP_y\bar P_i^2 e^{h S}].
$$
关于第二坐标等于 $R$ 的格面反射，记反射为 $\vartheta$。所有场和 $x,y$ 在上方，$i$ 在下方。对最后一式使用**零场**反射 Cauchy，$i$ 侧范数为 $b_{2(R-i_2)}\le b_R$。另一侧的平方为
$$
         E[P_xP_y\bar P_{\vartheta x}\bar P_{\vartheta y}
                                 e^{h(S+\vartheta S)}]\le C u_R^2 .
$$
仍以协方差 $eG$ 的圆对称高斯场上估。增压有界；四枚指定腿的移位均值各为 $O(\sqrt{u_R})$，两两配对只跨反射面，距至少 $R$，每对为 $O(u_R)$。即使 $x=y$ 也成立。这就证明 (4)。

## 按真实边的方向求和

对每条上述 $ij$，使用[带权 Gram 矩阵 (1)](cross.md#结论)。这里对其证明的末步三角估计保留 (4) 的上界，得到
$$
         \langle v_x,v_y\rangle\le C b_R u_R\, G(x-y).
$$
原矩阵在有限周期上成立，此处只有固定有限个位置。取极限可用实际自旋的有界测试，倒数权由[平方可积性 (5)](cross.md#两个端点足以积分倒数)及单点密度界一致截断。置
$$
              V_i=\frac1{|W|}\sum_{x\in W}
                             \frac{v_x}{\widetilde F_{xi}\widetilde F_{xj}} .
$$
于是
$$
           \|V_i\|^2\le C_{\eta,B}\frac{b_R}{u_R^2},\qquad
           \langle w_i,V_i\rangle=
                     |W|^{-1}\sum_{x\in W}\big[U(x,i)-U(x,j)\big].
$$
第一式使用 $|W|^{-2}\sum_{x,y\in W}G(x-y)\lesssim u_R$。现在沿所有 $z$ 的平行线把 $n$ 从一加到 $BR$，每条线望远镜后的首尾差有固定下界。故
$$
     R^2\lesssim_{\eta,B}\sum_i\langle w_i,V_i\rangle
             \lesssim_{\eta,B} R^{3/2}\frac{\sqrt{b_R}}{u_R}
                                                \sqrt{\sum_i D_i}.
$$
由 (3) 即得 (1)。这里两只场盒的作用并非互换，起点附近的一只负责让远点积比变小，另一只同时让所有远腿有正磁化，并在反射的同一侧保留二荷的范数。
