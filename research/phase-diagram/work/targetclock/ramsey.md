# 同一条桥上的有序三次取样

**研究推导，待复核。** 有限铁磁球面图，两根等强最强空轴 $X,Y$，取 $z=X+\mathrm iY$，用实际长度。普通零场 $N\ge2$ 都可用，也可在其余 $N-2$ 根轴上加较弱的非负逐轴键和同向非负实场。要求各余轴键不强于所对应的空轴键。记各处总平方半径为 $q_i>0$。这里和[四分量的中间切口](middle.md)用同一种未归一时间矩。实号一访未必随半径表不减，见[四点环](../approach/scalar.md)。下面不用这种单调性，改在同一条桥上找有利的三枚时间标记。

给定非负窗 $f$，取从 $f$ 到 $f$ 的普通桥，端腿分别取 $z,\bar z$，测度 $\mu_{ff}$ 总质量 $\langle z_f\bar z_f\rangle$，不把它归一。$T_i$ 是沿路在 $i$ 的实际时间，$T(v)=\sum_i v_i T_i$，$v\ge0$。记
$$
 \begin{aligned}
      A_i(g,h)&=\tfrac12\langle z_i^2\bar z_g\bar z_h\rangle
                      =\int T_i\,d\mu_{gh},\\
       r_i^2&=A_i(f,f),\qquad d_{ij}^2=A_i(j,j)=A_j(i,i),\\
       B&=\sum_i v_i r_i^2,\qquad D_j=\sum_i v_i A_i(f,j),\qquad
                       E=\sum_j v_j D_j^2 .
 \end{aligned}
$$
用格点代表该点单位窗。$v_i r_i=0$ 的位置直接从计时集合去掉。事实上 $r_i=0$ 意味其时间在该桥下几乎处处为零，且 $A_i(f,j)=0$，因连通时往返同一路径就有严格正项。设 $B>0$，则 $E>0$。置
$$
 \mathcal R=2+\sqrt{B^3/E}\max_{i,j:\ v_i v_j>0}\frac{d_{ij}}{r_i r_j}.
$$

## 结论

有绝对常数 $C$，使
$$
    \boxed{\quad
       \int T(v)^3\,d\mu_{ff}
             \le C\exp(C\sqrt{\log\mathcal R})\,E .
             \quad}                                                \tag{1}
