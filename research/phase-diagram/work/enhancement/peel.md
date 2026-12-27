# 四分量整星的逐色响应由本点二阶响应控制

研究推导，待复核。直接接[固定一根绝对坐标](../rim/pin.md)、[两块圆周的双副本](../anisotropy/replica.md)及[三分量整星](../turn/mono.md)。本页在四分量得到相同的整星界，只多用本点的度数上界。这里不需要[一束场的普通圆周判据](../turn/ladder.md)在一般图上成立。

有限图，四分量，实际长度 $\sqrt{q_j}\in(0,1]$，作用
$$
                 \sum_{jk} J_{jk}s_j\cdot s_k+\sum_j h_j X_j
$$
中各系数非负。$F=X_f=\sum_j f_j X_j$，$f_j\ge0$。记 $Y$ 为任一单位横轴。只假定指定点 $i$ 的 $h_i+\sum_j J_{ij}\le B$，正强度邻点数至多 $\Delta$。令
$$
           D_i(f)=\operatorname{Cov}(F,X_i^2-Y_i^2).
$$
则
$$
 \boxed{\quad
      f_i E X_i+h_i\operatorname{Cov}(F,X_i)
        +\sum_j J_{ij}\operatorname{Cov}(F,X_iX_j-3Y_iY_j)
                              \le C_{B,\Delta}\, D_i(f)/q_i .
          \quad}                                                    \tag{1}
$$
每个 $X$ 键项非负，每个 $Y$ 键项非正。故这也支付整颗星各轴导数绝对值之和，特别支付 $2q_i|\partial_{q_i} E F|$。$B$ 和 $\Delta$ 以外不读图的大小、场和其它键，也不需正强度或长度下界。

关键是只在本点其余长度为零时估计含场坐标的大次数。删去本点后仍为有同向场的各向同性四分量图，可以在另一个点上再固定一根绝对坐标。一个实坐标字中每出现一对同位置的腿，就能逐对剥掉。最后剩下的不同位置数有固定上界。

## 任意实坐标字的条件协方差与剥腿

先在任意一张上述四分量图上取一处 $j$，$b=X_j^2$。令 $F_0,M$ 是任意非负系数纵向实坐标多项式，允许 $j$ 出现在两者内。则 $E[F_0\mid b],E[M\mid b]$ 都非负不减，且 $\operatorname{Cov}(F_0,M\mid b)\ge0$。特别在 $M$ 是一项乘积、系数为一时，
$$
 \begin{gathered}
     0\le E[bM]\le E M,\qquad
     0\le\operatorname{Cov}(F_0,bM)
          \le\operatorname{Cov}(F_0,M)+\operatorname{Cov}(F_0,b).
                                                                    \tag{2}
 \end{gathered}
