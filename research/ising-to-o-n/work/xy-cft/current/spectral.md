# 从磁四点误差定量控制交叠特征函数

**一般有限图估计，研究推导待复核。** 沿用[有向行逼近](flow.md)的初始零场 XY，点积二点 $G$ 限制在大小为 $N$ 的点集 $V$ 上。令 $A=G/X$，$Y=\mathbf1_V$。取两个独立副本 $z_j,\tilde z_j$，令
$$
      W=X^{-1}\sum_{j\in V}\Re(z_j\tilde z_j),\qquad
      D=L^0_{YY;YY}/(NX)^2 .
$$
$L^0$ 为[四点缺损](background.md#状态和结论)。设 $0<D\le1$，某个固定 $1\le p<2$ 和 $C_0<\infty$ 满足
$$
           \operatorname{tr} A^p\le C_0,\qquad
                   \max_j (A^2)_{jj}\le C_0/N .                   \tag{1}
$$
则对任意实 $t$，
$$
  \boxed{\quad
       \left|\mathbb E e^{itW}
          -\det(I+t^2 A^2/4)^{-1}\right|
                     \le C(1+t^2)\,D^{(2-p)/32}.
      \quad}                                                       \tag{2}
$$
常数仅依赖 (1) 中两参数。和[交叠的矩极限](../recurrent/bubble.md#没有外腿的重叠矩)相比，以下取更强的谱假设，误差适用于增长的频率。

## 有号向量磁窗

对复表 $h$ 写
$$
   S_h=\frac1{\sqrt{NX}}\sum_{j\in V}\Re(h_j z_j),\qquad
   H=\|h\|_\infty .
$$
不需 (1) 就有数值常数 $C$ 使
$$
      \left|\mathbb E e^{i S_h}
                     -e^{-\mathbb E S_h^2/2}\right|
                       \le C\min(1,D H^4).                         \tag{3}
$$
只须证明 $H=1$ 时，对 $m\ge2$，
$$
 \left|[s^{2m}]\log\mathbb E e^{s S_h}\right|
                                   \le C^m D^{m/2}.                \tag{4}
$$
这是[有号累积量](../virial/four.md#不同方向可以各自付费)沿一条复表所需的阶数控制。奇数项由整体转角消失。用 (4) 恢复 $H$，当 $C H^2\sqrt D$ 足够小时，对数在 $s=\mathrm i$ 收敛，二次项以后的和为 $O(D H^4)$。取指数并利用方差非负可得 (3)，余下用模至多一。

为证 (4)，把实部、虚部各拆正负部分得四张非负表 $u_\ell\le Y$。用
$$
         (a\cdot z+b\cdot\bar z)/\sqrt{NX},\qquad
       a=\sum_\ell r_\ell u_\ell,\quad b=\sum_\ell s_\ell u_\ell
$$
代替 $S_h$。先在八个参数的单位实立方体上取值。由[两荷源稳定逼近](../../loop/charge.md#带电荷的实轴响应)，一元矩母函数由 $\prod_k(1+\lambda_k s^2)$ 的局部一致极限给出，$\lambda_k\ge0$。比较四次项，
$$
          \lim\sum_k \lambda_k^2
                =L^0_{aa;bb}/(2N^2 X^2)\le 4^4 D/2 .
$$
最后一步用各项非负。因 $\sum\lambda_k^m\le(\sum\lambda_k^2)^{m/2}$，(4) 对这组参数成立。该系数是八变量次数至多 $2m$ 的多项式。把各参数移到实现 $a=h/2,\ b=\bar h/2$ 的复数，模都不超过一。每个变量的次数若至多 $d=2m$，在 $0,1/d,\dots,1$ 作 Lagrange 插值，基函数绝对值之和至多
$$
            \sum_{j=0}^d \frac{(2d)^d}{j!(d-j)!}\le (4e)^d.
$$
故八次插值的代价仍是 $C^m$，得到 (4)。

## 先取谱投影再逐份换域

取 $0<\mu\le1$，记 $P=\mathbf1_{[\mu,\infty)}(A)$。将
$W$ 换成 $X^{-1}\Re(z^{\mathsf T}P\tilde z)$。被扔掉部分的二阶矩为
$$
        \frac12\operatorname{tr}((I-P)A^2)\le C\mu^{2-p}.
$$
同样估计对两份独立同协方差圆复高斯成立。保留 $P$ 后，先只把 $z$ 换成高斯，给定 $\tilde z$ 时 (3) 的场表是 $h=t\sqrt{N/X}\,P\tilde z$。由 (1)，
$$
        P_{jj}\le C_0/(N\mu^2),\qquad
        \mathbb E\|P\tilde z\|_2^2/X=\operatorname{tr}(PA)
                                       \le C_0\mu^{1-p}.
$$
于是 $|(P\tilde z)_j|^2\le P_{jj}\|P\tilde z\|_2^2$ 给
$\mathbb E H^2\le C t^2\mu^{-1-p}$。由 (3)，取期望的误差至多为 $C\sqrt D\,t^2\mu^{-1-p}$。再把另一份换成高斯同理，两处仅使用对方的协方差。高斯特征函数在特征基中逐个计算，故 (2) 左边至多
$$
            C|t|\mu^{1-p/2}+C\sqrt D\,t^2\mu^{-1-p}.
$$
取 $\mu=D^{1/16}$ 即得。

## 实色圈的两档费用

令 $l_\gamma=\sum_{i\in V}T_i(\gamma)/X$，用[初表时间](crossing.md#同时的下尾)。有常数 $c,C>0$ 只依赖 (1)，在 $D$ 充分小、
$$
                    1\le t,\quad t^p\le c\log(1/D)
$$
时成立
$$
 \boxed{\quad
  \Pr\left\{
    \sum_{\gamma:\, t l_\gamma\le1} l_\gamma^2\le C t^{p-2},
       \quad
    \sum_{\gamma:\, t l_\gamma>1} l_\gamma\le C t^{p+1}
            \right\}\ge e^{-C t^p}.
       \quad}                                                      \tag{5}
$$
第一步沿用[实色余弦乘积](../zero/light.md#交叠的特征函数)。因 $\log(1+x^2)\le C_p x^p$，(2) 中行列式的倒数至少为 $e^{-C t^p}$，缩小 $c$ 后特征函数仍有这一形式的下界。由小圈的 $|\cos(t l_\gamma)|\le e^{-t^2 l_\gamma^2/2}$，并在其余圈和反正弦余量上取模至多一，得 (5) 中第一件事的概率至少是 $e^{-C_1 t^p}$。

再用固定小正数 $s$。逐项展开两层，磁窗复 Wick 上界给出
$$
         \mathbb E e^{s W}\le \det(I-s^2 A^2/4)^{-1}\le C .
$$
确实在 $W$ 中把实部写成两项的半和，每个单项式在两层各有一份同样的中性矩，或两者都为零。各层用高斯配对上界，得同协方差高斯交叠的指数矩。第二步用算子范数及 $\operatorname{tr} A^2$ 的一致界。另一方面实色时间在给定圈表后给出 $\prod_\gamma\cosh(s l_\gamma)$ 乘各点余量的指数矩，余量因子都至少为一。由 $\log\cosh(s l)\ge c_s\min(l^2,l)$，
$$
             \mathbb E \exp\left(
                  c_s t^{-1}\sum_{t l_\gamma>1} l_\gamma\right)\le C.
$$
取充分大的系数，第二件事的失败概率至多为前者下界的一半，即证 (5)。

## 有号预测允许增长的外部费用

取 $D\to0$ 的图列，(1) 一致成立，并有 $\max_i(AY)_i\le C_0$。使用[外部半径的费用](crossing.md#外部半径的费用)时，设 $T$ 含 $V^c$，$0\le f\le Y$，$b$ 为 $T\cap V$ 上任意绝对值不超过一的表。若
$$
           X\|w\|_\infty
                  =o\left((\log(1/D))^{(2-p)/(1+p)}\right),        \tag{6}
$$
则有
$$
          G_{-T}(f,f)\le G(f-b,f-b)+o(NX).
                                                                    \tag{7}
$$
这是[有界费用版本](../zero/limited.md)在更强谱假设下的定量延伸。

的确取 $v=\mathbf1_{T\cap V}$，假定 (7) 失败。抽到正差至少为固定 $dNX$ 的子列。用 (1) 及 Cauchy，[同时下尾](crossing.md#同时的下尾)的参数满足
$$
            \epsilon_*\le \sqrt{\operatorname{tr} A^2}\sqrt D .
$$
故可取 $\lambda=c_d\log(1/D)$，有 $Z_\lambda>c'_d\lambda$，例外概率至多 $C_d D^{c''_d}$，各常数严格正。另一方面，以
$$
                   t=\delta (\log(1/D))^{1/(1+p)}
$$
代入 (5)。该事件概率大于例外概率，且在其中
$$
    Z_\lambda\le C t^{p+1}+C\lambda X\|w\|_\infty t^{p-2}.
$$
因为 $a_\gamma\le l_\gamma,\ d_\gamma\le X\|w\|_\infty l_\gamma$，大圈逐枚付 $a_\gamma$，小圈逐枚付 $\lambda a_\gamma d_\gamma$。先固定充分小的 $\delta>0$，再用 (6)，矛盾。

## 三维原格上的一项充分条件

在三维 $\beta_\chi$ 自由态，取 $V=Q_{M R}$，固定 $M\ge1$，$X=X_R$ 为全格点积二点盒和。取 $D\to0$ 的半径列，假定对某个 $3/2<d\le2$，
$$
                  X_r/X_R\le C(r/R)^d\quad(1\le r\le R).          \tag{8}
$$
则任意 $3/d<p<2$ 都有 (1)。因此，若在此列上对某个 $0<\nu<(2d-3)/(d+3)$ 及[真二荷包络](../zero/exterior.md) $B_\rho(R)$ 有
$$
                    X_R B_\rho(R)=O((\log(1/D))^\nu),
$$
即有 (7)。其中左边用 $V\setminus T$ 的实际有限自由图，右边用全格。具体地，选 $p>3/d$ 足够近，外部端因子与补边费用给 $\|w\|_\infty\lesssim B_\rho(R)$。在每个尺度用足够大的自由盒逼近无删点图，$V$ 的全部二点、四点及上述谱界均可任意逼近，$V$ 外都列为删除点。故只需证明全格二点限制的谱界。这里只取得这一增长范围，未给一般 Wick 列的费用上界。

固定 $3/p<d'<d$，故 $d'<2$。由[逐坐标不增及点值界](../../infrared/scale.md#自由态与两个方向的反射)和 (8)，在 $1+|x|\asymp r\lesssim_M R$ 时，
$$
               G(x)/X_R\le C_M R^{-d'} r^{d'-3}.
$$
这里 $|x|$ 为最大范数。二进求和给出 (1) 的平方行上界及 $A$ 的行和上界。对整数 $1\le h\le R$，令 $\Pi_h$ 是对 $V$ 内边长 $h$ 的分割盒取平均的正交投影，边缘盒可较小。则
$$
            \|(I-\Pi_h)A\|_{\rm HS}^2\le C_M(h/R)^{2d'-3}.         \tag{9}
$$
确实对任一 $|u|\le h$ 的位移，估计 $G(x+u)-G(x)$ 的平方在 $|x|\lesssim_M R$ 中之和。$|x|\le4h$ 处直接付两份平方和。对 $|x|\asymp r\ge4h$，分三次平移。在每根平行线上分成有界个单调区间，绝对差之和至多 $C h$ 倍这档的点值上界。所用平移始终留在可比的壳内，因此平方和至多 $C h r^2$ 倍该上界的平方。乘以 $N/X_R^2$ 后给
$C_M(h/r)(r/R)^{2d'-3}$，可从 $h$ 起二进求和。分割盒可取成各边长都在 $[h,2h]$，上述位移界换成 $2h$ 只改常数。于是每行与其盒平均之差平方可按所有位移的均值付费，得 (9)。

投影的秩为 $O_M((R/h)^3)$。按降序记 $A$ 的特征值为 $\lambda_j$，对超过该秩两倍的 $j$ 有 $(j/2)\lambda_j^2\le \|(I-\Pi_h)A\|_{\rm HS}^2$。取 $h\asymp_M R j^{-1/3}$ 使秩至多 $j/2$，有界的 $j$ 用行和上界。由 (9) 得 $\lambda_j\lesssim_M j^{-d'/3}$。因为 $pd'>3$，这证明了所需迹界。
