# 在齐次正壁的内侧删一条薄棱

**原格推导，待复核。** 接[贴壁端帽](lip.md)和[终场分账](price.md)。这里在改动前只有一张齐次硬正壁，不预先切整面端帽。用[任意标签的相位曲率比较](../../lee/phase/rayleigh.md#标签相位与重定向)、[端角的 Fourier 系数](../../lee/spectrum.md#传递算子)和[自由薄层](../smoothing/strip.md)。

## 结论

用 $n$ 格为单位，坐标先按格步写。考虑
$$
            -N\le x\le N,\qquad 0\le y\le L,\qquad 0\le z\le Z,
                     \qquad N,L,Z\asymp n .
$$
将底面 $W=\{y=0\}$ 全钉正。其余边界可取自由，或将边界外的邻角钉正。给定 $0<\delta\ll1$，令
$$
                B=\{|x|\le \delta n,\ 1\le y\le\delta n\}
$$
取满 $z$ 宽。$A$ 是距 $B$ 至少 $\eta n$ 的任意表，$\eta>0$ 固定。$A$ 可贴近原底面，可以是 $|x|\ge 2\eta n$ 的全部活动点。记 $T(A,B\mid W)$ 为接线 $A,B$ 同时硬钉时二者的混合角曲率，保留 $W$ 正向。则
$$
        \boxed{\qquad
              T(A,B\mid W)\le C \delta^{1/3}\log^3(2/\delta).
                \qquad}                                          \tag{1}
$$
因此减弱或删除 $B$ 内端点都在 $B$ 中的任意边，或在 $B$ 内再加正场、钉正，对 $A$ 上全部真角的总变差至多是右端的常数倍。这里初始的 $x$ 端距薄棱要有固定比例间隙，允许外沿 $z$ 方向与薄棱接触。

具体说，在需要比较删键前后的两张图时，按[先把背景钉住 (3)](../screen/ground.md#先把背景钉住)在较小图计算 (1) 即够。$B$ 整份硬钉后，本来在 $B$ 内部的任何边均为与两端相对角无关的常数，故该混合曲率实际可在未删图算。其它非负背景场可以在横向二点上撤掉，保留 $W$ 不动。新增正场也可由同一个 $B$ 硬钉的上界控制。以下只做无其它场的完整矩形，$B$ 非空时 $\delta n\ge1$。

## 两张平行正面的曲率随距离的变化

令 $C=\{y=w\}$，$2\delta n<w<L$。先只看 $W,C$ 间的柱。记 $t_j$ 为高 $j$ 步的同截面两端角曲率。若 $h\le w/4$，则
$$
   0\le T(C,W\cup B)-T(C,W)
      \le t_{w-h}-t_w
        \quad\text{当 }h=\lfloor\delta n\rfloor .
$$
第一步和上盖都用两标签的 Rayleigh 单调性，后者把 $W\cup B$ 加到整层 $0\le y\le h$。在 $(h/w)(1+n/w)^2$ 充分小时，
$$
                t_{w-h}-t_w\le C(h/w)(1+n/w)^4 .                  \tag{2}
$$

为证 (2)，取首值一的正转移 $S$，令 $Z_j=S^j(0,0)$，$b_q(j)$ 是将第二端转一共同角时的第 $q$ 个 Fourier 系数。由[传递谱展开 (3)](../../lee/spectrum.md#传递算子)，$b_q(j)$ 在 $j\ge2$ 时是 $[0,1]$ 上正测度的 $j-2$ 阶矩，
$$
          Z_j=\sum_q b_q(j),\qquad
            N_j=Z_j(1+t_j)=\sum_q(1+q^2)b_q(j).
$$
故 $Z_j,N_j$ 均递减且对数凸。按[端面分片 (4)](lip.md#一张面向内平移)，$Z_j$ 同全正点首向量值平方之比的对数在 $[0,C(1+n/j)^2]$ 内。$t_j\le C(1+n/j)^2$ 由同样的接线分片得出。因此
$$
         \log\frac{1+t_{w-h}}{1+t_w}
          \le \log\frac{N_{w-h}}{N_w}
          \le C\frac h w\log\frac{N_{\lfloor w/2\rfloor}}{N_w}
          \le C\frac h w(1+n/w)^2 .
$$
乘回 $1+t_w$ 得 (2)。此步没有要求单个非零荷的矩或总曲率有下界。

## 只计算流向内棱的份额

令 $r>\!2\delta$，$rn\le w/20$。分原底面为
$$
               W_1=\{y=0,\ |x|\le rn\},\qquad W_2=W\setminus W_1.
$$
在加入 $B$ 的硬钉前，
$$
           T(C,W_1\mid W_2)\le C r(1+n/w)^2 .                     \tag{3}
$$
确实按[齐次方向的分账 (2)](price.md#一条齐次方向)，沿 $x$ 在 $O(w)$ 格范围内平均。可先在 $|x|\le c_0w$ 的短柱外全部钉到 $C$ 的标签，再平移短柱和所读部分。取 $c_0$ 充分小保证离真正的 $x$ 两端有余量。所有平移后的 $W_1$ 均可落在较宽的共同底带上，距共同短柱的两头及 $C$ 都有 $\gtrsim w$ 余量。该底带总费用按 $z$ 分 $O(1+n/w)$ 片，每片至多常数，重数因子为 $O(rn/w)$。若 $\lfloor rn\rfloor=0$ 可把 $r$ 加 $1/n$，本页所取范围不需要。

以 $\mathcal E_0,\mathcal E_1$ 记加入 $B$ 的硬钉前、后的角曲率二次型，标签为 $C,W_1,W_2,B$。前者把 $B$ 标签强度取零。令 $D=\mathcal E_1-\mathcal E_0$，由[标签相位 (2)–(3)](../../lee/phase/rayleigh.md#标签相位与重定向)，$D$ 正半定。$e_J$ 表只转动 $J$ 的坐标向量。故
$$
      D(e_C,e_C)=T(C,W\cup B)-T(C,W)\le C(h/w)(1+n/w)^4.
$$
相反，在 $W_2$ 上有
$$
     0\le D(e_{W_2},e_{W_2})
          \le T(W_2,B)\le C/r .                                   \tag{4}
$$
第一项增量为 $W_2$ 到其它各标签混合项之和的增加。原有每项在加入新钉点后只减，因为横核随纵场下降。故最多增加新的 $W_2,B$ 这一项，并可撤掉其它场上盖。最后按 $B$ 的 $z$ 长度用 $O(1/r)$ 片、余量 $\gtrsim rn$ 上盖。贴邻的 $W_1,W_2$ 间原来的角曲率可能很大，(4) 只用其改变量的符号。

由 $D$ 上的 Cauchy，
$$
 \begin{aligned}
 T(C,B\mid W)
 &\le D(e_C,e_C)+T(C,W_1\mid W_2)
              +|D(e_C,e_{W_2})|\\
 &\le C\left[
      \frac h w(1+n/w)^4+r(1+n/w)^2
                     +\sqrt{\frac{h}{wr}}(1+n/w)^2\right].         \tag{5}
 \end{aligned}
$$
首行从加入 $B$ 后的总量减去 $C,W_2$ 的新混合项，$C,W_1$ 的新项只用非负。这里只用 $D$ 对远端和远底的交叉项。直接用 $D(e_B,e_B)$ 则要支付内棱与原底之间的近场费用。

## 允许读数也贴壁

增大 $A$ 至含 $C$，用[共同转角与横向单调性](price.md#在完整终图上分账)拆开，得到
$$
   T(A,B\mid W)\le T(C,B\mid W)
                   +T(A\setminus C,B\mid W\cup C).
$$
第二项只剩下 $0<y<w$ 的部分，离 $B$ 的 $x$ 距离至少 $\eta n/2$，取 $w<\eta n/4$ 即可。撤掉正场但保留钉点分隔后的活动图，再用[自由薄层](../smoothing/strip.md#迭代与点腿)及接线分片，上盖为 $C(1+n/w)e^{-c_1n/w}$。取 $w=\lfloor n/(K\log(2/\delta))\rfloor$，$K$ 充分大，$r=\delta^{1/3}$。对于 $\delta$ 充分小，(2)–(5) 所需的余量全部成立。代入即得 (1)。
