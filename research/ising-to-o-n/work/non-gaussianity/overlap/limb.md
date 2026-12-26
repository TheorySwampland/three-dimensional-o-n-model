# 两条弱臂及另外任意固定条内桥的占时

**研究推导，待复核。** 在[放大小盒](../frame/zoom.md)的定标中保留两根同号远腿的四点费用。以下上界不用 W，内端纪录可宽至 $3/2<\rho<3$。直接桥切开时要求至少一枚标记。

## 结论

三维零场最近邻铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度偶周期热力学极限。用[两团逐点界](../onset/pin.md)的记号和合格半径。取内端半径 $r$，记 $a=g_r\asymp a_r$，$b=b_r$。全部内位置在同一个固定倍数的 $r$ 盒 $D$ 中，非负内磁窗逐点至多 $C/(r^3\sqrt a)$。两远点 $x,x'$ 到 $D$ 距离均与合格的 $R$ 可比，间距与合格的 $s\le R$ 可比，或两点重合时约定 $d_s=1$。记
$$
       A=g_R,\qquad \Lambda=b_R^2/d_s,\qquad m=\Lambda/b .
$$
可设 $r/R$ 充分小，以便在 $D$ 的固定扩大上用同样的远点估计。这覆盖放大小盒时的全部固定内窗。

