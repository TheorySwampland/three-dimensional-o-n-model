# 用块二次倾斜检测自身方差下的四阶亏损

**研究推导，待复核。** 固定有限 $N\ge3$。零场铁磁球面模型中，给一块非负权自旋和按单分量标准差归一。将这块向量的平方乘 $1/2$ 加到作用中，该块单分量方差的放大倍数与原四阶亏损的负二分之一次幂可比。对任意弱的另一根非负腿，同一放大律成立。下文给出到这一剂量为止的双向估计，并辨认在三维周期端点还需证明的界。

## 端点和两种单位

在三维最近邻单位球面模型中先取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的零场偶周期热力学极限 $\nu$。下文只用这个态。

在 $N=3,4$ 时可与 [D’Ambrosio 的定义 1.1 和定理 1.3、1.4](https://hexagonmath.org/pdf/2612.07484v1#page=2) 对齐。取其半径一、耦合 $J=\beta$。单分量周期磁化率是点积磁化率的 $1/N$，删去有限多个小环面不改变无界性，所以 $J_c=\beta_*$。该文临界环面态先在 $J<J_c$ 取环面极限，再让 $J\uparrow J_c$。每个所得态都是平移不变的端点 Gibbs 态，理由是有限程条件核关于耦合连续。用本单元的[端点平移不变态唯一性](../../continuity/sphere.md)，它与 $\nu$ 相同。把耦合吸收到场中而取 $J=1$ 时，端点自旋多乘 $\sqrt{\beta_*}$，不影响下述零与非零之分。这里没有识别自发磁化阈值，也不需全体非平移不变态的唯一性。对 $N\ge5$，不由平移不变态唯一推断符合该文的全体 Gibbs 态唯一条件。

令 $C(x)=\nu(s_0^1s_x^1)$，$S_L=\sum_{x\in Q_L}C(x)$，$Q_L=[-L,L]^3\cap\mathbb Z^3$。该文式 (1.4) 的方差在原单位为
$$
      Y_L=\sum_z |Q_L\cap(Q_L-z)|C(z)\asymp L^3 S_L.
$$
确实 $C\ge0$，内层系数至少为 $(L+1)^3$，外层至多为 $(2L+1)^3$，且[滑动比较](../../continuity/endpoint.md#定理)给 $S_{2L}\lesssim S_L$。由[严格幂次](../summable/strict.md#结论)，$N=3,4$ 时 $Y_L/L^5=O(L^{-\epsilon})$。因此[定理 1.4](https://hexagonmath.org/pdf/2612.07484v1#page=3)中得到非零独立高斯自由场的前提 $Y_*>0$ 在这里不成立。其定理 1.2 的零振幅误差式限于四维、二分量。对一般固定有限 $N\ge3$，[红外消失](../summable/vanish.md)也给 $S_L/L^2\to0$。下文使用的亏损用同一块的 $Y_L^2$ 除四阶量，红外单位下四阶量趋零并不足够。

## 一块上的有限图结论

先取任意有限图和零场铁磁边，$M=\sum f_i s_i$，$f_i\ge0$，$\mathbb E (M^1)^2=1$。置
$$
 \begin{gathered}
   B_t=\mathbb E e^{t|M|^2/2},\qquad
   d\mathbb P_t=B_t^{-1}e^{t|M|^2/2}d\mathbb P,\qquad
   V_t=\mathbb E_t(M^1)^2,\qquad
   D_t=1-\frac{\mathbb E_t(M^1)^4}{3V_t^2},\\
   D=D_0,\qquad s=1-t+t\sqrt D,\qquad k=N/2 .
 \end{gathered}
$$
这是新增边强 $t f_i f_j$ 和一项常数。因而 [D’Ambrosio 推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2) 也可在每个 $t\ge0$ 的新图使用，给 $D_t\ge0$。这恰好补上 [Qiu 注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31) 中一般分量的倾斜条件。事实上
$$
             V_t'=V_t^2[1-(k+1)D_t]
$$
由球面积分及 $V_t'=\operatorname{Var}_t(|M|^2)/(2N)$ 得到。因此 $V_t\le (1-t)^{-1}$、$B_t\le(1-t)^{-k}$ 于 $0\le t<1$。取 $t=1/2$ 就有固定 $N$ 的次高斯矩。对 $Q_L$ 内的有号权可先分正负，零场每一部分的方差由 $S_{2L}$ 乘权的平方和控制。于是 [Qiu 定理 1.2 和 1.3](https://arxiv.org/pdf/2612.26587v1#page=3) 区分的高分量情形可直接走该文的命题 5.1 及注 7.3，反射正性用该文 §7.3 或本单元端点结论。不必要求 $S_L\gtrsim L^2$。这些矩和空间旋转结论仍容许高斯极限。

以下加强到闭区间 $0\le t\le1$，所有比较常数只依赖 $N$。取任意 $A=\sum w_i s_i$，$w_i\ge0$，$W=\mathbb E A^1 M^1>0$，允许 $W$ 任意小。则
$$
 \boxed{\qquad
       B_t\asymp s^{-k},\qquad
       V_t\asymp s^{-1},\qquad
       D_t\asymp D/s^2,\qquad
       \frac{\mathbb E_t A^1 M^1}{W}\asymp s^{-1}.
       \qquad}                                                     \tag{1}
$$
尤其 $D_1\gtrsim1$ 是**加边图**上的结论。原图的严格亏损等价于加边后块方差放大倍数有界。

## 由零点做一维积分

由 [Lee–Yang 定理 1.1](https://hexagonmath.org/pdf/2612.05780v1#page=1)，有限图的 $P(r)=\mathbb E e^{rM^1}$ 是偶的指数型整函数，零点均在虚轴。Hadamard 分解配对正负零点，比较二阶和四阶，得
$$
      P(r)=\prod_j(1+a_j r^2/2),\quad a_j>0,\quad
             \sum_j a_j=1,\quad\sum_j a_j^2=D.
$$
故 $0<D\le1$。取联合测度
$$
       B_t^{-1} e^{\sqrt t\, Z\cdot M}\,d\mathbb P\,d\gamma_N(Z),
$$
其中 $\gamma_N$ 是标准高斯概率。自旋的边缘是 $\mathbb P_t$，且 $Z=\sqrt t M+Z_0$，$Z_0$ 是与自旋独立的标准高斯。先对自旋积分，置
$$
  u=s|Z|^2/2,\quad a=(1-t)/s,\quad b_j=t a_j/s,\quad
        b=t\sqrt D/s,\quad a+b=1 .
$$
用 $\mathbb E_H$ 表密度正比于 $u^{k-1}e^{-H(u)}$ 的期望，其中
$$
 H(u)=a u+\sum_j [b_j u-\log(1+b_j u)],\quad
 B_t=\frac{s^{-k}}{\Gamma(k)}\int_0^\infty u^{k-1} e^{-H(u)}\,du .
$$
这是 $u$ 的边缘密度。由 $\sum b_j^2=b^2$ 与 $\sup b_j\le1$，
$$
   a+\frac{b^2 u}{1+u}\le H'(u)\le a+b^2u,\qquad
                  \frac{b^2}{(1+u)^2}\le H''(u)\le b^2 .            \tag{2}
$$
因此 $H(u)\le u+u^2/2$，而 $u\ge1$ 时 $H'(u)\ge a+b^2/2\ge1/2$。积分及每个固定非负阶矩都有统一正上下界，每个固定非空有界正开区间的概率有正下界。这给出 $B_t$ 的比较。

## 外腿和亏损

由[单弱方向的交错](../traceaxis/tilt.md#与普通源相同的交错)，
$$
     \frac{\mathbb E[A^1 e^{rM^1}]}{rWP(r)}
           =\int_{[0,\sqrt D]}\frac{d\pi_w(x)}{1+x r^2/2},
              \qquad \pi_w\text{ 是概率测度}.
$$
这里用到了额外一腿的交错，单变量偶累积量符号本身不能给出。对联合测度计算 $\mathbb E[A\cdot Z]$，一方面先给自旋，另一方面先给 $Z$ 并沿其方向旋转，除以 $N\sqrt t\,W$ 得
$$
   \frac{\mathbb E_t A^1 M^1}{W}
      =\frac1{ks}\mathbb E_H\!\left[u\int\frac{d\pi_w(x)}{1+t x u/s}\right].
                                                                    \tag{3}
$$
$t=0$ 取连续延拓。中间积分在 $1/(1+u)$ 和一之间。所以 (3) 给出 (1) 末项，取 $A=M$ 也给出方差项。

记 $m=\mathbb E_H u$，$\mathbb E_*$ 表再按 $u/m$ 改变密度。两次分部积分得 $\mathbb E_H[u H']=k$、$\mathbb E_H[u^2 H']=(k+1)m$。于是按转动不变性，
$$
 \begin{aligned}
     1-\frac{\mathbb E Z_1^4}{3(\mathbb E Z_1^2)^2}
       &=1-\frac{k\mathbb E_H u^2}{(k+1)m^2}
         =\frac{\operatorname{Cov}_*(u,H'(u))}{k+1}\\
       &=\left(\frac{t V_t}{1+t V_t}\right)^2D_t .
 \end{aligned}                                                       \tag{4}
$$
最后一式是独立高斯相加不改四阶累积量。协方差写成两个独立样本的差积均值的一半，(2) 给出 $O(b^2)$。将两样本分别限在 $[1,2]$ 与 $[3,4]$，其余差积非负，由 (2) 又有下界 $c_N b^2$。由 $V_t\asymp1/s$ 和 $1\le s+t\le2$，(4) 中平方因子与 $t^2$ 可比，除去即可，$t=0$ 直接取等。这就证完 (1)。

## 回到指定态

对每个固定尺度先在偶周期体积上按自身单分量方差取 $f$，再取热力学极限。有限支撑和有界性允许这一步包括 $t=1$。设 $f$ 来自任意固定非零非负光滑紧支测试 $F(i/L)$，记 $B_{L,t},V_{L,t},D_{L,t}$ 为所得量。选定这样一枚测试，
$$
 \boxed{\qquad
 \limsup_L D_{L,0}>0
 \ \Longleftrightarrow\ \liminf_L V_{L,1}<\infty
 \ \Longleftrightarrow\ \liminf_L B_{L,1}<\infty .
 \qquad}                                                           \tag{5}
$$
也可以用 (3) 在 $t=1$ 的任意一根非负弱腿代替 $V_{L,1}$。任一项成立，由[方差单位的场与矩紧性](../../continuity/endpoint.md#方差单位和场)抽出同一子列即得到非零、非高斯的原零场自旋场。若对每一枚这样的窗都有 $D_{L,0}\to0$，用[指定配对估计 (1)](../arrival/linear.md#结论)，取一枚大窗覆盖任意有限组测试，按各配对求和可得每种颜色表的 Wick 矩。大窗标准差与盒单位可比，紧支撑有号测试拆正负，Schwartz 尾部按同一矩界截断。因此这时确实是所有极限都高斯。

(5) 留下的任务是在原格模型的某条尺度列上控制临界剂量的放大。不能将新增边留到最后一步，直接把 $D_{L,1}$ 当作所求的 $D_{L,0}$。

由[一个预先固定的体窗即可](../continuation/decay/one.md#一个预先固定的体窗即可)，上述“每一枚”可减为任一预先固定的非负非零光滑体窗。因此 (5) 任一项也都等价于 W 不成立。
