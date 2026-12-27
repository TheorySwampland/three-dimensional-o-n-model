# 六份有限表上的五维体积

**固定共形聚点上的推导和条件检验，待复核。** 接[六份同域报告 Wf69](../weakform/six.md)与[反向凸输运的一阶矩](../exit/monge.md)。后者已有任意固定次数外幂的一阶矩。以下把五次体积直接投到六份实际字母上，只对投影后的一个正测度作检验。检验尚未得到。

## 条件

采用 Wf69 同一光滑正表 $T$。$U=B_{20N}$，$S=(T_i(\Phi))_{i\in U}$ 是全部单格概率，坐标总数 $m=O(N^3)$，$\Phi$ 为物理真场。每格有共同正底 $\kappa$。取一个全空间光滑的概率向量函数 $\tau$，在这些向量的固定邻域等于投向分量和为一的超平面，在其余处也有正底，导数全局有界。具体可在投影后以光滑截断与均匀概率混合。写
$$
       p_x(y)=\prod_{i\in U}\tau(y_i)_{x_i},\qquad
                \mu_l=E[p(S)^{\otimes l}] .
$$
$x$ 是整张表的取值，$\mu_l$ 正是 Wf69 的实际边缘。

取 $\sigma=\theta=e^{-N^{1/3}}$、$Y=S+\sigma Z$，$Z$ 为独立标准高斯，$\mu$ 为 $Y$ 的律。用 $F$ 表 $\mu$ 至标准高斯 $\gamma$ 的凸梯度收缩在此噪声下的版本，$G=F^{-1}$。由[收缩及其逆](../exit/monge.md#收缩及其逆)缩放后 $0<DF\le\sigma^{-1}I$，而 $DG\ge\sigma I$。置
$$
        F_\theta(y)=F(y)+\theta y,\qquad
        G_\theta=F_\theta^{-1},\qquad
        W_\theta(z)=\theta^5\|\bigwedge\nolimits^5 DG_\theta(z)\|\le1 .
$$
$F_\theta$ 强单调且为全空间光滑微分同胚。定义六字上的正测度
$$
     \Gamma(E)=\int W_\theta(z)
                     p(G_\theta(z))^{\otimes6}(E)\,d\gamma(z).        \tag{1}
$$

写 $p_*=s/(s-1)$ 同 Wf69。若有固定 $r>p_*$，沿一列 $N\to\infty$ 一致于六字上的任意事件 $E$ 满足
$$
        \boxed{\qquad \Gamma(E)\le e^{o(N)}\mu_6(E)^{1-1/r},\qquad} \tag{2}
$$
则这张表的维三读数 $J(H)$ 消失。条件不涉及实际切向、远端插入 $J$ 或任意路径伸长的高阶矩。允许在 (1) 略去 $W_\theta$ 而验证较强的检验。这里不要求把真实表换成加噪表后仍有局部环分隔。

## 体积公式

写 $M=DG(u)$，降序特征值 $\lambda_1,\ldots,\lambda_m$，$h=(|u+\theta G(u)|^2-|u|^2)/2$。用 $z=u+\theta G(u)$ 换元即得
$$
   \Gamma(E)=\theta^5\int e^{-h}
           \left(\prod_{j\le5}\lambda_j\right)
           \left(\prod_{j>5}(1+\theta\lambda_j)\right)
           p(G(u))^{\otimes6}(E)\,d\gamma(u).                       \tag{3}
$$
仅五根最大的轴不保留小正则项。由[凸输运增长](../exit/monge.md#收缩及其逆)同一单调球论证，
$|G(u)|\le C\sqrt m(\sqrt m+|u|)$，因为 $\mu$ 本身各坐标有共同平方指数矩。取 $\theta_0=c m^{-3/2}$。用 $u+\theta_0 G(u)$ 换元并控制高斯密度比，同[小的凸扰动 (2)](../exit/monge.md#小的凸扰动)，
$$
       \int e^{|h|}\det(1+\theta_0 M)\,d\gamma\le C.
$$
故 $\Gamma(\text{全体})\le C\theta^5\theta_0^{-5}$。总质量很小仍不能处理 $\mu_6(E)$ 极小时的 (2)。

## 保持实际起点的同伦

另取独立标准高斯 $Z'$，令
$$
       z_t=\cos t\, F_\theta(Y)+\sin t\, Z',
       \qquad y_t=G_\theta(z_t),\qquad 0\le t\le\pi/2 .
$$
取 $d$ 为对 $t$ 和真场变换的外微分，两高斯固定。令 $\xi=D\wedge P_1\wedge P_2\wedge P_3$ 同 Wf69。给定六个字 $x_i$，暂写 $p_i=p_{x_i}(y_t)$，对 $l=5,6$ 置
$$
       \alpha_l=\sum_{i=1}^l (-1)^{i-1}p_i\,
                        dp_1\wedge\cdots\widehat{dp_i}\cdots\wedge dp_l .
$$
定义交错密度 $b$，
$$
        b(x_1,\ldots,x_6)\mu_6(x_1,\ldots,x_6)
             =\int_0^{\pi/2} E_{Z,Z'}J
                       \big(\alpha_6(\partial_t,\xi)\big)\,dt .     \tag{4}
$$
对 $x_6$ 求和，只有 $i=6$ 的项留下，成为 $-dp_1\wedge\cdots\wedge dp_5=-d\alpha_5/5$。由 [Wf64 的李代数边界](../weakform/tetrahedron.md#读数和转移公式)，$J$ 消去沿真场取的三形式外微分在 $\xi$ 上的值。终点 $y_{\pi/2}=G_\theta(Z')$ 与真场无关，起点恰为 $Y$。于是
$$
   \sum_{x_6} b\,\mu_6
        =\tfrac15 E_Z J\big(\alpha_5|_{t=0}(\xi)\big)
        = E_Z J\big(p_{x_5}(Y)
                (dp_{x_1}(Y)\wedge\cdots\wedge dp_{x_4}(Y))(\xi)\big).
                                                                    \tag{5}
$$
第二步用 Wf69 首节同一交错性。

这里的求导可先截两高斯，并将 $S$ 在公式中当作一批落在紧集的实变量。固定 $N$ 及截断以后所用光滑函数各阶导数在相应紧集有界，故李代数恒等式和通常外微分可用。放开截断时 (4)、(5) 均只用一阶导数，$DF_\theta,DG_\theta$ 有全局上盖，$F_\theta(Y)$ 有各固定阶矩，$J$ 用[球面代表](../oddgain/fixed.md)即有支配收敛。

若所有 $\sigma Z_i$ 均在 $\tau$ 的上述邻域内，单枚字母概率及一阶导数因子的变化由 $C\sigma|Z_i|$ 及相应的原窗一阶变化控制。对整表逐位求导可统一除回 $p_x(S)$，分母只用逐位正底，乘积概率比至多 $\exp(C\sigma\sum_i|Z_i|)$。故 (5) 与 Wf69 的 $a\mu_5$ 在 $\mu_5$ 的每个固定有限阶上相差 $O_p(N^{C_p}\sigma)$。具体地，除回每份条件概率后用条件 Jensen，取 $J$ 的球面代表与四个方向导数的矩，再对高斯积分。例外情形按 $e^{C|U|}$ 的概率比及高斯尾 $C|U|e^{-c/\sigma^2}$ 即可。因而 (5) 满足 Wf69 所需的任意负幂误差。

## 只估计投到字母上的体积

$F_\theta(Y)$ 在 $u+\theta G(u)$ 处相对于标准高斯的密度为 $e^h/\det(1+\theta M)$。由增长界，对每个固定 $a<\infty$ 有一致 $L^a$ 上盖。这一结论对 $z_t$ 一致成立，因独立高斯旋转后取边缘只用条件 Jensen。

在 (4) 中每份 $d\log p_i$ 对 $y_t$ 的范数至多 $C\sqrt{|U|}$。将五个方向同时拉回到 $z_t$，费用正是 $\theta^{-5}W_\theta(z_t)$。随后四个真场方向用 $\|DF_\theta\|\le\sigma^{-1}+\theta$，时间方向用 $|F_\theta(Y)|+|Z'|$。把 $J$ 写成球面代表，合并为一个非负随机量 $D_t$，使
$$
 \sum_{\mathbf x\in E}|b(\mathbf x)|\mu_6(\mathbf x)
 \le \int_0^{\pi/2} E\left[
              D_t W_\theta(z_t)p(y_t)^{\otimes6}(E)\right]dt ,
 \qquad
             \sup_t\|D_t\|_a\le C_a N^{C_a}\theta^{-5}\sigma^{-4}
                         =e^{o(N)} .
$$
后式对每个固定有限 $a$ 成立，除显式两幂外只用球面代表和光滑真窗导数的固定阶矩。

用两次 Hölder，第一次去掉 $D_t$，第二次把 $z_t$ 的密度换回 $\gamma$。因 $0\le W_\theta p(y_t)^{\otimes6}(E)\le1$，得到
$$
        \sum_{\mathbf x\in E}|b|\mu_6
             \le e^{o(N)} \Gamma(E)^{(1-1/a)^2}.
$$
若有 (2)，取 $a$ 充分大使 $\beta=(1-1/r)(1-1/a)^2>1-1/p_*$。在 $E=\{|b|>v\}$ 上使用并积分，有任意 $p_*<t_0<(1-\beta)^{-1}$ 的 $\|b\|_{t_0,\mu_6}\le e^{o(N)}$。据 (5) 及 Wf69 (2)，$J(H)=0$。

这把可能的失败定位在一类六字事件上。若 $J(H)\ne0$，则每个 $r>p_*$ 都有 $c_r>0$，使所有充分大 $N$ 上存在 $E_N$ 满足
$$
       0<\mu_6(E_N)\le e^{-c_r N},\qquad
       \Gamma(E_N)\ge e^{c_rN}\mu_6(E_N)^{1-1/r}.
$$
确实若最优比的对数正部除 $N$ 有趋零子列，即有 (2)。再用 $\Gamma\le1$。这项必要条件只针对投后的真实六字，未断言 (1) 本身给出了反向控制。
