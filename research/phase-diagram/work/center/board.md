# 在同一张棋盘上比较两组正交平面的条件增压

**研究推导，待复核。** 取三维最近邻单位球面铁磁，固定 $N\ge5$、$\beta>0$。沿用[光滑荷比较](../../../ising-to-o-n/work/continuity/smooth-charge.md)的 $g(t)$ 和 $f(t)=2g(t)/t^2$。在不缩小横截面的条件下先反射出一个正负相间的偏移表，再用两组角的条件增压作比较。这里把普通自由盒固定中心的剩余问题化为一组**实的非负读数**能否同时很小。尚未排除它们很小的情形。

## 两种条件增压

在偶周期图上选第一格轴为时间，第二、三格轴为横向。横截面边长为 $L$，时间长 $n$，$V=nL^2$。取两张正交的内部平面，给定它们的全部半径和其余轴，记录律记作 $\mu$，取零偏移的真实概率。给定这些记录，各平面角是两套独立的零场 XY，键强为 $\beta$ 乘对应的两半径。只在正时间边加纯虚角偏移 $-\mathrm i u A(x)$，$A$ 是横向位置 $x$ 的实表，$|A|\le1$。令
$$
       a_i(u)=\log\frac{Z_i(uA)}{Z_i(0)}\qquad(i=1,2)
$$
为各自条件图的对数配分增量。忽略在记录中给定的量。每个 $a_i$ 是零场守恒整数流 $\mathcal I$ 的对数矩母函数，读数为 $\sum_e A(x_e)\mathcal I_e$，只过时间边。对 $0\le u\le1$，
$$
       0\le a_i(u)\le C_\beta V u^2,\qquad
                  a_i(2u)\ge4a_i(u).
$$
上界是逐边取模，末式由[两份无向图的 Cauchy 不等式](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)给出。这些式子不需要半径的任何关联符号。

用
$$
 \begin{aligned}
  P(t)&=V^{-1}\log\mu e^{a_1(t)},&
  Q(u)&=V^{-1}\log\mu e^{a_1(u)+a_2(u)},\\
  d\lambda&=e^{a_1(t)-VP(t)}d\mu,&
  d\nu&=e^{a_1(u)+a_2(u)-VQ(u)}d\mu .
 \end{aligned}
$$
当 $u=2^j t\le1$，$j$ 为正整数时，有下列非负和恒等式
$$
 \boxed{\begin{aligned}
 V\left[\frac{Q(u)}{4^j}-P(t)\right]
   &=(1-4^{-j})D(\lambda\Vert\mu)
     +4^{-j}D(\lambda\Vert\nu)\\
   &\quad +\lambda\left[\frac{a_1(u)}{4^j}-a_1(t)\right]
     +4^{-j}\lambda a_2(u).
 \end{aligned}}                                                    \tag{1}
$$
直接展开两个相对熵即可。这里 $\lambda a_2(u)$ 是先按单平面倾斜后取第二平面的条件对数增压。它不是两份增压各自在原参考律下的平均。

## 同一张图上的反射

任取 $0<b<a<1$，小 $t>0$。置
$$
    R=\lceil t^{-a}\rceil,\quad t^b\le u=2^j t<2t^b,\quad
    \epsilon=t^{(a-b)/4},\qquad \eta=u/(1-\epsilon).
$$
以下 $L$ 过 $2R$ 的整数倍，每次先取 $n\to\infty$，再取 $L\to\infty$。记这种上、下极限为 $\overline{\lim},\underline{\lim}$。存在以 $2R$ 为周期的 $A$ 使
$$
 \boxed{\qquad
    \underline{\lim}\,2P(t)/t^2\ge f(t)-C\epsilon,
       \qquad
    \overline{\lim}\,2Q(u)/u^2\le f(\eta)+C\epsilon .
 \qquad}                                                            \tag{2}
$$
此处没有 $R^{-2}/t^2$ 一项。

把横面分成边长 $R$ 的方块。令 $\ell=\lfloor\epsilon R\rfloor$，$v(x)$ 是点到本块边缘格点的距离除以 $\ell$，截于一。按块棋盘号 $\sigma=\pm1$ 置
$$
     \phi(x)=\frac{\pi}2(1-\sigma v(x)),\qquad
     A(x)=\frac{\operatorname{arctanh}(\cos\phi(x)\tanh u)}u .
$$
则 $A=\sigma h$，$h$ 在所有小方块内相同，关于块的两条中垂线都反射对称。$h$ 介于零一，在块的 $\ell$ 层边带之外等于一，所以块内平均 $\bar h\ge1-C\epsilon$。

