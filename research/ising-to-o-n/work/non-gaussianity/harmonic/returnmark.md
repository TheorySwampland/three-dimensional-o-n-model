# 远行折返保留两枚体窗的真实二荷

**研究推导，待复核。** 取[首越点的远行折返](../overlap/return.md)的三维最近邻零场铁磁单位球面、$N=3,4$，偶周期磁化率端点处先取该温度的偶周期热力学极限。沿 $3/2<\rho<3$ 的[宽二荷纪录](../twoplane/regular.md#结论)取 $R$，写
$$
       p=\limsup_{s\to\infty}\log_s(s^3 b_s),\qquad 1\le p<2.
$$
取支在 $Q=Q_{CR}$ 中的任意非负窗 $w,f$，逐点至多 $C R^{-3}/\sqrt{g_R}$，$G(w,f)$ 有正下界。其普通桥归一为 $\mathbb P$。不假设 W。以下保留二荷轴值的平方根 $b_R$，因而小时间增长的结论不需要再限制磁化率的增长指数。

## 第二根只是时间标记

用[两条旧段](../overlap/return.md#二荷乘一访)的记号。给定 $i,j$，先取 $w\to i$ 及 $j\to f$ 两条共同扣量的桥，未归一测度为 $\Pi_{ij}$，余表为 $q$。写
$$
        M_i=\langle z_i^3\bar z_j\bar z_x^2\rangle_q,\qquad
        r=q_iq_j .
$$
位置均以最大范数计，$L\ge1$，$x$ 与 $i$ 不同。对 $i,x\in Q_{C'R}$，任给 $\epsilon,M>0$，
$$
 \boxed{\quad
   \sum_{\substack{j\in Q,\ j\ne x\\ L\le |j-i|<2L}}
       \int \frac{M_i}{r^{3/2}q_x}\,d\Pi_{ij}
       \ \lesssim_{\epsilon,M}\
                R^\epsilon L^p K(i,x)b_R+R^{-M}.
       \quad}                                                       \tag{1}
$$
这里 $K(i,x)=\langle z_i^2\bar z_x^2\rangle$。常数允许依赖固定大盒倍率。各式按热力学上极限理解。

先去掉逆幂。将三荷读成三条有编号的桥，从 $i$ 到 $j,x,x$，有固定的配对倍数。把 $i\to j$ 接上原来的 $j\to f$，两段在 $j$ 的最后、首次停留合为一次，在这次停留内留一个实际时间切口。于是得到四条从 $i$ 到 $w,f,x,x$ 的共同扣量桥，$i\to w$ 反读。记这份未归一质量为 $\Xi_{i,x}$，$T^{if}$ 为其中到 $f$ 的那条桥的时间。按[实际时间切口](../traceaxis/active.md#普通链的绝对时间)，逐个 $j$ 的积分恰是
$$
                    3!\int T_j^{if}\,d\Xi_{i,x}.
$$
即使同一处有多次访问，所有允许切口的长度之和仍是该点的总时间。若两条旧段另有筛选，直接放开。

给定完整配对和步列，各点停留按单纯形份额分配。在两条旧段读完后，$i,j,x$ 三点的未读份额分别至少有三次、一次、两次接合，另有参数 $N/2$ 的空槽。因此可按[末表逆幂](../overlap/interval.md#先固定数目的旧桥)把三个逆幂的条件积上估为 $C(1+D)^4$，$D$ 是这三点的总接合数。此处是在切开的五条桥上作条件积分，再合并停留。可以只付 $O_M(\log^4 R)$，余误差任意负幂。确实在每个固定 $i,j,x$ 上，将偏大的 $D$ 先以 $e^D$ 吸收，余下的 $e^D$ 矩只付多项式，由[指定配对的边数界 (2)](../reconnect/edgecount.md)及两窗的多项式总权即得。等价地，可将三点的初始平方半径放大固定倍，配分比和固定根权有界，再用五条桥的总质量上界。取 $D>C_M\log R$ 的尾项可先为 $j$ 的求和预留三次幂。

对 $\Xi_{i,x}$ 先读 $i\to f$，其余三条总质量由常数和窗总权上控。于是由[任一格盒的实际时间](../replica/recordtime.md#任意一层的局部时间)，
$$
             T^{if}(i+Q_{2L})\le R^{\epsilon/2}(1+2L)^p
$$
只删去任意负幂质量。例外上可用确定的 $O(R^3)$。最后这四条桥在同一根上全为正号。由[共同交换 (1)](../../xy-cft/endpoint/groups.md#共同交换)指定两枚 $x$ 腿一起抽出，伙伴只能是 $i$ 的两枚腿，故
$$
       \|\Xi_{i,x}\|
             \lesssim \langle z_i^4\bar z_x^2\bar z_w\bar z_f\rangle
             \lesssim K(i,x)\langle z_i^2\bar z_w\bar z_f\rangle
             \lesssim K(i,x)b_R .
$$
末步用[一访盒和 (2)](../twoplane/average.md#结论)，把两窗放大到以 $i$ 为心的固定倍数盒。合并即得 (1)。交换 $i,j$ 及 $w,f$ 后也成立。若分别抽出两枚远腿，末项只会得到 $K(i,x)g_R$。

## 先去远处再返回

用[首越两侧](../overlap/cut.md#结论)的高度、$u_b$、$t,s$、$i=I_t,j=I_s$ 和 $D(t,s)$，高度在有关大盒上有固定 Lipschitz 常数。记 $l=|i-j|$。若 $d\ge C_0 L$，$C_0$ 充分大，$1\le d\lesssim R$，则
$$
 \boxed{\begin{aligned}
 &\frac1R\int db\,
       \mathbb E_{\mathbb P}\int_{t<u_b<s}
          \mathbf1_{\{i,j\in Q,\ L\le l<2L,\ d\le b-H(i)<2d\}}
                D(t,s)\,dt\,ds\\
 &\qquad\lesssim_\epsilon
       R^\epsilon R^2 b_R L^p d^3 b_{\lfloor c d\rfloor}^2
      \ \lesssim_\epsilon R^{p-1+\epsilon}L^p d^{2p-3}.
 \end{aligned}}                                                     \tag{2}
$$
可在首越以前要求不离开有关大盒，或要求高度的延拓保持[前往环带的蕴含](../overlap/return.md#把中段的远行留下)。$c>0$ 是足够小的固定数。

确实固定 $i,j$ 切开两外段。按所引环带计数，$i\to j$ 的中段命中费用至多
$$
         \frac{C}d\sum_{c_1d/2\le|x-i|\le c_1d}
                  \langle z_x^2\bar z_i\bar z_j\rangle_q/q_x .
$$
乘 $K_q(i,j)/r^2$，用[二荷乘一访 (1)](../overlap/return.md#二荷乘一访)，每个 $x$ 的被积量上界为
$$
                 \sqrt{\frac{M_i}{r^{3/2}q_x}
                             \frac{M_j}{r^{3/2}q_x}}.
$$
这里 $M_j$ 在**同一**余图上读。高度积分至多付 $d$，抵消环带分母。对两旧段和 $i,j,x$ 的求和一起用 Cauchy。在 $M_i$ 侧先固定 $i,x$ 后求和 $j$。在 $M_j$ 侧，$x$ 仍在离 $j$ 距离介于两个固定倍 $d$ 之间的环带，可先放大环带再固定 $j,x$ 求和 $i$。两侧均用 (1)，有 $O(R^3 d^3)$ 对，$K$ 用轴值上界。再除 $R$ 得 (2)，取初始小量充分小以吸收幂上界的损失。

## 只用当前半径以前的时间包络

令
$$
          P_R=1+\max_{1\le h\le R}h^2 b_h .
$$
改用 $CR$ 作上端至多差固定倍数。给定任意 $0<\delta<1$，有 $a_\delta>0$ 使
$$
 \boxed{\quad
  \frac1R\int_{-C'R}^{C'R}\!\!db\
    \mathbb E_{\mathbb P}\int_{t<u_b<s}
       \mathbf1_{\{i,j\in Q,\ i\ne j,\
                     \max(l,b-H(i))\ge R^\delta\}}
                         D(t,s)\,dt\,ds
                    \lesssim P_R^4 R^{-a_\delta} .
       \quad}                                                       \tag{3}
$$
这里不先假设全序列的 $p$ 小。具体说明三个局部替换。

1. 在 $Q$ 的固定倍盒内，任一边长 $L$ 的盒，普通桥的总时间至多 $R^\epsilon P_R L$，除去任意负幂质量。确实[格盒时间的分离高矩](../replica/recordtime.md#分离高矩)中在距离 $h$ 处可取 $B(h)\lesssim P_R h^{-2}$，用的平滑指数取大于二。该页三维格盒的分格递推取固定奇数 $k$ 充分大，分离项为 $C_{k,A}P_R^k L^k$，集中项至多 $C_k A^3 F(L/A)$，$A$ 为固定细分数。先取 $k>3$ 再取 $A$ 充分大，得 $F(L)\lesssim_k P_R^k L^k$，增大 $k$ 即得所称界。故 (1) 的 $L^p$ 可换成 $P_R L$，(2) 的右端可换成 $C_\epsilon R^\epsilon P_R^4 L/d$。
2. 两座边长 $\asymp L$、相隔同阶的格胞间，[末图的占时质量 (3)](../arrival/rectangle.md#结论)可上估为 $R^\epsilon P_R^3$，含对数时间。确实在该页 (4) 的分离位置上，每个三荷中心用 $B(h)^{3/2}\lesssim P_R^{3/2} h^{-3}$，两侧各 $m$ 处只多付 $P_R^{3m}$。两边同时作极大子胞选择时，单项和的分母用 $P_R^3(ab)^\xi$，$\xi>0$ 任给小量，子胞比例中 $P_R$ 相消。小到不收分离价格的侧，仍可多付这份 $P_R^{3/2}$。于是按该页同一抽样证明即可。
3. 在 $l\ge R^{\delta/2}$，取[分离档证明](../overlap/cut.md#把不同余图拉回共同末图)中的真点指数 $a>0$。对于 $b-H(i)\le l^{1+\kappa}$，该页 (3) 的上界在距离档 $L$ 上至多
   $C_\epsilon R^\epsilon P_R^4 L^{\kappa-a}+O(R^{-10})$。
   这是因为路径经过的小胞数至多 $C_\epsilon R^{1+\epsilon}P_R/L$，使用第 1 步及速度界。每对胞再付第 2 步。取 $0<\kappa<\min(a/2,1)$。其余档中 $L/d\lesssim R^{-\kappa\delta/2}$，使用第 1 步的远行式。取足够小的 $\epsilon$ 后对二进档求和即得 (3)。

从而在[真首越](../overlap/front.md#假设和结论)的几何下，仍令 $\mathcal C$ 表整路留在固定倍数盒内，$q$ 只扣到真首越入步为止。取 $0<\delta<1/10$，则任给 $K\ge1$，
$$
   \boxed{\qquad
     \frac1R\int_J \mathbb P\{\mathcal C,\
                   G_q(y,f)>K\sqrt{g_R}\}\,db
            \lesssim P_R^4 R^{-a_\delta}+
                         K^{-1}P_R R^{4\delta}.
          \qquad}                                                   \tag{4}
$$
取 $r=\lceil R^\delta\rceil$。首越以前离高度不超过 $r$ 的已访点数，加上 $y$ 本身，按高度积分再除 $R$ 的期望至多 $C r P_R$，使用[一访盒和](../twoplane/average.md#结论)及[命中时间](../traceaxis/slope.md#同一点的时间分布)。把这些点的半径 $2r$ 盒合并为 $U_b$，同样的 $|U_b|$ 平均至多 $C r^4 P_R$。在后段末次离开此并集处分开，按[只比较外侧段](../overlap/front.md#只比较外侧段)的积分式，外段对数费用大于一的部分由 (3) 支付。余下后段总质量至多 $C |U_b|\sqrt{g_R}$。$U_b$ 在入步已知，故在所测事件上相对完整后段质量至多 $C|U_b|/K$，按原桥概率积分得 (4)。

故若所选列满足 $P_R=R^{o(1)}$，则 (4) 对 $K=R^\epsilon$ 给任意固定正幂的相对上界。可接[末步首越的总质量](../overlap/front.md#末步首越的总质量)的同一次截断，得到 $\sum_{y\in Q}B_y\gtrsim_\epsilon R^{1-\epsilon}/\sqrt{g_R}$。这里是局部条件推论，尚未取得这样的半径列。全局上指数已有[下界 $p\ge9/8$](../returnpath/midpoint.md#二荷时间)，故不能把全局 $p=1$ 当作待排除的主情形。
