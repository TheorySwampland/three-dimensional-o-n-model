# 奇异中段与其余两头必须产生很大的配分比

**研究推导，待复核。** 采用[两时刻的上冲](peak.md#预报在以后每一枚位置的密度)的三维最近邻零场球面、三四分量、偶周期磁化率端点的同温周期热力学极限、W、宽二荷纪录、向外条件及有效尺度。写 $d=b_s/g_s$，$e=b_s/\sqrt{g_s}$。$q$ 是已选好的初表，所读弱桥 $W\to f$ 的质量为一。停法 $\sigma$ 的报告选集为 $D$，记
$$
   \eta=\int d\nu\int L(D)\,d\mu^p_{f,f},\qquad
   d\Sigma=\mathbf1_{\{\sigma<t<u<v,\ I_v\in D\}}d\nu\,dt\,du\,dv .
$$
三枚时间均限在 $sK$，$K$ 为 $f$ 正集的内紧盒。按 $t,u$ 切出一段 $P$，两头合称 $R$。用 $U,V$ 记 $P,R$ 在各格点的**原始**时间，故 $p=q-U-V$。置
$$
 H(Q)=Z_N(Q)\prod_i Q_i^{\kappa-1},\qquad
 \mathscr D_q(U,V)=\frac{H(q)H(q-U-V)}{H(q-U)H(q-V)},\qquad
 \kappa=N/2.
$$
$Z_N$ 为只在方向上积分的物理配分。初始零半径删点，原测度下各余量几乎处处严格为正。

## 直接和独立的读法

限 $|I_t^{(1)}-I_u^{(1)}|\ge\delta s$，$\delta>0$ 固定。则
$$
          \boxed{\qquad
             \int\frac{d^2}{\mathscr D_q(U,V)}\,d\Sigma
                                \lesssim_{\delta,K}\eta .
           \qquad}                                                 \tag{1}
$$
故 $\eta\to0$ 时，$\mathscr D_q(U,V)/d^2\to\infty$ 依测度。后一句可撤去间隙，由[二访](../frame/restart.md#结论)与时间高矩舍去等高附近的质量。也可同时检查最后一枚以前任意固定数目时间所截出的所有中段。这是对实际步列及停留的配分比本身的要求。

事实上[绝对时间密度](../traceaxis/active.md#普通链的绝对时间)中以 $\mathscr D_q$ 除掉整条桥的密度，正好得到 $P$ 在 $q$ 上读取、两头在另一张 $q$ 上共表读取的乘积，仍须 $U+V<q$。去掉后一个限制后，第一头到达 $x=I_t$ 以前已触发停法，故 $D$ 保留，第二头从 $y=I_u$ 到 $f$ 并在 $D$ 有一枚标记。积分 $P$ 给出
$$
               V_q(x,y)\lesssim_\delta g_s
$$
由[分离角词](../frame/chamber.md#结论)。对 $x,y\in sK$ 求和并付两次定标标记的 $m^{-1}$，可将两根点腿分别替换为 $C_K f/e$。剩下的一头是到真实终窗的弱桥，另一头是其末图的一条普通桥，标记仍落在所选的 $D$。所以原积分除以 $\mathscr D_q$ 后至多为 $C_{\delta,K}g_s\eta/e^2$。注意 $g_s/e^2=d^{-2}$，因而应乘上 $d^2$。

## 混合导数只付不同点的二荷

有限零场球面图，$N=3,4$，$0<Q_i\le1$，$\sup_i\sum_k J_{ik}\le C_0$。记
$$
            B_Q(i,j)=
               \frac{\langle z_i^2\bar z_j^2\rangle_Q}{Q_i^2Q_j^2},
            \qquad i\ne j .
$$
$z_i$ 含实际半径。则
$$
 \boxed{\qquad
   \partial_{Q_i}^2\log Z_N(Q)\le0,\qquad
   |\partial_{Q_i}\partial_{Q_j}\log Z_N(Q)|
                     \le C B_Q(i,j)\le C'\quad(i\ne j) .
     \qquad}                                                       \tag{2}
$$
首式是在 $i$ 处给定单位方向。余下的图只加一个共同方向、强度为 $\sqrt{Q_i}$ 的实场，场窗为非负的邻边权。由[两种荷源的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，以 $Q_i$ 为变量的配分有非正实根多项式逼近。确实两源同乘 $\sqrt{Q_i}$，平衡给出偶次式，半平面稳定给出场强根全在虚轴。正半轴上的对数凹性取极限即得首式。

次式先用
$$
     \partial_{Q_i}\log Z_N(Q)=\frac{N}{4Q_i}
                    \sum_k J_{ik} V_Q(i,k)
$$
及[双向半径导数 (1)](../traceaxis/slope.md#固定一处投影比例后的双向半径导数)。于是绝对值至多为
$$
         \frac C{Q_i Q_j^2}\sum_k J_{ik} B_j^Q(i,k) .
$$
这里三参数 $B_j^Q(i,k)$ 是指定两臂的一访，区别于上面的归一二荷 $B_Q(i,j)$。因 $i\ne j$，在两条 $i\to j$ 的共表桥之一读第一步，有
$$
  \frac12\langle z_i^2\bar z_j^2\rangle_Q
       =\int_0^{Q_i}\frac{H(Q-t\delta_i)}{H(Q)}
               \sum_k\frac{J_{ik}}2 B_j^{Q-t\delta_i}(i,k)\,dt
       \gtrsim Q_i\sum_k J_{ik} B_j^Q(i,k).
$$
下界把积分限在首半段，配分比由邻边强度和控制。另由[同一导数的两标记式 (2)](../traceaxis/slope.md#积分两侧的导数)，$Q_i|\partial_{Q_i}B_j^Q(i,k)|\le C B_j^Q(i,k)$，因为额外时间至多 $Q_i$。这证明 (2) 中间的比较。

为见最后的常数上界，先把 $i,j$ 的平方半径改为一。在方向配分的未归一分子上，按边指数的多重数展开，各系数非负。在每个标记处两根同号腿须各有一根入射半边与之相配，故每处至少含平方半径的二次幂。配分母在这两颗星上只变有界倍数，得到所需上界。

## 一个关于中段和两头的必要条件

令
$$
 \begin{aligned}
 \mathscr A&=\int_0^1\int_0^1\sum_{i\ne j} U_i V_j
                 B_{q-rU-lV}(i,j)\,dr\,dl,\\
 \mathscr L&=\sum_i\log\left(1+\frac{U_iV_i}{q_i p_i}\right).
 \end{aligned}
$$
对 $\log Z_N$ 作两次积分，负对角舍去。$\prod Q_i^{\kappa-1}$ 的混合差恰为 $-(\kappa-1)\mathscr L$，所以
$$
                 \log\mathscr D_q(U,V)
                         \le C\mathscr A-(\kappa-1)\mathscr L.      \tag{3}
$$
若 $d$ 有正底，(1) 迫使 $\mathscr A\to\infty$ 依 $\Sigma$ 测度。更一般地，若 $\eta/d^2\to0$，每个 $\theta<1$ 都有
$$
   \Sigma\left\{ C\mathscr A-(\kappa-1)\mathscr L
                  \le \theta\log(d^2/\eta)\right\}\to0 .             \tag{4}
$$
先留间隙用 (1)，再撤去间隙即可。这里 $\mathscr A$ 在**真实分量数的整张图**上算，而且同时保留中段与外部的实际时间权。要用 (4) 排除奇异，还需对两组时间间的二荷和给出上界。只对已经分成平面的一块算热响应，尚不足以支付这个量。