先给第一平面加 $t h$，不加棋盘号。全图对数配分对实偏移表凸，因给定半径后可用同一个非负的流展开再平均。故对平移平均取常表 $t\bar h$ 不增加配分。现在以第一横向为转移方向，把 $R$ 列的乘积记作 $D$。这里每一列是跨列实正转移的平方根夹住列内作用的指数乘子，见[反射铺满](../../../ising-to-o-n/work/continuity/charge-reflect.md#二一个标量表的反射铺满)。置 $m=L/R$，它是偶数。由 Schatten 不等式有
$$
                  |\operatorname{Tr}D^m|
                          \le \operatorname{Tr}(D D^*)^{m/2}.
$$
右侧仍在同一张图上，反射共轭恰在交替的块上变号。在第二横向再做一次，即得到 $tA$。所有取迹的配分均由流展开为正实数。因此 $\underline{\lim}P(t)\ge g(t\bar h)$。由 $0\le g(2t)\le C t^2$ 及凸性，$g(t)-g(t\bar h)\le C\epsilon t^2$。

上界按[过渡区代价与几何平均](../../../ising-to-o-n/work/continuity/smooth-charge.md#三过渡的代价)。具体地，取前四轴 $(X,Y,Z,W)$，$T$ 为 $XY,ZW$ 两个单位生成元之和，$U_x$ 为 $XZ$ 平面旋转 $\phi(x)$，$\Omega_x=U_x T U_x^{-1}$。时间边偏移矩阵 $\exp(-\mathrm i u\Omega_x)$ 的每点对数首值增量不超过
$$
               (1-\epsilon)g_L(\eta)+ C/(\epsilon R\ell).
$$
这里 $g_L$ 为同截面单平面增压。两侧的角在块缝上都为 $\pi/2$，故原证明中只用到的角差平方和除以面积为 $O(1/(R\ell))$。把 $Z,W$ 同时反号，原偏移和共轭后的偏移作逐点正矩阵几何平均，增压不增。验证其结果时，在四维块上写
$$
  -\mathrm i\Omega_x=\cos\phi\, J+\sin\phi\, K,\qquad J=-\mathrm i T .
$$
$J,K$ 为反对易的 Hermite 对合，反号共轭只把 $K$ 变成 $-K$。两个偏移矩阵为 $C\pm B$，其中
$$
 C=\cosh u\,I+\sinh u\cos\phi\,J,\qquad B=\sinh u\sin\phi\,K .
$$
由 $B C^{-1}B=(\sinh^2 u\sin^2\phi)C/(1+\sinh^2 u\sin^2\phi)$，其几何平均为
$$
       \frac{C}{\sqrt{1+\sinh^2u\sin^2\phi}}
                         =\exp(u A(x)J).
$$
可代入 $X(C+B)^{-1}X=C-B$ 验证。四轴之外恒为单位阵。所以得到的恰是 $Q(u)$ 的偏移。先送时间长、再送横边长，除以 $u^2/2$ 后的过渡误差至多 $C t^{2(a-b)}\epsilon^{-2}$，这就给出 (2)。

## 小量所迫使的分离

下面假设
$$
                   \limsup_{t\downarrow0} f(t)\log(1/t)>0 .          \tag{3}
$$
在零磁化点，若普通自由居中立方体的固定中心没有局部收敛到唯一平移不变态，则 (3) 必须成立，见[由增压回到柱端](../../../ising-to-o-n/work/center-plane/tilt-cost.md#结论)及[半步采样](../../../ising-to-o-n/work/ising-ii/prism/sampling.md)。有一列 $b\uparrow1$、$a=(1+b)/2$、$t\downarrow0$ 及任意大的对应周期图，使
$$
  \boxed{\begin{aligned}
       &P(t)\ge c\,t^2/\log(1/t),\qquad
                 Q(u)/(4^j P(t))\longrightarrow1,\\
       &\frac{D(\lambda\Vert\mu)+4^{-j}D(\lambda\Vert\nu)}{V P(t)}
                                     \longrightarrow0,\\
       &\lambda\left|\frac{a_1(t)}{V P(t)}-1\right|
        +\lambda\left|\frac{a_1(u)}{4^j V P(t)}-1\right|
        +\frac{\lambda a_2(u)}{4^j V P(t)}
                                     \longrightarrow0 .
  \end{aligned}}                                                     \tag{4}
$$
还可要求 $j\to\infty$、$V P(t)\to\infty$。因此在第一份倾斜律的典型记录上，第二平面在放大后的偏移下仍没有固定比例的条件增压。同时，第一份倾斜律相对于无场半径律的熵比所见的单平面增压小一个趋零的因子。

为证明选列，固定 $b$ 及上述 $a$，令 $s=\log(1/t)$、$H(s)=s f(e^{-s})$。选正常数 $\delta$ 使 $\limsup H>2\delta$。有任意大的 $s$ 满足 $H(s)\ge\delta$ 且
$$
           H(\log(1/\eta))\le(1+1-b) H(s).
$$
否则从充分大的 $s$ 且 $H(s)>2\delta$ 出发，重复 $s\mapsto\log(1/\eta)=bs+O(1)$，直到落入固定有界区间。每步均保持 $H\ge\delta$ 并以固定因子严格增长，所需步数随起始值趋于无穷，与有界区间上 $H$ 有界矛盾。选足够大的 $s$，可令 $s\epsilon\le(1-b)\delta$，$j$ 也任意大。代入 (2)，再取有限但任意大的横截面和足够长的时间，便有 $P(t)$ 的所述下界及
$$
            1\le Q(u)/(4^j P(t))\le (2-b)/b+O(1-b).
$$
常数可取与 $b$ 无关，因为各个 $b$ 固定后可以再放大 $s$。令 $b\uparrow1$，用 (1) 逐项即得第二行和第三行后两项所需的差额。最后
$$
              \lambda|a_1(t)-V P(t)|\le D(\lambda\Vert\mu)+2 ,
$$
因为似然比 $z$ 满足 $-z\log z\le1$ 于 $0<z<1$。这给出 (4)。

例如，只要在上述棋盘族中，对某个固定 $c_0>0$ 和足够接近一的 $b$，能一致证明
$$
         \frac{\lambda a_2(u)}{4^j}
                   +D(\lambda\Vert\mu)\ge c_0 V P(t)
                                -o\big(Vt^2/\log(1/t)\big)
$$
（先按 (2) 取大图），就排除了 (3)。所需比例可以任意小，只要与 $b$ 无关。对给定半径时两平面的独立性只给出了 (1)，不能直接估计第一份倾斜后第二平面的读数。
