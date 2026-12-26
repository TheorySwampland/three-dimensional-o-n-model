# 弱场下界取到同阶时两端必须同时处在高水平

研究推导，待复核。三维最近邻铁磁单位球面，$N\ge3$，逆温在正紧区间，取偶周期立方图，齐次场 $h>0$。考虑[场腿桥](bridge.md)的同阶序列
$$
     M=u^5\longrightarrow0,\qquad h\asymp u^{11},\qquad
                   M-h\partial_h M\ge c M .
$$
$G_{ij}$ 为原模型的单轴横向二点，$\sum_j G_{ij}=M/h$。写
$$
       g_{ij}=G_{ij}/M^2,\qquad R=(hM)^{-1/3}\asymp u^{-16/3}.
$$
以前的[逃逸位移](volume.md)和[整桥权重](weight.md)排除小点集及 $g_{ij}$ 太大。下文还排除 $g_{ij}$ 太小。这一步在正场真实图上进行，保留了两条与三条实际跨线。

## 增量测度

在有向桥 $\sigma$ 上用[闭区间](interval.md#端点读数)的记号。取 $p<q$，令 $i=x_p,\ j=x_q$，从 $p$ 向前释放，当前表为
$$
        a=a^{[p,q)}+v e_j,\qquad 0<v<b_q .
$$
取 $r_i=\sqrt{a_i}$，单位角矩 $C(k,l)$ 及 $C^-(k,l)$ 用[跨线公式](through.md)的记号。置
$$
 \begin{gathered}
  X=C(1,0),\quad Y=C(0,1),\quad A=C(2,0),\quad B=C(0,2),\\
  U=C(1,-1),\quad V=C(2,-2),\quad W=C(1,-2),\quad
  x=r_i X,\quad y=r_j Y,\quad T=T_{ij}=r_i r_j C^-(1,1)/2 .
 \end{gathered}
$$
本页 $V$ 只指角矩。定义 $\mathcal D$ 为在桥概率上对上述段求和、段内按 $d(x^4)=4x^3\partial_j x\,dv$ 积分所得的测度。

存在 $\mathcal D$ 质量有统一正下界的部分和只依赖参数界的正比较常数，使在这一部分上
$$
 \boxed{\begin{gathered}
   r_i,r_j\asymp1,\qquad X,Y\asymp u,\qquad
   A,B\asymp u^4,\qquad U,T\asymp u^2,\\
   V\asymp u^8,\qquad W,\partial_j x\asymp u^5,\qquad
                           g_{ij}\asymp 1 .
 \end{gathered}}                                                     \tag{1}
$$
还可同时要求 $|i-j|_\infty\asymp R$。特别是有常数 $b>0$，使
$$
 \boxed{\quad
     \#\{d:bR\le|d|_\infty\le R/b,\quad
                    b M^2\le G_{0d}\le M^2/b\}\ge b R^3 .
       \quad}                                                       \tag{2}
$$
距离取周期距离。阈值 $5/11$ 的同阶情形还没有被排除。

## 选择两头

令 $m_{pq},Q_{pq}$ 分别为闭区间 $I(p,q)$ 在 $p$ 处的带半径磁化和单位二次谐波。取
$$
       S_p=\max\{Q_{p,0},Q_{p,n}\}.
