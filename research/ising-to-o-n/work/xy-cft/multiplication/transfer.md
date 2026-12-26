# 同号方向损失可和时的单荷联合正规变化

**条件定理，研究推导待复核。** 在[统一下界](lower.md)的三维零场自由 XY、$\beta_\chi$、W、H 下，固定一荷数 $j\ge1$。写
$$
   \xi_j(h,t)=\frac{N_{j-1}(h,t)N_{j+1}(h,t)}{N_j(h,t)^2},
   \qquad
   D_j(h,t;\alpha)=\frac{N_j(\lfloor\alpha h\rfloor,t)}{N_j(h,t)}.
$$
假定
$$
 \boxed{\quad
  \lim_{L\to\infty}\ \limsup_{t\to\infty,\ h/t\to\infty}
                  \sum_{i\ge0:\ 2^i t\le h/L}\xi_j(h,2^i t)=0 .
       \quad}                                                     \tag{1}
$$
例如 $\xi_j(h,t)\le C(1+\log(h/t))^{-1-c}$ 对充分大的 $t,h/t$ 及某个 $c>0$ 一致即足。则 $\delta_j=p_{j-1}+p_{j+1}-2p_j>0$ 且
$$
 \boxed{\begin{aligned}
    D_j(h,t;\alpha)&\longrightarrow\alpha^{-p_j}
              &&(t\to\infty,\ h/t\to\infty),\\
   \frac{-\log A_j(h,t)}{\log(h/t)}&\longrightarrow p_j
              &&(t\to\infty,\ h/t\to\infty).
 \end{aligned}}                                                     \tag{2}
$$
第一行在 $\alpha$ 的正紧区间一致。联合极限亦可限于任意指定 $C>0$ 的 $h/t\le\log^C(2+t)$，此时 (1) 最好放宽到 $h/t\le 2\log^C(2+t)$ 来容纳下述镜距取整。此条件只用于本荷，不要求相邻荷的独立主幂。尚未证明任意高荷满足 (1)。

## 沿固定镜面加倍窗宽

若 $\delta_j=0$，由[各荷常数比较 (1)](lower.md#一枚中介窗给全部同号团的统一下界)，在极限磁场中 $\xi_j^*(b)$ 对一切大 $b$ 都有一致正下界。任取大整数 $L$，先取 $b$ 为 $L$ 的充分大整倍数，再取 $h=bt$，使 $t$ 足够大，可让 (1) 的和沿一条对角列任意大，矛盾。

取 $1\le\alpha\le2$。由[两次镜距比较 (4)](exponent.md#同号方向随镜距的变化)，将其中 $2h$ 换成 $\lfloor\alpha h\rfloor$ 就有
$$
             |D_j(h,t;\alpha)-D_j(h,2t;\alpha)|
                             \le C_j\xi_j(h,t).                     \tag{3}
$$
只用了正转移收缩，未假设左边两项有绝对正下界。沿 (1) 的宽度表逐项求和，终端宽度 $u$ 满足 $L/2\le h/u<L$。固定 $L$ 时，由 W 和正的固定倍率极限，
$$
 \sup_{1\le\alpha\le2}
 \left|D_j(h,u;\alpha)-
       \frac{A_j^*(\alpha h/u)}{A_j^*(h/u)}\right|\longrightarrow0 .
$$
取任意一列倍率和 $\alpha$，抽紧集聚点，再用移动体窗的磁矩收敛即可。现在令 $L\to\infty$，由[严格凸点的常数极限](exponent.md#任意倍率和严格凸点)及 (1)，得到第一行。更大正倍率用有限次相乘，取整可先在实倍率稍大的紧集用单调性夹逼，小于一的倍率用倒数。若 (1) 仅给上述多对数区间，先用起始镜距不超过目标镜距的若干个 $[1,2]$ 倍率即可，最后一步由 (3) 允许再到两倍；对任意指定正紧区间也可一开始就在 (3) 取相应的 $[1,C']$，费用仍为同一右端。

固定小 $\epsilon>0$，按 $\alpha=2$ 使 $D_j$ 在充分大的 $t,h/t$ 上介于 $2^{-p_j-\epsilon}$ 和 $2^{-p_j+\epsilon}$。从镜距为 $t$ 的固定大倍数开始迭代，以单调性夹住末段，起始的 $A_j$ 与一可比。得 (2) 第二行。

进一步，若 $t\le u$ 且 $t,h/u\to\infty$，则两磁团的归一化镜像内积 $\rho_j(t,u)\to1$，由[夹角 (2)](../twoleg/angle.md#夹角)沿宽度表和最后一次不到两倍的变宽即得。所用倍率若有限制，按 $h/t$ 所在范围。同一论证对正窗换成固定宽度比例、密度有统一上界且在正体积子集有统一下界的概率窗也成立，使用[同号腿的反射](../twoleg/width.md#一根内腿)对改变之前和之后的范数及右侧各项分别作常数比较。

## 联合主幂与硬角的边界

记
$$
     l_j=\liminf_{t\to\infty,\ h/t\to\infty}
                    \frac{-\log A_j(h,t)}{\log(h/t)}.
$$
由[角差谐波上界](../twoleg/angle.md#两项无条件的形状约束)及[下界 (1)](lower.md#一枚中介窗给全部同号团的统一下界)，
$$
       \lambda_j\le l_j\le p_j,\qquad
     \limsup_{t\to\infty,\ h/t\to\infty}
             \frac{-\log A_j(h,t)}{\log(h/t)}=p_j.
$$
上极限的反向取 $h/t$ 缓慢增长的对角列。由此只要 $l_{j-1}+l_{j+1}>2p_j$，就有 (1) 的严格幂版本。换言之，若 (2) 中的对数极限失效，则必有
$$
                         l_{j-1}+l_{j+1}\le2p_j .                  \tag{4}
$$
即使 $\delta_j>0$，(4) 仍允许邻荷的原格主幂同时下降，因而只知可见场的严格凸性还不能按此法逐荷传递。
