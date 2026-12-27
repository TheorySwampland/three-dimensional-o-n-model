# 并联时从任一次数重启的热核幂界，弱度总量可固定

**研究推导，待复核。** 取整数 $N\ge3$，
$$
          d=(N-2)/2,\qquad D=2d+1=N-1,\qquad
          \lambda_n=n(n+2d),\qquad b_n=\lambda_n/D.
$$
以 $\nu_N$ 表示两独立均匀方向内积的先验，$P_n(1)=1$。对连通的有限两端角核 $K$ 写 $h_j=\int P_jK\,d\nu_N/\int K\,d\nu_N$，先设光滑且 $h_j>0$。考虑
$$
 \boxed{\quad
       \frac{h_{m+n}}{h_m}\ \ge\
                   \left(\frac{h_{m+1}}{h_m}\right)^{b_n}
                 \qquad(m\ge0,\ n\ge1).
       \quad}                                                       \tag{1}
$$
$m=0$ 是全部次数相对第一次的精确热核幂下界。这里对后续的每段仍用同一指数 $b_n$，未要求每个相邻斜率依次下降。[关于 $\lambda_j$ 对数凸](../inequality/casimir.md)且 $h_j$ 不增时，(1) 成立，因为
$(\lambda_{m+n}-\lambda_m)/(\lambda_{m+1}-\lambda_m)\le b_n$。

## 任意多次弱并联

记 $R(K)=\sup_m h_{m+1}/h_m$。两张满足 (1) 的核 $F,G$ 若
$$
                   R(F)+R(G)\le 1/(2\mathrm e) ,
$$
则并联 $K=FG$ 仍满足 (1)，$n\ge2$ 且总量严格较小时严格。对任意多张输入可用 $R$ 的总和作同一检验，因为
$$
      R(FG)\le R(F)+R(G),\qquad R(F*G)\le R(F)R(G),