$$
由[区间总量 (1)](interval.md#端点读数)、[极大值 (1)](maximum.md)及其证明，
$$
 \begin{aligned}
     \mathbb E_\sigma\sum_p S_p &\lesssim1,\qquad
     \mathbb E_\sigma\sum_p S_p^2 \lesssim u^4,\\
     \mathbb E_\sigma\sum_p\max_{q:m_{pq}\le\delta u} Q_{pq}
                    &\lesssim \delta .
 \end{aligned}                                                       \tag{3}
$$
最后的最大值允许连续段内的时刻。注意 $S_p$ 用的是二次谐波本身。仍由区间总量，
$\sum_p\max(m_{p,0}^4,m_{p,n}^4)$ 以固定正概率超过正常数，而 $\mathbb E_\sigma\sum_p m_{pp}^4\lesssim u^4$。两向对称，故可限于 $\sum_p S_p\le K$ 的桥，使 $\mathcal D$ 在此仍有统一的正质量，这里 $K$ 是足够大的固定数。此后当说舍去小量时，均指先选定各截断使损失小于任给固定数，再取充分大的序列指标。由[整桥权重 (1)、(3)](weight.md)，可舍去 $g_{ij}>K_1$ 及
$$
                    C(2,-1)>K_1 X^3 U .
$$
$i=j$ 也可舍去，因 $G_{ii}$ 一致离零。这里 $K_1$ 另取充分大。用[三点双角比较 (9)](transfer.md#两种权强制的角相关)及 $U\ge XY$，得 $U\asymp XY$。

先在输出端限制 $x\asymp u,\ A\asymp u^4$。对于 $x\le\delta u$ 的增量，每行累计至多为相应低水平上的最大 $Q$，因为 $x^4\le A$。在 $A>L u^4$ 处每行增量和至多 $S_p\mathbf1_{\{S_p>L u^4\}}$。由 (3) 两者可舍去。于是 $X\asymp u,\ r_i\asymp1$。

对正在加入的输入端，使用[混合平方和 (1)](../pressure/interval.md)，在 $g_{ij}\le K_1$ 上有
$$
     \mathbb E_\sigma\sum_{p<q}
            \int\frac{(\partial_j x^2)^2}{B}\,dv\le C_{K_1}.       \tag{4}
$$
这里及以下积分仅计所留部分。取 $y\le\delta u$ 或 $B>L u^4$ 的段内部分，设 $d_p$ 为这些部分在第 $p$ 行的 $x^2$ 增量和。在 $a_j\le\sqrt\delta$ 的部分，每段长度至多为 $\sqrt\delta$。在 $a_j>\sqrt\delta$ 且 $y\le\delta u$ 的部分，完整区间上的 $m_{qp}\le C\sqrt\delta u$。这是因为改变 $j$ 自己的平方长度时，$m_j(a)/a_j$ 的最大最小值相差有界倍数，由[本点带荷级数](precision.md#给定次数后再固定一个长度)的计算即可，或给定其余角后积分 $j$，将分子按本点入射端数展开，常数只读星上界。实际上各项为非负系数，若 $L$ 是删点后的局部复场，则 $\langle L^{k+1}\bar L^k\rangle\le C^{2k}(2k+1)\langle L\rangle$，由选一枚标签接场后 Ginibre 恢复路径所削弱的半径、其余腿直接以模取界。这也允许场腿代替普通邻点。逐行 Cauchy 及 $b_q\le1$ 因此给出
$$
     \sum_p d_p^2
       \le \left(\sum_{p<q}\int\frac{(\partial_j x^2)^2}{B}\,dv\right)
          \sum_q\left[\sqrt\delta S_q+
           \max_{p:m_{qp}\le C\sqrt\delta u}Q_{qp}
                         +S_q\mathbf1_{\{S_q>L u^4\}}\right].
$$
对两因子用 (3)、(4) 及 Cauchy 得 $\mathbb E_\sigma(\sum_p d_p^2)^{1/2}$ 可任意小，故所舍的四次增量也小，因为
$\sum_p\int d(x^4)\le 2\sum_p S_p^{1/2}d_p$ 对这些部分成立，而且已限 $\sum_p S_p\le K$。因而 $y,Y\asymp u,\ B\asymp u^4,\ r_j\asymp1,\ U\asymp u^2$。

在所留部分，两端编号都满足 $S_p,S_q\gtrsim u^4$，每条所留桥最多有 $C_K u^{-8}$ 对这样的编号。因此 $\partial_j x<\eta u^5$ 的总质量至多 $C\eta$。另一方面由 (4) 和 $x\asymp u,B\asymp u^4$，有 $\mathbb E_\sigma\sum_{p<q}\int(\partial_j x)^2dv\lesssim u^2$，故 $\partial_j x>\eta^{-1}u^5$ 的质量同样至多 $C\eta$。于是 $\partial_j x\asymp u^5$。
## 从一条跨线到两条

记 $V^-=C^-(2,2)$。在上述部分，
$$
   \int \frac{V^-}{T u^6}\,d\mathcal D\lesssim1 .                   \tag{5}
$$
只需积分 $T>0$ 处，由[场腿桥 (5)](bridge.md#相反的释放顺序)，$T=0$ 在 $i\ne j$ 的增量测度中无质量。具体地，积分前先用 $4x^3\partial_j x\lesssim u^8$，只保留 $g_{ij}\le K_1$ 的限制。此时上界已是当前表与位移的函数，可以用桥公式。以 $P_i^\circ$ 为去掉末端倍数的前缀测度，$w_j$ 是正交补行和乘 $h$，平移后取 $i=0$，所得上界为
$$
       \frac{C u^2}{hM}\sum_{j\ne i:\ g_{ij}\le K_1}
                  P_i^\circ(w_j V^-)
        \le \frac{C_{K_1} u^2 M^6}{hM}\sum_j g_{ij}\lesssim1 .
$$
第二步用[指定跨线 (4)](../pressure/interval.md#指定跨线数)，此处 $V^-$ 只含一、二条跨线。末步用 $\sum_j g_{ij}=1/(hM)$。所去掉的桥限制即使依赖全程也不影响这个上界。

故可再限 $V^-\le C u^6 T$，并用[跨线 (3)](through.md#单处调半径)。因 $V^-/V\ge 2T/(r_i r_j U)$，有 $V\lesssim u^8$，反向用 $V\ge U^4$。双角比较 $X^2 W^2\le B V$ 给 $W\lesssim u^5$。另一方面，由[半径导数 (2)](through.md#单处调半径)和 $\partial_j x\gtrsim u^5$ 可得
$$
        u^5\lesssim R_{1,2}^{[1]}\le W,\qquad
        V^-/V\ge R_{1,2}^{[1]}/W\gtrsim1 .
$$
所以 $T\gtrsim u^2$。这一步需要一枚标签到场端、另一枚真正跨到 $i$ 的部分。

按[完全接通 (1)](through.md#完全接通的部分)，所留处
$$
             R_{2,2}^{[2]}\gtrsim u^8,\qquad
             R_{3,3}^{[3]}\gtrsim u^{18}.
$$
因此对每个位移 $d=j-i$，两种 $k=2,3$ 各给
$$
 \begin{aligned}
  \mathcal D(\text{所留部分},\,j-i=d)
    &\le\frac{C u^{10-2k^2}}{hM}\,
                   P_i^\circ(w_j R_{k,k}^{[k]})\\
    &\le\frac{C u^{10-2k^2} M^{2k+2}}{hM} g_{ij}^k
      = C u^{16}g_{ij}^k .
 \end{aligned}                                                       \tag{6}
$$
这里用了 $T\lesssim u^2$ 以及指定跨线估计中的恰好 $k$ 条。由于 $\sum_j g_{ij}\asymp u^{-16}$，以 $k=3$ 即可将 $g_{ij}\le\delta$ 的质量估至 $C\delta^2$。这证明 (1)。

所留质量在每个位移至多 $C u^{16}$，所以半径 $\delta R$ 内的质量至多 $C\delta^3$。另一方面，横向轴值及盒平均比较给 $G_{0d}\lesssim (M/h)(1+|d|_\infty)^{-3}$，见[正场长键所用的镜面比较](../pressure/strip.md)。由 $g_{ij}\gtrsim1$ 得 $|d|_\infty\lesssim R$，故有 (2)。所留位移还可同时要求
$$
        P_i^\circ(w_j R_{k,k}^{[k]})\asymp M^2 G_{ij}^k
                                         \qquad(k=2,3),             \tag{7}
$$
因为在 $O(R^3)$ 个位置上，(6) 第一行若任一上界小于 $\eta u^{16}$，则总共只损失 $O(\eta)$。
## 原图的二荷和三荷

设 $\zeta$ 为原球面模型中垂直于实场的两根正交空轴组成的复坐标。对 (7) 中的位移，同时有
$$
       \boxed{\quad
           \langle\zeta_i^k\bar\zeta_j^k\rangle_h
                        \asymp G_{ij}^k\qquad(k=2,3).
        \quad}                                                       \tag{8}
$$
确实，按[指定跨线 (4)](../pressure/interval.md#指定跨线数)接回两枚场腿，保留 $k$ 条跨线。该处上界用了两步。第一步把局部度数的固定多项式吸收到两端入射作用及场放大固定倍数的新图中，再用指定跨线估计。这里对第一步先用 Cauchy，将无局部多项式的一份留在原图，另一份以同样的方法吸收多项式的平方。于是有
$$
       P_i^\circ(w_j R_{k,k}^{[k]})
           \le C\big(D_{k+1,k+1}^{[k]} M^2 G_{ij}^k\big)^{1/2}.
$$
若要看回接时的端点限制，新增两枚腿各自到场，未对它们与已有的 $k$ 条跨线作换位。放宽编号只增加非负项。用 (7) 得 $D_{k+1,k+1}^{[k]}\gtrsim M^2 G_{ij}^k$，再用[保留真实荷矩 (1)](coefficient.md#结论)给下界。上界由同一处的对数凹性。这里的场为原来真实的 $h$，尚未把 (8) 换成零场或固定外自旋的读数。
## 三、四分量的零场推论

若 $N=3,4$，在同一有限图把场降至零，全部各阶横向荷矩只会增加。给定由 $\zeta$ 张成的平面半径，活动平面是无场圆周，余块为 Ising 或 XY，实场落在余块。给定半径时乘回半径的 $k$ 荷二点关于活动半径递增，场增压密度关于该半径递减。[两块的格条件与外场比较](../disorder/charge.md#两个平面比较)给出结论。

固定这样的 $N$，$\beta\in\mathcal D_N$，$m_*=0$。设在一列 $h\downarrow0$ 上 $M_\infty(h)\lesssim h^{5/11}$。取 $R_h=h^{-16/33}$，则零场周期极限中，至少 $c R_h^3$ 个位移 $|d|_\infty\asymp R_h$ 同时满足
$$
       \boxed{\quad
              \langle\zeta_0^k\bar\zeta_d^k\rangle_0
                        \asymp R_h^{-15k/8}
                      \quad(k=1,2,3) .
        \quad}                                                       \tag{9}
$$
特别 $X_{R_h}=\sum_{|d|_\infty\le R_h}\langle s_0\cdot s_d\rangle_0
\asymp R_h^{9/8}$。确实按[从热力学弱场取样](shell.md#从热力学弱场取样)，可在每个 $h$ 及任意充分大的周期上，取一个与 $h$ 同阶的场满足本页开头的条件，此时 $R\asymp R_h$。对有限个候选位移，先按前一段把 (2)、(8) 转到同体积的零场，再对固定 $h$ 取子列使所选位移集不变，传给零场参考态。这不要求新的场强有共同极限。上界用同一取样论证中的零场盒和上界 $X_{R_h}\lesssim R_h^{9/8}$、固定倍数盒和比较、轴值与盒平均比较，最后用 $K_k\le K_1^k$。盒和下界由 (9) 的一次项并缩小固定倍数得到。

在更高维的余块上本页未使用半径格条件，(8) 对所有固定 $N\ge3$ 成立，(9) 暂只据此推出 $N=3,4$。
