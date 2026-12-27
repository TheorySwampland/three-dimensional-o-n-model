# 远行折返保留两枚体窗的真实二荷

**研究推导，待复核。** 取[首越点的远行折返](../overlap/return.md)的三维最近邻零场铁磁单位球面、$N=3,4$，偶周期磁化率端点处先取该温度的偶周期热力学极限。沿 $3/2<\rho<2$ 的[宽二荷纪录](../twoplane/regular.md#结论)取 $R$，写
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

## 首越响应只用时间增长

给定任意 $0<\delta<1$，当 $p\le1+\eta_\delta$，$\eta_\delta>0$ 充分小时，有
$$
 \boxed{\quad
  \frac1R\int_{-C'R}^{C'R}\!\!db\
    \mathbb E_{\mathbb P}\int_{t<u_b<s}
       \mathbf1_{\{i,j\in Q,\ i\ne j,\
                     \max(l,b-H(i))\ge R^\delta\}}
                         D(t,s)\,dt\,ds
                    \lesssim R^{-c_\delta} .
       \quad}                                                       \tag{3}
$$
先取[分离档 (1)](../overlap/cut.md#结论)在截断 $\delta/2$ 下给出的 $\kappa>0$，限制 $p\le1+\kappa$。当 $l\ge R^{\delta/2}$ 且 $b-H(i)\le l^{1+\kappa}$ 时已经得到结论。其余档中 $L/d\lesssim R^{-\min(\kappa,1)\delta/2}$。由 (2)，与 $p=1$ 时的 $L/d$ 相比至多多付 $O(R^{4(p-1)+\epsilon})$。取 $4\eta_\delta+\epsilon<\min(\kappa,1)\delta/2$，对二进档求和即得 (3)。

从而在[真首越 (1)](../overlap/front.md#假设和结论)的几何下，仍令 $\mathcal C$ 表整路留在固定倍数盒内。对任意 $\epsilon>0$，存在 $\eta(\epsilon),c(\epsilon)>0$，当 $p\le1+\eta(\epsilon)$ 时有
$$
   \boxed{\qquad
     \frac1R\int_J \mathbb P\{\mathcal C,\
                   G_q(y,f)>R^\epsilon\sqrt{g_R}\}\,db
                           \lesssim_\epsilon R^{-c(\epsilon)} .
          \qquad}                                                   \tag{4}
$$
这里 $q$ 只扣到真首越入步为止。确实取 $0<\delta<\min(\epsilon/12,1/10)$，再限 $\eta(\epsilon)\le\min(\eta_\delta,\delta/2)$。首越以前离高度不超过 $r=\lceil R^\delta\rceil$ 的已访点数，加上 $y$ 本身，按高度积分再除 $R$ 的期望至多 $C_\delta r R^{p-1+\delta/4}$，使用[一访盒和](../twoplane/average.md#结论)及[命中时间](../traceaxis/slope.md#同一点的时间分布)。因此超出 $R^{3\delta}$ 的部分有幂小费用。把这些点的半径 $2r$ 盒合并，点数至多 $C R^{6\delta}$。在后段末次离开此并集处分开，按[只比较外侧段](../overlap/front.md#只比较外侧段)给出的相同积分式，外段对数费用大于一的部分由 (3) 支付。余下后段总质量至多 $C R^{6\delta}\sqrt{g_R}$，相对所测门槛有幂小余量。

特别当 $p=1$，(4) 允许任意固定正幂。此时可接[末步首越的总质量](../overlap/front.md#末步首越的总质量)的同一次截断，得到 $\sum_{y\in Q}B_y\gtrsim_\epsilon R^{1-\epsilon}/\sqrt{g_R}$。本页没有将右侧进一步换成 $R^{2-o(1)}$。
