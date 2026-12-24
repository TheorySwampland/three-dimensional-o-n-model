# 比分量数更大的近区和带偏心的反射

研究推导，待复核。只取 $|\beta-NG_0|\le C_0,\ \beta\in\mathcal D_N,\ m_*=0$。用[远端方程](response.md#两次求导)的记号。以下 $\lesssim_\circ$ 允许**任意**小的固定正幂 $N^\epsilon$，常数可依赖 $\epsilon$。在有限次调用中，每次可先用更小的指数。$\lesssim_*$ 仍只允许固定的对数幂。

## 近区

设 $N\le H\le N^{11/10},\ |a|_\infty\ge H$。允许将所有近标签放在 $Q_{cH}$，每处内点估计可以减小固定的 $c>0$。有
$$
  \begin{aligned}
     |g(x)-G(x)|&\lesssim_\circ N^{-1}\langle x\rangle^{-1}
                                            +N^{-3/2},\quad G=U/b,\\
    g(a-u)&\asymp g(a),\qquad
     |\nabla^k g(a-u)|\lesssim_* H^{-k}g(a) \qquad (|u|\le cH).
  \end{aligned}                                                    \tag{1}
$$
第一式由[旧窗口 (3)](half.md#任意小于二分之一的共同窗口指数)、$d=O_\circ(N^{-1/2})$、$J$ 的[一次倒数界](outer.md#远点和修正核)及 $|U_t-U|\lesssim\sqrt t$。特别在半径 $C H$ 内 $g(x)\lesssim\langle x\rangle^{-1}$，并且[换核](move.md#偏移后的三点积)在半径 $l\le C H$ 的绝对和为
$$
          \|M_l\|_1\lesssim_\circ N^{-1}+l N^{-3/2}.                \tag{2}
$$
因为测试核乘 $\langle i-j\rangle^{-1}$ 每个较大距离层只付对数。

对第二式，在 $|x|_\infty\ge N/2$，由[无下限的点源](length.md#归一化的内插)及[旧窗口的比较](half.md#证明)有
$$
                  |\beta\mathcal Lg(x)/g(x)|\lesssim_\circ N^{-2}.
$$
确实旧比较的中心值 $\mu$ 在 $\beta\in\mathcal D_N$ 时满足 $|\mu|\le e$，否则负向的比较得到 $\mu\ge-e$ 而正向的比较在 $\mu>e$ 时强制可和。故 $\mathcal L g$ 的相对值为 $O_\circ(N^{-3})$，在半径 $cH$ 用[原内点可比性](cancel.md#初始界的半径)即得。差分直接用[无分母限制的三向多项式内插](length.md#归一化的内插)，任意固定阶都成立，因为 $g(a)$ 下界只损失 $|a|$ 的固定幂。此后所有远标签展宽，包括[平移近端](broad.md#近标签的光滑展宽)，均可用至半径 $cH$，内插误差可取任意固定的 $N$ 负幂。

## 可调用的估计

一个远源及两个经反射的远源之差 $\Delta$，采用[归纳命题](induct.md#归纳的形式)的约定。$K(i)=\langle i\rangle^{-2},\ \phi_i=\langle i\rangle^{-1}$。在上述近区有
$$
 \begin{aligned}
   |D_i-D^*(i)|&\lesssim_\circ N^{-1}\phi_i+N^{-2},\\
   |R_{ij}|&\lesssim_\circ\phi_i+\phi_j+N^{-1},&
   |\Delta D_i|&\lesssim_\circ N^{-2},\\
   |\Delta R_{ij}|&\lesssim_\circ N^{-1}
              +N^{-2}\langle i-j\rangle^2(\phi_i+\phi_j).
 \end{aligned}                                                     \tag{3}
$$
$D^*$ 见[单端正号](sign.md#结论)。对光滑的 $u$ 双窗有
$$
 \left|\sum\rho E\right|\lesssim_\circ u^{-2},\qquad
 \left|\sum\rho\Delta E\right|\lesssim_\circ (uN)^{-1}
                 \quad(\text{第二式要求两中心距至多 }Cu)             \tag{4}
$$
先取 $u\le N^{1-\epsilon}$，$\epsilon$ 可任意小。

确实，[单端正号 (1)](sign.md#结论)及[旧半径归纳](propagate.md)中的 $H_*$ 可以改为当前近区半径。在这些证明中只扩大各标签的允许位置，各次局部测试半径仍不超过旧的 $N^\lambda$，$\lambda<1$。原有关于 $H_*$ 的要求只是内区 $g$ 的一次倒数及 (1) 的远源控制，两者现已具备。远离原点时按[较大内区的说明](induct.md#归纳的形式)，把测试中心平移，逐次内缩，接触行消失或用到原点的距离。$D^*$ 的比较在外区可直接用 $|D_i|+|D^*(i)|\lesssim_* N^{-2\lambda}+K(i)$。最后一个 $\Delta R$ 界原来只需 $|i-j|\le C N^{2\lambda-1}$。更大间距可用两个单源界，损失任意小的幂。(4) 只要先把 $\lambda$ 取得充分接近一即可。任意常数倍的 $N^{1-\epsilon}$ 上也可如此。

## 小间距和奇部分

还有
$$
 \begin{aligned}
    |\Delta R_{ij}|&\lesssim_\circ \langle i-j\rangle^2/N^2
                               &&(|i-j|\le N^{1/3}),\\
    |R_{ij}(a)-R_{ij}(-a)|&\lesssim_\circ
        (1+\langle i-j\rangle(\phi_i+\phi_j))/N
                               &&(|i-j|\le N^{1/3}).
 \end{aligned}                                                      \tag{5}
$$
为第一行，先观察 (4) 第二式在 $u=1$ 时可扩到 $|p-q|\le C N^{1/3}$。采用[旧双窗证明](propagate.md#再做反射差)，内半径 $h=P^{2/3},\ P=N^{2\lambda-1}$，取 $\lambda$ 接近一。

* 分部及 $N^{-1}$ 项均不要求两个外窗接近。$\Delta D_i$ 的项至多 $O_\circ(\sqrt h/N^2)$。$H_{(p,q)}(i)\Delta R_{ij}$ 中两个峰仍分别对任意平移的 $\phi_i,\phi_j$ 作[三次方估计](extend.md#最终双窗口)，总计 $O_\circ(1/N)$。
* 对 $i=p,q,0$ 三行都可直接取绝对值。凡含 $\Delta R$ 的项按 (3) 用 $|p-q|^2\le C N^{2/3}$ 及行上 $|j-i|$ 的二次矩 $O_*(1)$。原点行的偏移用[一阶内插](extend.md#偏移原点行)，另付 $|j|/N$ 的行和。换核直接用[移动卷积](move.md#偏移后的三点积)迭代，常数代价 $O_*(h/N)$。这给 $|\Delta E_{pq}|\lesssim_\circ 1/N$。

令 $D=\langle i-j\rangle$。作[六维混合差反演](reflect.md#近对角的二点积响应差)，半径 $L=N^{1-\epsilon}$，在 $(i,j),(j,i),(i,i),(j,j)$ 间取混合差，因为 $R$ 对称且零对角。格林核每层尺度 $u$ 质量 $O(u^2)$，当 $u\ge C D$，混合差再乘 $O(D^2/u^2)$，任意固定阶光滑界也如此。余项为 $O_*(D^2/L^3)$，利用宽 $L$ 的 $R$ 双窗平均。对 $\Delta E/N$ 在 $u\le C D$ 用刚才的点态界，大于此用 (4)，得 $O_\circ(D^2/N^2)$。$\Delta D_i$ 乘 $g$ 的项至多 $O_\circ(D/N^2)$。原点行上 $\Delta w_y\lesssim_*\langle y\rangle^2/N^2$，层质量变为 $O(1/u)$。因一端触及原点，$|y|\lesssim u+D$，故总计 $O_\circ(D^2/N^2)$。

奇部分甚至不用混合差，取同样半径分别反演。$E$ 用 (4) 第一式，乘 $u^2/N$ 求和，边缘余项用 $1/L$，合计 $O_\circ(1/N)$。对 $D_i(a)-D_i(-a)$ 用 (3) 第一式，在层上 $\phi_x g(x-y)$ 的平均至多 $C/u^2$，也只需 $O_\circ(1/N)$。原点行的 $|w_y(a)-w_y(-a)|\lesssim_* |y|/N$，层质量 $O(1/u)$ 且仅在 $u\gtrsim\min(\langle i\rangle,\langle j\rangle)$ 时存在。这证明 (5)，最后令 $\epsilon$ 任意小。

若把两远源分别反射后全部再平移 $-v$，原分母不动，记成 $\Delta^v$。对 $D\le N^{1/3}$ 有
$$
 |\Delta^v R_{ij}|
   \lesssim_\circ
    \frac{D^2+|v|(1+D(\phi_i+\phi_j))
                  +|v|^2(\phi_i+\phi_j+N^{-1})}{N^2}.              \tag{6}
$$
确实从未偏移的偶部分起步，一阶变化只用奇部分，二阶变化用单源。严格地说，把 $R_{ij}(a)$ 的分母固定在原值，考察 $u\mapsto N\operatorname{Cov}(C_{0,a+u},C_{ij})/g(a)$ 和将 $a$ 换成 $-a$ 的相应式。第一函数在 $u$ 与第二函数在 $-u$ 之差由奇部分界控制，因 $g(a+u)=g(-a-u)$。对差取一阶、对两个函数分别取二阶，使用 (1) 中相同的多项式内插和 Markov 界，分别多付 $O_*(1/H),O_*(1/H^2)$。格点上作奇偶拆分即可。无论 $D$ 多大，由同一方法还有
$$
    |(\Delta^v-\Delta)R_{ij}|
        \lesssim_\circ (|v|/N)(\phi_i+\phi_j+N^{-1}).              \tag{7}
$$