$$
其中 $*$ 为球面串联。实际有限铁磁网络由[球谐按次数的对数凹性](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#球谐的维数移动)有 $R=h_1$，也可以在每个并联口重新取实际一次系数。串联对 (1) 没有小量要求。断开端口的核是常数，并联时可略去，串联时从常数重新开始。

例如任意多条纯热核路径并联，只要各路径时间 $t_i>0$ 满足
$$
                    \sum_i e^{-(N-1)t_i}\le1/(2\mathrm e),
$$
就是 (1) 的一族例子。不限制路径数、原图的回路数或时间比。还允许先按[升维热流和仿射收缩](heatslot.md)准备强度任意的各块，再把每个并联口放在上述范围内。与[固定回路数的长时间定理](../extremal/long.md)相比，本页只需所有输入的一次比足够小，代价是没有证明 $h_{m+1}^{1/\lambda_{m+1}}\ge h_m^{1/\lambda_m}$ 或任意外接替换。两种结论应分开。

## 同一项的再次分配

写 $f_j,g_j$ 为 $F,G$ 各自的归一球谐，$F,G$ 先归一。令 $D_j$ 为球谐维数，$H_m=\int P_m FG\,d\nu_N$。有非负展开
$$
 H_m=\sum_{\substack{r,a,b\ge0\\a+b=m}}
    D_r\binom m a
       \frac{(d)_a(d)_b}{(2d)_m}
       \frac{(r+2d)_m}{(r+d)_m}
       \frac{(r+a+d)(r+b+d)}{(r+d)(r+m+d)}
           f_{r+a}g_{r+b}.                                           \tag{2}
$$
上升阶乘在零阶为一。这里 $r$ 可以很大，特别是 $H_0=\sum_r D_r f_r g_r$，没有把共同的次数置零。

将 (2) 的各项除以 $H_m$，按此概率抽取 $r,a,b$。对重新分配的 $n$ 次，有
$$
    \frac{H_{m+n}}{H_m}
       =\mathbb E_m\sum_{i+j=n}\binom n i
             A_{ij}
                  \frac{f_{r+a+i}}{f_{r+a}}
                  \frac{g_{r+b+j}}{g_{r+b}},
$$
$$
 A_{ij}=
       (a+d)_i(b+d)_j
          \frac{(r+m+2d)_n}{(m+2d)_n(r+m+d+1)_n}
        \left(1+\frac{i}{r+a+d}\right)
        \left(1+\frac{j}{r+b+d}\right).                              \tag{3}
$$
确实在 $H_{m+n}$ 的 $\binom{m+n}{a+i}$ 中使用 Vandermonde 卷积，其余因子逐项相除即可。记
$$
       z(a)=(a+d)\left(1+\frac1{r+a+d}\right),\qquad
       V(m)=\frac{r+m+2d}{(m+2d)(r+m+d+1)}.
$$
则 $A_{10}=z(a)V(m)=:\alpha,\ A_{01}=z(b)V(m)=:\beta$，$\alpha,\beta$ 在 $(0,1]$。还可得
$$
               A_{ij}\ge\alpha^i\beta^j\exp(-2ij/D).                \tag{4}
$$

为看此点，把 $a,b,r$ 当成非负实数，$m=a+b$。$\alpha$ 对 $r$ 的对数导数是
$$
     -\frac{1}{(r+a+d)(r+a+d+1)}
        +\frac{1-d}{(r+m+2d)(r+m+d+1)} .
$$
该值非正，且随 $a$ 增大而不减。后一个性质对 $d\ge1$ 逐项成立，对 $1/2\le d<1$ 只须注意第二分数的两因子分别不小于第一分数的两因子。$r=0$ 时 $\alpha=(a+d+1)/(m+d+1)$ 不超过一，且随 $a$ 不减，故一般情形亦然。对 $\beta$ 对称。于是把 $i$ 次全部分给一侧时 $A_{i0}\ge\alpha^i$。两侧同时分配的额外比为
$$
        A_{ij}/(A_{i0}A_{0j})
                          =\prod_{k=0}^{j-1} V(m+k+i)/V(m+k).
$$
有
$$
       -(\log V)'(m)=\frac1{m+2d}
            +\frac{d-1}{(r+m+2d)(r+m+d+1)}
                    \le\max\{1/(2d),1/(d+1)\}\le 2/D ,
$$
即证 (4)。

## 二项抽样

固定原来抽到的 $r,a,b$，写
$$
        X=\alpha f_{r+a+1}/f_{r+a},\qquad
        Y=\beta g_{r+b+1}/g_{r+b},\qquad
        S=X+Y,\quad p=X/S,\quad q=Y/S .
$$
由 (3) 的 $n=1$ 式，$\mathbb E_m S=H_{m+1}/H_m$，故 $R$ 的并联上界也已得到。用 (4)、两份 (1) 和 $\alpha,\beta\le1$ 后，(3) 内和至少为
$$
         \sum_{i+j=n}\binom n i e^{-2ij/D} X^{b_i}Y^{b_j}.
$$
置 $b_0=0$。以参数 $n,p$ 的二项分布抽 $i$，$j=n-i$，用 $b_i=i+i(i-1)/D$，对指数作 Jensen。上式的对数至少为
$$
    b_n\log S+\frac{n(n-1)}{D}
         \left[2pq\log(1/S)+p^2\log p+q^2\log q-2pq\right].
$$
方括号至少是 $2pq\log(1/(2\mathrm e S))$。事实上
$-p\log p/(1-p)=\int_0^1 p/(p+(1-p)t)\,dt$
是凹函数，对 $p,q$ 平均即得。由 $S\le R(F)+R(G)$ 知下界非负。于是对 $r,a,b$ 取回均值，再用 Jensen，
$$
      H_{m+n}/H_m\ge\mathbb E_m S^{b_n}
                           \ge (H_{m+1}/H_m)^{b_n} .
$$
这里也可只对某个指定 $m$ 逐项检验 $S$，并用输入的相应起始次数。若 $S$ 局部超过阈值，还保留了显式有号余项。

## 较大的阈值

令 $v=\min\{2d,d+1\}$。只要求对某个 $n\ge2$ 证明输出的 (1) 时，可将 $1/(2\mathrm e)$ 改为
$$
 \boxed{\quad
          \frac12\exp\left[-\frac D2
                   \min\left\{\log(1+1/(m+v)),\frac{\log n}{n-1}\right\}
                       \right].
       \quad}                                                       \tag{5}
$$
其中 $m$ 可以是任意起始次数。这里仍假设两份输入已知全部 (1)。特别是两份 $\lambda$ 对数凸的输入总量小于 $1/2$ 时，只剩有限个小 $n$ 要检验，在大 $m$ 处更可同时处理所有 $n$。要保留任意多步迭代时，可逐步使用 $m=0,n=2$ 的阈值，依维数为 $\tfrac12(v/(1+v))^{D/2}$。

确实上文求导还给 $-(\log V)'(m)\le1/(m+v)$。于是 (4) 的指数成本可以改用
$$
 \sum_{a=0}^{i-1}\sum_{b=0}^{j-1}
                   \log(1+1/(m+v+a+b))
       \le \min\{ij\log(1+1/(m+v)),\ \log\tbinom n i\}.
$$
第二项将 $m+v$ 缩到一后望远镜相乘即可。$ij>0$ 时，$\log\binom n i/(ij)$ 是 $\log(1+1/k)$ 按 $k=a+b+1$ 的均值。$k$ 的概率表在 $\{1,\ldots,n-1\}$ 关于中心对称且向中心不减，因为两个离散均匀列卷积呈梯形。它是同中心较短区间上均匀概率的混合，故凸函数均值不超过整段均匀均值 $\log n/(n-1)$。回到二项抽样，直接得到 (5)。

在 $N=3$ 时，任意多步的门槛还可用 $1/(2\sqrt3)$。事实上 $D=2$，$n\ge3$ 由 (5) 足够。$n=2$ 时用 $A_{11}/(\alpha\beta)\ge1/2$，(3) 内和至少是 $X^3+Y^3+XY$，而 $3S\le1$ 时这已经不小于 $S^3$。

## 三球谐系数的核对

为完整说明 (2)，令 $C_j=(2d)_j P_j/j!$ 为 Gegenbauer 多项式。$D_j=(j+d)(2d)_j/(d j!)$。对 $k,l,n$，置 $p=(k+l+n)/2$，则
$$
   \int C_k C_l C_n\,d\nu_N
      = \frac{d}{p+d}\frac{(2d)_p}{(d)_p}
                     \prod_{i\in(k,l,n)}\frac{(d)_{p-i}}{(p-i)!}.
                                                                    \tag{6}
$$
乘积按三处位置计。$p$ 非整数或有负下标时右侧取零。以下用递推核对，无需额外的线性化公式。$n=0$ 是球谐正交。由
$$
       2(j+d)x C_j=(j+1) C_{j+1}+(j+2d-1)C_{j-1}
$$
在 $n$ 和 $k$ 两处计算同一个含 $x$ 的积分，可从 $n=0$ 开始唯一递推，负次数项取零。检验 (6) 时只有 $k+l+n$ 奇数才需比较。设
$p=(k+l+n+1)/2$，$a=p-k,b=p-l,c=p-n$。若有负数则所需项均零，否则 $a+b+c=p+1$。提出
$\frac d{p+d}\frac{(2d)_p}{(d)_p}\prod_{v\in(a,b,c)}(d)_v/v!$
及公因子 $1/2$，从 $k$ 处所得为
$$
        \frac{(p-a+1)V_a+
                 (p-a+2d-1)\frac{p+d}{p+2d-1}V_b V_c}{p-a+d},
         \qquad V_v=\frac{v}{v+d-1},\qquad V_0=0 .
$$
通分用 $a+b+c=p+1$ 即见交换 $a,c$ 不变。$d=1$ 在 $V_0$ 取零后由连续性，$k=0$ 时 $b+c=1$，对应降阶项也确为零。故 (6) 成立。在 $F,G$ 的球谐级数取 $k=r+a,l=r+b,n=m=a+b$，逐阶乘维数并除去标准化常数，便得到 (2)。