$$
确实，如[硬钉两号](../rim/pin.md#钉一根绝对坐标)，给定 $b$ 后利用绕 $X$ 的转动，使 $j$ 点取
$$
               (\sigma\sqrt b,0,\sqrt{q_j-b},0)
$$
且 $\sigma$ 原先验为公平号。第一圆周在 $j$ 钉住角 $0,\pi$ 的等先验，可令额外 $t\cos(2\theta_j)$ 的 $t\to+\infty$ 实现。第二圆周只钉一处方向，可先让这处角均匀再作共同转动。其余位置仍为两块圆周。$F_0,M$ 均为第一块非负类，因为实坐标乘积只需展开成非负系数的余弦词。因此
$$
     g(b)=E[F_0\mid b],\quad m(b)=E[M\mid b]
$$
都非负不减，且 $\operatorname{Cov}(F_0,M\mid b)\ge0$。这些结论也可直接用[双副本 (1)](../anisotropy/replica.md)得到，增加 $b$ 时第一块入射系数及本点外腿增加，第二块入射系数减小。$M$ 为单项乘积时 $m\le1$，所以 $m+b-bm$ 不减，给
$$
     \operatorname{Cov}(g,bm)\le\operatorname{Cov}(g,m)+\operatorname{Cov}(g,b).
$$
条件协方差项用 $b\le1$ 即得 (2)。只固定了一个点的一个绝对坐标。

令 $L=\sum_j p_j X_j$，允许一个额外的 $X_*=1$，$p_j\ge0$，$\sum p_j\le B$，含常数在内至多 $d$ 个位置。记
$$
          C_m=\operatorname{Cov}(F_0,L^m),\qquad T_m=E L^m .
$$
对 $m\ge2$ 有
$$
 \begin{aligned}
  C_m&\le
     \sum_{\substack{s\le\min(d,m)\\ s\equiv m\ (2)}}
               \binom ms B^{m-s} C_s+\binom m2 B^{m-2} C_2,\\
  T_m&\le
     \sum_{\substack{s\le\min(d,m)\\ s\equiv m\ (2)}}
               \binom ms B^{m-s} T_s .                              \tag{3}
 \end{aligned}
$$
逐个有序字使用 (2)，每处只留下奇偶决定的零或一枚。按剩余位置数 $s$，先选这些标号，其余标号放开求和，花 $B^{m-s}$。协方差在删同点两枚时多付对应的 $\operatorname{Cov}(F_0,X_j^2)$。按被删的两枚选标号，求和时用 $\sum p_j^2\operatorname{Cov}(F_0,X_j^2)\le C_2$。常数位置无此费用。所有放开的项非负。

## 先到含场轴，再只补很短的横向长度

回到原图。将本点改成
$$
                  (\sigma\sqrt{q_i u},0,\sqrt{q_i v},0),
                   \qquad 0\le u,v\le1
$$
其余不变，公平号仍是先验。记配分为 $Z(u,v)$，磁化窗均值为 $G(u,v)$。它们分别为整幂级数和实矩形上的光滑函数。按
$$
      a=X_i^2/q_i,\qquad
      \phi(a)=E[F\mid a]=G(a,1-a)
$$
作条件化，$G$ 随 $u$ 不减、随 $v$ 不增。更精确地，
$$
         Z^2\partial_u G,\qquad -Z^2\partial_v G
$$
关于 $u,v$ 有非负幂级数。确实在两块圆周的双副本里保留含场块在本点的硬钉两号，另一块角仍均匀。用 $2u\partial_u,2v\partial_v$，每次只添一枚该块入射项的差，第一种还有外腿直接求导的非负项。按[双副本的逐项展开](../anisotropy/replica.md#逐点展开)，每个次数的未归一系数有正确符号。在 $i$ 两块的长度是常数，可把其幂放在系数中。先用 $t\cos 2\theta_i$，除去对应先验常数再取硬钉极限，各固定阶系数由有界积分收敛。按本点两块分别反号，只有 $\sqrt u,\sqrt v$ 的偶次保留，直接求导项还可用单份角的 Fourier 正性。$Z$ 在实矩形上与 $Z(0,0)$ 一致可比，因改变本点只影响有界总强度。

取 $b_0=1/4$，$0<\delta<1/4$。上述符号特别给
$$
 \begin{aligned}
    0\le G(u,0)-G(u,\delta)
      &\le C_B\delta [G(u,0)-G(u,1-b_0)],\\
    G(1,0)-G(0,0)&\le C_B[G(1,0)-G(b_0,0)] .                        \tag{4}
 \end{aligned}
$$
即把前一段上非负不减的未归一导数积分与后一段比较，再放回配分。

接着只在 $v=0$ 估计 $u$ 靠近一的导数。删去 $i$ 的原图满足上节条件。在该图取
$$
     F_0=F-f_iX_i,\qquad
     L=\sqrt{q_i}\Big(h_i+\sum_jJ_{ij}X_j\Big),\qquad d\le\Delta+1 .
$$
这里 $F_0$ 只读剩余点。对 $\sigma$ 求和得
$$
  \begin{aligned}
   N(u)&:=\frac{Z(u,0)}{Z(0,0)} [G(u,0)-G(0,0)]\\
       &=\sum_{n\ge1}u^n\left[
            \frac{C_{2n}}{(2n)!}
                 + f_i\sqrt{q_i}\frac{T_{2n-1}}{(2n-1)!}\right].
  \end{aligned}
$$
由 (3) 有 $N'(1)\le C_{B,\Delta} N(1)$。具体地，固定 $s$ 时右端的二项式除以 $m!$ 后是 $1/[s!(m-s)!]$，加上导数所需的 $n\le m+1$ 后求和至多花 $e^B(s+1+B)/s!$。所余的有限个 $C_s,T_s$ 均已带相同奇偶出现在 $N(1)$，其中 $C_0=0$。另付的 $C_2$ 一样处理。分母 $Z(u,0)/Z(0,0)=E\cosh(\sqrt u L)$ 至少为一且不减，故
$$
        G(1,0)-G(1-\delta,0)
                  \le C_{B,\Delta}\delta [G(1,0)-G(0,0)].
$$
和 (4) 合并，在 (4) 首行取 $u=1-\delta$，用 $G(1-\delta,1-b_0)\ge\phi(b_0)$ 以及 $G(b_0,0)\ge\phi(b_0)$，得到
$$
       0\le\phi(1)-\phi(1-\delta)
                \le C_{B,\Delta}\delta [\phi(1)-\phi(b_0)].           \tag{5}
$$
要点是第二块只从零长度补到平方长度 $\delta$，这一步无需其高端导数估计。

## 收取端点费用

将 $a$ 的边缘写成 $\nu$，与 $\operatorname{Beta}(1/2,3/2)$ 有一致上下密度比。记 $d_i=\operatorname{Cov}_\nu(\phi,a)$。取只读 $B,\Delta$ 的固定小 $\delta$ 使 (5) 末式系数至多 $1/2$。在 $a\ge1-\delta$ 和 $a\le b_0$ 两块之间比较，得
$$
             \phi(1)-\phi(b_0)\le C_{B,\Delta} d_i .
$$
从而
$$
       \int a\phi'(a)\,d\nu(a)
          +\int|\phi-\nu\phi|\,d\nu\le C_{B,\Delta}d_i .             \tag{6}
$$
确实第一项在 $[b_0,1]$ 的密度有上界。在 $[0,b_0]$ 按 $\phi$ 的阈值分解，$a\,d\nu/da\le C_B\sqrt a$，且 $\operatorname{Cov}_\nu(\mathbf1_{a\ge t},a)\ge c_B\sqrt t$ 对 $t\le b_0$ 成立。第二项同理由各阈值上下两侧条件均值之差有固定正底得到。

现在只将本点 $X$ 分量乘 $e^\tau$，作用及外腿都改，横轴不动。条件于 $a$ 的磁化导数正是 $2a\,\partial_u G(a,1-a)$，在零与 $2a\phi'(a)$ 之间。恢复边缘时只多 $\phi$ 与 $2a\partial_u\log Z(a,1-a)$ 的协方差，后一读数模至多 $B$。由 (6)，
$$
    f_i E X_i+h_i\operatorname{Cov}(F,X_i)
           +\sum_j J_{ij}\operatorname{Cov}(F,X_iX_j)
                  \le C_{B,\Delta}d_i .
$$
原图上 $X_iX_j$、$X_iX_j+Y_iY_j$ 都是第一圆周的非负类，另一块的内积是第二类。由[两块符号](../anisotropy/replica.md)和横轴等价，$0\le-\operatorname{Cov}(F,Y_iY_j)\le\operatorname{Cov}(F,X_iX_j)$。又 $d_i=3D_i(f)/(4q_i)$，遂得 (1)。
