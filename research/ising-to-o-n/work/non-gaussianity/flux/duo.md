# 两两靠近的磁窗在振幅条件下仍有交叉量

**研究推导，待复核。** 先作有限图估计。设 $N\ge3$，最近邻条件在本页不需要，取零场铁磁单位球面。沿一根轴写 $X_i=\sqrt2 s_i^1$，取 $k$ 对非负窗 $f_i,h_i$，令 $A_i=X_{f_i},\ B_i=X_{h_i}$。$\pi$ 是真空均值，$G(a,b)=\pi X_a X_b$。各对都满足 $\pi A_i^2=\pi B_i^2=1$。置
$$
 \begin{aligned}
    \delta&=\max_i\sum_{j\ne i}\sqrt{G(f_i+h_i,f_j+h_j)},\\
    \Delta&=\max_i \left(G(f_i+h_i,f_i+h_i)^2
                                 -\pi(A_i+B_i)^4/3\right),\\
    \sigma^2&=\max_i \pi(A_i-B_i)^2 .
 \end{aligned}
$$
取一根或两根轴组成含第一轴的块，以 $a$ 表该块在各点的平方振幅。给出 $a$ 后，这一块为实际半径的零场 Ising 或 XY。记 $U_i=\pi[A_i B_i\mid a]$。

## 结论

任给 $M>0$，存在 $\epsilon>0$ 和 $\nu>0$，只要 $\delta+\Delta+\sigma\le\epsilon$，就有
$$
        \boxed{\qquad
          \pi\{U_i\le\nu\text{ 对每个 }1\le i\le k\}
                                \le C e^{-Mk}.
         \qquad}                                                   \tag{1}
$$
$C$ 可取绝对常数。参数门槛与 $k$ 无关，任意子表均可单独用。允许 $f_i=h_i$。

## 每对只作一组

给定 $T>1$，$\epsilon$ 充分小时有
$$
   \sup_{\max_i |z_i|\le T}
      \left|\pi\exp\left(\sum_i z_i(A_i-B_i)\right)\right|
                                        \le e^k .                  \tag{2}
$$
说明为何一组内部的两项即使几乎相同也无妨。先考虑 $0\le u_i,v_i\le1$，置 $Y_i=u_i A_i+v_i B_i$。非零的 $Y_i$ 有
$$
    (u_i+v_i)/\sqrt2\le\|Y_i\|_2\le u_i+v_i.
$$
$Y_i/\|Y_i\|_2$ 对应的非负窗受 $\sqrt2(f_i+h_i)$ 支配，故其四阶亏损至多 $4\Delta$，按[非负窗的四次放大](../spur/mixed.md#受控子窗)。相应的跨组平方根行和至多 $\sqrt2\delta$。由[小相关与小亏损 (1) 的证明](../slow/sample.md#小相关与小亏损的联合使用)，在
$$
     \log\pi\exp\left(z\sum_i Y_i\right)
$$
中，$2m$ 次系数的模对 $m\ge2$ 至多 $k(C(\delta+\sqrt\Delta))^m$。这里只在非负方向使用单变量零点估计，标量系数 $\|Y_i\|_2$ 至多二，零窗直接省掉。

将该系数看作 $2k$ 个参数的 $2m$ 次齐次多项式。按[正立方到复多盘](../slow/array.md#从一条实线到复多盘)推到复单位多盘，只多绝对常数的 $2m$ 次幂。故可改用 $u_i=z_i/T,\ v_i=-z_i/T$，并在 $z=T$ 代入，收敛半径可预留一倍。二次项的模直接由 $T^2 k(\sigma^2+\delta^2)/2$ 控制。奇次项为零，合得 (2)。

写 $J$ 为任意子表，$\eta>0$ 固定。$2|J|$ 阶的系数由 (2) 的 Cauchy 公式给出
$$
       \pi\prod_{i\in J}(A_i-B_i)^2
                        \le (2e/T^2)^{|J|}.
$$
取 $T$ 足够大，即可令此上界至多为 $\eta^{|J|}$。又取 $0<l<1$，置 $s_l(x)=(\sin(x/l)/(x/l))^2$，零点按连续值延拓。它是模至多 $2/l$ 的频率余弦的概率混合，高斯平均至多 $C l$。由[中心化特征函数 (3)](../slow/sample.md#中心化特征函数的乘积)在每个子表上积分频率、展开乘积，有
$$
              \pi\prod_{i\in J}s_l(A_i)
                          \le (C l+\eta)^{|J|}.
$$
此处 $\epsilon$ 可在 $T,l,\eta$ 都固定之后再取小。两式皆没有个数增加造成的总阶阶乘。

## 从角图回到物理量

给出全部 $a$，写 $P_i=\pi[A_i^2\mid a]$，$Q_i=\pi[B_i^2\mid a]$。取 $\nu=l^2/32$。若 $U_i\le\nu$，则至少一个事件有固定的条件概率下界 $c_0>0$，
$$
                        |A_i|\le l,\qquad |A_i-B_i|\ge l/4 .
$$
确实若 $P_i\le l^2/4$，第一事件的条件概率至少 $3/4$。否则
$$
   \pi[(A_i-B_i)^2\mid a]=P_i+Q_i-2U_i\ge 3(P_i+Q_i)/4 .
$$
由条件零场两种模型的[非负同窗高斯矩界](../amplitude/tilt.md#一根外腿的高阶相对估计)，四次差均值至多 $24(P_i^2+Q_i^2)$，用 Paley–Zygmund 即得第二事件的结论。

因此若所有 $U_i\le\nu$，在该条件下以至少 $c_0/2$ 的概率，有至少 $c_0 k/2$ 个编号满足两事件之一。这里仅用总数的期望和总数至多 $k$，不假定条件独立。放开振幅，再看其中一种事件至少发生 $c_0 k/4$ 次的概率。第一事件用 $s_l(x)\ge(\sin 1)^2$，第二事件用平方差，由上节及并集界，(1) 的左边至多
$$
      (4/c_0)\,2^k
       \max\left\{\frac{C l+\eta}{(\sin 1)^2},
                                 \frac{16\eta}{l^2}\right\}^{c_0 k/4}.
$$
先缩小 $l$，再缩小 $\eta$，最后取 $\epsilon$ 即得 (1)。
