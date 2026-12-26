# 第三窗沿整桥的总变差和一枚弱点

**研究推导，待复核。** 接[换端以前保留第二根真桥](reserve.md#换端以前保留第二根真桥)。取有限零场铁磁球面图，$N=3,4$，初始单位半径，各点入射边强度和至多固定常数。保留 $V,\mu_{wf}$ 的单色 $\sqrt2$ 规范，写 $z_i=s_i^1+\mathrm i s_i^2$，给两枚非负窗 $w,f$。下文各常数只需依赖该入射强度上界。

## 结论

沿 $w\to f$ 普通桥记 $B$ 为 $V_t(f,f)$ 的全程总变差，$V_*$ 表末图二点。令 $M=V(f,f)$，$x$ 为任意格点。则
$$
 \boxed{\begin{aligned}
   \int B\,d\mu_{wf}
        &\lesssim
         M^{2/5} \sum_i V(w,i)V(i,f)^{11/5},\\
   \int V_*(x,f)B\,d\mu_{wf}
        &\lesssim
         M^{7/10} V(x,f)^{2/5}\sum_i V(w,i)V(i,f)^{11/5}.
 \end{aligned}}                                                     \tag{1}
$$
第二行允许 $x=i$。特别在 $w\to x$ 桥上，$P_t=V_t(f,f)$，由[双端代价 (3)](reserve.md#三四分量的双端估计)，
$$
  \eta^2\mu_{wx}\{\sup_t|P_t-P_0|\ge\eta\}
       \lesssim \eta V(w,f)V(x,f)
           + M^{7/10}V(x,f)^{2/5}\sum_i V(w,i)V(i,f)^{11/5}.       \tag{2}
$$
这里没有对 $\eta$ 取小幂，也不对弱端响应计对数。第二行对点 $x$ 求和时，不能直接把有权幂和换成窗响应的 $2/5$ 次幂。

## 在实际时刻切开

在 $i$ 切开，已读前段的表为 $q$。由[双向半径导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)，
$$
          |\partial_{q_i}V_q(f,f)|
                          \lesssim q_i^{-2} U_i(q),
                  \qquad U_i(q)=\langle z_i^2\bar z_f^2\rangle_q ,
$$
各腿含当前半径。前段带此次已付的停留，恰是 $w\to i$ 的普通桥。故 (1) 左边的两项分别至多为常数倍的
$$
            \sum_i\int q_i^{-2} U_i(q) D_i(q)\,d\mu_{wi},
\qquad D_i(q)=
   \begin{cases}
           V_q(i,f),\\
           \tfrac12\langle z_i z_x\bar z_f^2\rangle_q .
   \end{cases}                                                      \tag{3}
$$
第二行先将 $i\to f$ 接完，再在真实末图读 $x\to f$，所以是同一张表的两条指定桥，不是乘积。

把 $q$ 球面分成二维角块与 $N-2$ 维补块。角块平方振幅记为 $b$，角矩用帽表示。分别以 $H_b,L_b,S_b$ 记
$$
        \widehat{z_i^2\bar z_f^2}_b,\qquad
        \widehat{z_i\bar z_f}_b,\qquad
        \widehat{z_i z_x\bar z_f^2}_b .
$$
在 $q$ 固定时，这三项随 $b$ 递增。$q_i^{-2} U_i(q)$ 可由把 $b_i$ 单独改成一后的 $H_b$ 的条件平均上控到固定倍。确实分子在 $i$ 的两枚同号腿至少需要另两枚半腿，含因子 $b_i^2\le q_i^2$，其余均为平方半径的非负系数，分母只变固定倍。再用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)将这项与 $D_i(q)$ 的条件平均合为同一张角图上的乘积。

此时前段可按[共同扣量](../traceaxis/color.md#一份公共的底层测度)归给补块，$b$ 不动。所有角图因子都是原 $b$ 的递增函数，补块前段的质量则递减。于是在初始振幅律再用一次格条件，可将前段单独平均为 $V(w,i)$。最后在剩下的角图平均撤销 $i$ 的升高，仍只付固定倍数。具体地只限 $b_i\in[1/4,1/2]$，给出其余位置后该事件概率有统一正底。固定窗标签用[带荷分子的局部占用](../../switch/visit/mark.md#余荷固定时的边占用矩)即可比较升高和限制后的分子，边强总和有界足够；也可见[四点升半径](current.md#热项的一份三荷)。对原始 $b$ 律以 $\mathbb E$ 记平均，故 (3) 分别至多为
$$
            C\sum_i V(w,i)\mathbb E[H_b L_b],
       \qquad C\sum_i V(w,i)\mathbb E[H_b S_b].                      \tag{4}
$$

## 同一负源的三荷和四荷

暂省略 $b$，记 $M_b=\widehat{|z_f|^2}$。以下均只用[同一张角图的和差](../continuation/budget/response.md#同一张角图上的递推)及[固定同号源的逐腿比较](../traceaxis/exchange.md#全部负腿取真实终点窗)。后者在本处的形式为
$$
    C_b(\mathbf v)=\widehat{\left(\prod_{l=1}^m z_{v_l}\right)
                                                          \bar z_f^m},
       \quad C_b(\mathbf v,f,\ldots,f)
          \le\frac{(m+n)!}{m!} C_b(\mathbf v)M_b^n,                  \tag{5}
$$
其中添了 $n$ 枚 $f$。同样的逐腿比较适用于真实全图。特别地，对固定非负实 $a$ 和固定 $m$，
$$
          \mathbb E[C_b(\mathbf v) M_b^a]
               \lesssim_{a,m} M^a\prod_{l=1}^m V(v_l,f).
                                                                    \tag{6}
$$
对于整数 $a$，先在角图用 Ginibre 把乘积上控为带 $a$ 枚中性窗对的一份角矩，因为 $|z_f|^2$ 是余弦字符的非负组合。平均后用全图的 (5) 及逐腿比较。一般 $a$ 在相邻整数间插值。

由 $L^4\le H M_b$ 及
$$
      H^2 L^2
            \le C_b(i,i,i)\widehat{z_i\bar z_f |z_f|^2}
            \le 2 C_b(i,i,i)L M_b
$$
可得 $HL^5\le 2 C_b(i,i,i) M_b^2$。对 $HL=H^{4/5}(HL^5)^{1/5}$ 用 Hölder、(6)，得
$$
                 \mathbb E[HL]\lesssim V(i,f)^{11/5} M^{2/5}.      \tag{7}
$$

对于第二项，取初始荷 $2i$，每步等概率加减 $i+x$，窗腿按实际乘入。以 $j$ 记已加减的净次数，停于 $1,-4$。则
$$
      H S^4
         \lesssim C_b(i,i,i,x)^{4/5}
               C_b(i,i,x,x,x,x)^{1/5}\, M_b^{14/5}.                \tag{8}
$$
具体地，带当前标签的角矩乘 $S$，用和差上控为两个后继角矩的几何平均。到达 $1$ 时有 $3i+x$，到达 $-4$ 时取共轭后有 $2i+4x$，点处多余的相消半径至多一，保留所写标签的实际半径。经过 $n$ 步时，窗标签总共 $2(n+1)$ 枚，因此两种终枝分别多出 $n-1,n-2$ 枚中性窗对。停时均值为四，两种概率为 $4/5,1/5$，故中性窗对的平均数是
$$
                        4-\tfrac45-\tfrac25=\tfrac{14}5.
$$
由 (5) 每枝除去这些窗对的常数至多 $\exp(C(n+1)\log(n+2))$；停时有指数尾，所以按枝概率取几何平均后常数仍有限。先在第 $m$ 步强制停止，未到两端的角矩用绝对值和 $\|f\|_1$ 的相应次幂上控，再令 $m\to\infty$，即可使用上述指数。零值情形可直接由连续性处理。

因此对 $HS=H^{3/4}(HS^4)^{1/4}$，用 (6) 及 Hölder 得
$$
           \mathbb E[HS]
              \lesssim V(i,f)^{11/5}V(x,f)^{2/5} M^{7/10}.          \tag{9}
$$
确实 $i$ 上的次数为 $2(3/4)+3(1/5)+2(1/20)$，$x$ 上为 $1/5+4/20$，窗内配对 $14/20$。将 (7)、(9) 代回 (4) 得 (1)。