$$
因此二次矩至多 $C\exp(C\sqrt{\log\mathcal R})\sqrt{B E}$。$E$ 正好是[中间切口上界 (1)](middle.md#以中间一枚时间标记分开)中的 $M V M$ 在外端 $f,f$ 的值。这里允许两端用同一任意非负窗，结论不要求度数、边强下界或球面维数上界。

更具体，写 $n=|\operatorname{supp}v|$，$\pi_i=v_i r_i^2/B$。则
$$
                  \mathcal R\le 2+(\min_i\pi_i)^{-3/2}.              \tag{2}
$$
所以对均匀平移周期和 $v=f=\mathbf1$，损失为 $n^{o(1)}$。只依赖于标记窗口之内的质量分布。后面的分档还可截去极远的标记对。

## 指定接法

用[实际时间切口 (4)–(5)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)的密度。一段从某点到另一点的指定链，两端按复荷的收缩值二赋权。额外的较弱分量和实场不进入指定链。确实把格点实际长度留在各个坐标内，展开各轴的边及场以后，$z,\bar z$ 腿间的链只能用等强空轴，异号收缩为二，同号为零。余下所有配对仍用实际各轴键和场。沿用所引密度逐点的 Dirichlet 积分，给有场余图也得完全相同的时间规则。特别地，切开一处停留即增加一条链、一个时间变量，指定各段时每段可独立指定正负端。

对三处 $a,b,c$，令 $P(a,b,c)$ 为按时间先后在这些位置各取一次的质量，不含 $v$。由切口规则是四段
$$
                 f\longrightarrow a\longrightarrow b
                          \longrightarrow c\longrightarrow f
$$
的指定接法总质量。每一段都能以 $a,c$ 处为正号端，另端为负号。于是对 $t>0$ 令 $u=f+t b$，有
$$
        t^2 P(a,b,c)
             \le \langle z_a^2 z_c^2\bar z_u^4\rangle
             \le 24 A_a(u,u) A_c(u,u).                             \tag{3}
$$
左侧仅保留一种带标号的项，允许点重叠及同一次停留内多次标记，所有未保留的配对权非负。右侧在两荷源配分
$Z(p,u)=\langle\exp(\sum p_i z_i+\bar z_u)\rangle$
上，取 $p=0$ 的两对同号偏导。按[同号稳定偏导](../anisotropy/harmonic.md#改变场强的两个界)，多取一枚同号偏导使下一枚同号的对数导数不增。对前一对偏导逐枚去掉，得到
$$
     \partial_a^2\partial_c^2 Z(0,u)
                      \le \partial_a^2 Z(0,u)\partial_c^2 Z(0,u),
$$
因 $Z(0,u)=1$。左边是 (3) 中的角矩除以 $4!$，右边每项是 $A_i(u,u)$。在此处也可直接用[实稳定逼近 (3)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，先在正点逐枚比较，再降到 $p=0$。

由[一访至多一个正方向](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)有
$$
                  A_a(f,b)\ge r_a d_{ab}.
                                                                    \tag{4}
$$
该证明只需上段的同号齐次稳定逼近。在 $u=b$ 只留一个负源变量，把它取倒数并乘补齐次数的单项式，即得齐次实稳定多项式，在正点 $\log$ Hessian 半负。对正源方向取极限得到所引矩阵式，正点不足用连续性。由 $E\ge v_b v_a^2 A_a(f,b)^2$ 得 (2)。

## 只数相邻两段同档的标记

取 $H\ge1$。给每对位置的数
$$
            c_{ab}=\frac{d_{ab}}{r_a r_b}
$$
分档。首档为 $[0,\lambda]$，$\lambda=\sqrt{E/B^3}$。其上各档上端为前一档上端的 $e^H$ 倍。总共用 $k\le 2+H^{-1}\log\mathcal R$ 档，含同点。只在 $c_{ab},c_{bc}$ 同档时计三次有序取样，记其质量之和为 $I$，含三处 $v$ 的权。

固定 $b$ 和某档上端 $s$。在 (3) 取 $t=(s r_b)^{-1}$。若 $c_{ab}$ 在该档，则
$$
   t^{-1}A_a(u,u)
      =s r_b r_a^2+2 A_a(f,b)+(s r_b)^{-1}d_{ab}^2
      \le 2s r_b r_a^2+2A_a(f,b).
$$
除首档外，首项至多 $2e^H A_a(f,b)$，由 (4)。在每档内对 $a,c$ 独立求和，平方和小于等于和的平方。故
$$
              I\le C\sum_b v_b(e^H D_b+\lambda r_b B)^2
                       \le C e^{2H} E .                             \tag{5}
$$
首档使用了同一份 $B$，没有付很小的 $d_{ab}$ 的倒数。如果独立处理所有档对而不要求同档，(3) 中取同一个 $t$ 的代价不受控制。

## 路上必有足够多的同档三元组

给任意 $m=2^k+1$ 个按次序排好的标号，每对有一种档号。在某三个标号 $i<j<l$ 上，$ij,jl$ 的档号相同。否则各标号收到的从前面来的档号集合两两不同，因 $ij$ 的档号属于 $j$ 的集合却不属于 $i$ 的集合，集合至多 $2^k$ 种。

在每条桥上用 $v$ 乘实际时间，归一后独立抽 $m$ 次，按桥上的时间排序。忽略总计时为零的桥。时间本身无原子，位置允许重复。由上段至少一组三个抽样满足所需条件。对原来带编号的 $\binom m3$ 组三元组先各自排列，再用并集界，有
$$
                      \int T(v)^3\,d\mu_{ff}\le 6\binom m3 I .
$$
这一步只对固定桥上的抽样使用独立性。与 (5) 合并，取 $H=\max(1,\sqrt{\log\mathcal R})$ 即得 (1)。