用[普通桥同表测度](../traceaxis/active.md#普通链的绝对时间) $\Pi$，两根远端分别接到两枚内窗，还允许加入任意固定条普通内窗间的指定桥。全部真实路径的总定标占时记作 $L_D=\sum_\gamma T_D^\gamma/(r^3b)$。对任何固定 $0\le p<\infty$，
$$
     \boxed{\qquad \limsup_{\rm vol}\int L_D^p\,d\Pi
                                    \lesssim_p m .\qquad}          \tag{1}
$$
常数可依赖内窗上界、几何、纪录常数及桥数。另设 $\Pi'$ 只开一条从 $x$ 到 $x'$ 的直接桥，再加入任意固定条普通内桥，$L$ 为这条直接桥自身在 $D$ 的定标占时。则
$$
     \boxed{\qquad \limsup_{\rm vol}\int L^p\,d\Pi'
                    \lesssim_p m\qquad (1\le p<\infty).\qquad}     \tag{2}
$$
(2) 也可保留任意固定阶的末图磁矩，在末图再作指定配对即可。两式可对外端取非负混合，右边按原质量混合。放大小盒后 (1) 的单位与[实际双臂质量](../frame/zoom.md#结论)等价，不必与两份单臂质量之积等价。

## 双荷和内窗

用 $C(P)$ 表平面荷表矩，允许内窗作普通腿。以下 $k=2n-1$ 是充分大的固定奇数，也允许 $k=1$。取 $k$ 处相距至少 $l$ 的标记，$1\le l\le r$，其中 $n$ 处构成 $I$，其余为 $J$。令
$$
        P=x+x'-2\sum_{i\in I}i+2\sum_{j\in J}j+
                           \sum_{\ell=1}^c (f_\ell-h_\ell),
          \qquad V=b(r/l)^\rho ,
$$
$c$ 固定，$f_\ell,h_\ell$ 是内磁窗，不要求与标记隔开。则
$$
            C(P)\lesssim_{k,c} m V^k (r/l)^{3\rho}.                \tag{3}
$$
这一类表包括 (1) 中在任一指定桥上按真实次序切开 $k$ 枚标记的上界。令远腿都为正，标记交替为负、正双荷，首尾负。若切一条弱臂，另一条弱臂仍接负磁窗，被切臂的内端改为正。若切一条内桥，则这条内桥的两枚端都取正，另两弱臂的内端都取负。(2) 中切直接桥也属于同类。每段都接异号，指定收缩按[真实时间切口](../traceaxis/active.md#普通链的绝对时间)接回。放开收缩只添非负项，次数常数允许依赖 $k,c$。

给出 (3) 的细节。在包含内端和近处辅助点的盒中有
$$
       C(x+x'-i-j)\lesssim ma,\qquad
       C(x+x'-2i)\lesssim mb,\qquad
       G(x,i)\asymp A ,
$$
由[逐点界 (1)](../onset/pin.md#结论)。取 $l$ 充分大，留 $w\in I$，$p_i=i+\lfloor l/L_0\rfloor e_1$，$L_0$ 大固定。按[两种读数 (5)](../../xy-cft/endpoint/two.md#保留两种读数的标记估计)，有
$$
 \begin{gathered}
      Q=x-w+\sum_{i\in I\setminus\{w\}}(p_i-i),\qquad
      H=g_{\lfloor l/L_0\rfloor},\quad H'=g_{\lfloor l/(8L_0)\rfloor},\\
      C(Q)\gtrsim A H^{n-1},\qquad
                 a\lesssim H\le H'\lesssim a(r/l)^\rho .
 \end{gathered}
$$
冻结 $x$ 及每个 $i\in I$ 的一枚负腿，用[带背景交换 (4)](../../large-charge/labelexchange.md#多标签交换)交换 $x'$。下表各行两列相乘再求和，给 $C(P)C(Q)$ 的固定倍数上界。写 $\lambda=A/\sqrt a$。
$$
 \begin{array}{c|c|c}
   t & C(P-x'+t)& C(Q+x'-t)\\ \hline
   j\in I &\lambda\sqrt{H'}\,V^{k-1}
      &m b H^{n-1}+m a V H^{n-2}(H'/H)\\
   h_\ell &\lambda V^k &m\sqrt a H^{n-1}\\
   p_i &\lambda\sqrt{H'}\,V^k &m a H^{n-2}
 \end{array}                                                        \tag{4}
$$
$n=1$ 时首行第二项及末行不用。交换到 $j$ 或 $h_\ell$ 是移交一枚负腿，交换到 $p_i$ 是换回一枚正腿。

* 中列只有一根远腿。用[带窗递推](../offdiagonal/window.md#把窗当作单腿)及[同号远腿的普通权 (2)](../arrival/remote.md#任意固定数目的同号远腿)。每枚内窗付一，远腿付 $\lambda$，剩余普通点付 $\sqrt{H'}$，每枚双荷付 $C V$。此处只用逐腿权，不用后者对标记位置的积分。确实以 $3/2<\rho<3$ 为[首个倍增的指数](../twoplane/envelope.md#分离多点)，在最小距离 $\lfloor l/(2L_0)\rfloor$ 下每一枚二荷只需上述费用。远腿配内窗、普通点分别至多 $C\lambda,C A$，和一枚内窗同接双荷至多 $C\lambda b$，由[壳上界 (3)](../twoplane/regular.md#结论)在内盒求和。和辅助点同接双荷按同一壳上界在辅助距离计。因远腿仅有一枚，无两远腿在一份三点内的费用。
* 右列首尾两行就是[单桥的交换表 (4)](../onset/visit.md#两枚普通远端与奇数枚切口)。中行在 $Q$ 上另加 $x'-h_\ell$。按[共同抽取两枚同号腿](../../xy-cft/endpoint/exchange.md#同号的两根远腿)，若 $h_\ell$ 在两负伙伴中，近窗权重和至多 $C/\sqrt a$，故四点付 $C m\sqrt a$，余下普通配对付 $C H^{n-1}$。若不在，两负伙伴都是普通点，四点付 $C m a$，其余配对中 $h_\ell$ 配一个点付 $C\sqrt a$，剩下 $n-2$ 对各付 $C H$。两项均满足表中上界。
* 除以 $C(Q)$ 后，首行的两项在 $mV^k$ 以外至多留下 $\sqrt{H'/a}\,b/V$ 和 $\sqrt{H'/a}\,(a/H)(H'/H)$，末行只留下 $\sqrt{H'/a}\,a/H$。这证明 (3)。有界 $l$ 时，直接共同抽取两枚远腿，给出的四点至多 $C m$，不论伙伴是点还是窗。其余普通配对有界，且 $V\gtrsim1$。对没有标记的 (1)，同样抽取，只需两枚内窗作伙伴，给出 $p=0$ 的上界。

## 分格

仅看一条被切的桥。对 (2)，$k=1$ 在 (4) 中取 $l=r$，求和后得到 $\int T_D\,d\Pi'\lesssim m r^3 b$，按热力学上极限读。现在取充分大奇数 $k$，使 $\gamma=k(3-\rho)-3-3\rho>0$。把 $D$ 放进固定倍数的大盒按因子 $L_1$ 逐层分格。记 $F(q)$ 为各边长 $q$ 的子胞中该桥在 $D$ 部分的实际时间 $k$ 次方之和，按所取未归一表积分，再取体积上极限。由[按时间抽点](../onset/visit.md#分格与带一访的条件律)，
$$
    F(q)\le (54k^2)^k F(q/L_1)
          + C_{k,L_1} m (r^3 b)^k (q/r)^\gamma .
$$
确实每个父胞按时间独立选 $k$ 点，分离概率至少一半时，用 $l\asymp q/L_1$ 的 (3)，所有父胞合计有 $O(r^3 q^{3(k-1)})$ 份位置。否则一个子胞承载至少 $1/(54k^2)$ 的时间份额。可先把总盒宽取为 $L_1$ 的幂，顶层若超过 $r$ 只分到边宽不大于 $r$ 的固定个子盒再用幂和上界。

底层在 (1) 用每点 $T_i\le1$ 和零阶，在 (2) 用 $T_i^k\le T_i$ 和一阶，均至多 $C m r^3$。由 $b\gtrsim r^{-\rho}$，取 $L_1^\gamma>2(54k^2)^k$ 后求和给出 $k$ 次界。各桥求和及对零阶或一阶插值即得两式。
