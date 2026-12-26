# 末端多边形与完整条带缺额的同一极限

**原格定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$，前缀选取只用到
$$
                  \liminf_{k\to\infty} P_k/k<\infty.                \tag{1}
$$
这等价于[二进压强前缀均值下极限有限](../modular/selection.md#前缀和尺度)，现已由[全部尺度的压强界 (2)](../cofinal/bound.md)得到更强的 $P_k\asymp k+1$。结果把有号的平均割线下界压到一个方形和无限凸角的读数，亦给一个含非负项的判据。全时间的[端点选择](endpoint.md)和本页的前缀选择量词不同。

## 选择前缀

设 $\ell=\log2$。从任一满足 $P_{k_i}\le C k_i$、$k_i\to\infty$ 的前缀列出发，允许取子列。取末端 $T_i=k_i\ell-o(k_i)$，$T_i\le k_i\ell$，对任一局部可积读数 $g$ 写
$$
            \langle g\rangle_i=\frac1{T_i}\int_0^{T_i}g(t)\,dt .
$$
采用[角度变分](polygon.md#结论)的 $f_n,C,A_b$，$n=2,4,8,\ldots$，以及[真空熵的直臂](../modular/sweep.md#直臂) $Y$、[实际割线](../modular/secant.md#割线) $F_v$、条带缺额 $X$。可以同时取得以下极限，其中 $v$ 先只取 $2^{-l}$，$l=0,1,\ldots$。
$$
 \begin{aligned}
   x&=\lim_i\langle X\rangle_i,\qquad y=\lim_i\langle Y\rangle_i,
       &f(v)&=\lim_i\langle F_v\rangle_i,\qquad f(0+)=\lim_{v\downarrow0}f(v),\\
   c_*&=\lim_i C(T_i)/T_i,\qquad
       &a(b)&=\lim_i A_b(T_i)/T_i\quad(0\le b\le\pi/2),\\
   \mu_i(d\theta)&=\left\langle J_\infty(e^t,\theta)\right\rangle_i\,d\theta,
       &\mu_i&\rightharpoonup\mu\quad\text{于 }[0,\pi/2].
 \end{aligned}
$$
$a$ 非负、凸、Lipschitz 且 $a(0)=0$。记 $j_0=\mu(\{0\})$，$\alpha=a'_+(0)$。有
$$
 \boxed{\quad
  \underbrace{\frac{c_*}{\pi}-2\alpha}_{\text{方形及近展开角}}
   =\lim_{n\to\infty}\lim_i\frac{f_n(T_i)}{d_n T_i}
   = f(0+)-x
   = y-x-j_0
   \ \le\ 0 .
 \quad}                                                            \tag{2}
$$
这里 $j_0$ 是在先送格距时集中到零角的质量。$\alpha$ 的含义不同，先对 $lK(\pi-b,l)$ 积到前缀末半径并除以 $T_i$，再在 $b$ 上取右侧平均。

为说明选取，令 $Z$ 包含[有限时间选取](../modular/selection.md#前缀和尺度)需要的所有项及[有限窗口比较](../secant/round.md#一只时间窗)的补项。再加一个任取非负紧支时间试验、紧标签概率在[固定开角正部](../modular/top.md#全部较小的开角)所需的上盖。可使
$$
 \begin{gathered}
 [D_*(e^{T_i})]_+=o(T_i),\qquad
 \int_0^{T_i}\frac{Z(s)}{(1+T_i-s)^2}\,ds=o(T_i),\\
 r_n(T_i)=o(T_i),\qquad
 \int_{T_i-d}^{T_i+d} (Z(s)+|f_n'(s)|)\,ds=o(T_i)
                     \quad(n,d\ \text{固定}).                      \tag{3}
 \end{gathered}
$$
确实这些非负费用（$r_n$ 取绝对值）各自在所有可用中心上的积分至多为 $C_{n,d}P_{k_i}$，用[圆盘上界](../modular/sweep.md#圆盘)、[角度变分 (2)](polygon.md#结论)及 Fubini。末端只须在 $[k_i\ell-2\sqrt{k_i},k_i\ell-\sqrt{k_i}]$ 内选，先用有限多项再对角即可。对任一固定 $d$，所用时间窗最终都在完整前缀内。下端的 $(1+s)^{-2}$ 加权积分为 $o(T_i)$，先截有限一段再用 $\int_0^{T_i}Z=O(T_i)$。

$x,y,\mu_i([0,\pi/2])$ 的有界性是[圆盘和直臂](../modular/sweep.md)的前缀界，$F_v\le Y$ 且缩短时不减。由 $D_*'(r)=\pi(Y-X)(\log r)/r$ 和 (3)，$y-x\le0$。$A_b(T_i)/T_i$ 的共同 Lipschitz 界见[角度变分 (1)](polygon.md#结论)。$f_2(T_i)=O(P_{k_i})$ 由[平均矩形](../modular/mean.md#换成平均矩形)对方形的余项及固定倍率的割线界。紧性和对角选取后即得所列极限。必要时还对单肩的可数个固定读数取列。

## 两个方向的比较

令 $p_n=f_n/d_n$。由[角度变分 (2)](polygon.md#结论)，
$$
     \lim_i p_n(T_i)/T_i=(c_*-2n a(\pi/n))/d_n=:\lambda_n .
$$
因 $d_n\to\pi$，(2) 的第一步成立。

一方面，[同高延伸 (4)](../secant/extension.md#不带圆角时的全导数)在 $[0,T_i]$ 上给出
$$
 f(v)-x\ \ge
    \limsup_i\langle\mathcal C_{n,v,1}\rangle_i
       +\frac{\lambda_n}{1+v/(2\tan(\pi/(2n)))}-C v n^3 .
                                                                    \tag{4}
$$
$\mathcal C_{n,v,1}$ 为该处同高嵌套的两个非负条件互信息之和除以 $v$。对每个 $n$ 固定后只取足够小的 $v$。全导数末端的有界位移用 (3)，底端除以 $T_i$ 后消失。半圆盘费用按同一原格估计积分。送 $v\downarrow0$，得 $f(0+)-x\ge\lambda_n$。

另一方面，令 $q=e^{T_i}$，沿[圆角多边形径向导数 (2)](../secant/round.md#固定边数的圆角)从 $r=0$ 积至 $r=q$，有
$$
 \begin{aligned}
   p_n(T_i)&=\int_{-\infty}^{T_i}\big[Y(t)-X(t)-K_n(q,t)\big]\,dt,\\
   0\le K_n(q,t)&\le\int_0^{\phi_n} J_\infty(e^t,\theta)\,d\theta
                                +2U_{4\phi_n}(t),\qquad \phi_n=\pi/(2n).
 \end{aligned}                                                     \tag{5}
$$
这里 $K_n$ 是[径向导数](../action/polygon.md#径向导数的共同主项)中非负的角区项除以 $d_n$，与无限角函数 $K$ 区分。$U_{4\phi_n}$ 是[单肩误差](../modular/solo.md#误差)。式中上界只在 $n$ 充分大时用。积分恒等式用 $D_*(q)=\pi\int_{-\infty}^{\log q}(Y-X)$ 及圆角趋于零时的面积对称差连续性。负时间 $Y,U$ 由单点界按 $O(e^{2t})$ 支配，$X=O(e^t)$，该段除以 $T_i$ 后消失。故由闭集上极限，
$$
       \lambda_n\ \ge
       y-x-\mu([0,\phi_n])-2\lim_i\langle U_{4\phi_n}\rangle_i .
$$
沿二进 $n$ 最后一项可和，先对有限和使用[全部角带的预算](../modular/solo.md#误差)再令项数趋无穷。于是 $\lim_n\lambda_n\ge y-x-j_0$。

最后对每个 $v$ 取硬角权 $\mathbf1_{\theta>v^4}$，由[割线 (1)、(2)](../modular/secant.md#割线)有
$$
       f(v)\le\mu([v^4,\pi/2])+C v^{2(1-\sigma)/(3-\sigma)} .
$$
这给 $f(0+)\le y-j_0$，结合前两段即得 (2)。特别地，无须预设无原子，也没有对一个固定的格距令 $v$ 先趋零。另由 (4) 得
$$
        \lim_{n\to\infty}\limsup_{v\downarrow0}\limsup_i
                  \langle\mathcal C_{n,v,1}\rangle_i=0.
$$

## 非负的缺口

在上述同一列，所需有号平均下界 $f(0+)\ge x$ 等价于
$$
              c_*\ge 2\pi\alpha .                                  \tag{6}
$$
由 (2) 同时强制 $j_0=0$、$y=x$ 和 $D_*(e^{T_i})/T_i\to0$。由[方环闭口 (4)–(6)](../secant/ring.md#方环只剩闭口)，在 (3) 中同时压低该处的局部费用后，$c_*=-\lim_i N(2e^{T_i})/(2T_i)\le0$。故 (6) 恰要求方环闭口信息没有一次增长，且[一端靠近顶点的接触](corner.md#不同距离的代价)消失。

[阶梯转矩 (7)](torque.md#在已选前缀上的后果)进一步给出 $\alpha=0$，没有使用 (6)。因此在同一条件下，(6) 只剩 $c_*=0$，即 $N(2e^{T_i})=o(T_i)$。即使不假设 (6)，短臂的正平均损失也满足 $\lim_{v\downarrow0}\lim_i\langle Y-F_v\rangle_i=0$，因为 $j_0=0$。

再取[局部压强和开角](transport.md#读数)中的任一固定 $\varphi,\chi$，令
$$
                 \mathfrak d=2\alpha-c_*/\pi=x-f(0+)\ge0 .
$$
则
$$
 \boxed{\quad
   \limsup_{\epsilon\downarrow0}\limsup_i
    \big\langle c A(t,\epsilon)+\tfrac{\pi}2 W(t,\epsilon)
                              +p Z(t,\epsilon)\big\rangle_i
                  \le \pi\mathfrak d .
 \quad}                                                            \tag{7}
$$
这里 $c$ 为角输运的允许速度，$Z(t,\epsilon)$ 为保留的角权读数，区别于 (3) 的单变量费用。证明只用[同一张表的斜率](transport.md#同一张表的斜率)在用局部包络以前的比较。固定 $\epsilon$、$v$，在 $[0,T_i]$ 上积分 $\partial_t M-cA$。修正项的两次导数和原先的 $p\epsilon^{1/8}$ 代价总和不超过 $C\epsilon^{1/8}P_{k_i}$，删角损失由[全前缀割线 (2)](../modular/secant.md#割线)至多付 $C(\epsilon/v^2)^{(1-\sigma)/(3-\sigma)} P_{k_i}$。时间、标签只作有界平移，负时间的固定段可直接计入常数。上端 $[M(T_i,\epsilon)]_+$ 用 (3) 中固定大角的正部上盖，底端固定。由 (3) 还可把两标签的 $G_v$ 平均换为 $2(f(v)-x)$。先送 $i$，再送 $\epsilon$，最后送 $v$，得到 (7)。本页没有假设全轴包络有限。

即使 (6) 成立，$\langle F_v-X\rangle_i$ 的有号趋零也不自动控制其负部。由此得到的是 (7) 中的作功、角导数和角权项的消失。要选出局部平衡的磁场，仍须排除窗口中的有号抵消，见[短窗的选择](window.md)。

## 当前缀均值发散时

本节保留不使用[全尺度压强证明](../cofinal/bound.md)时的较弱假设。由该证明，当前 XY 的压强前缀均值有界。

若只有
$$
                \liminf_{k\to\infty}\frac{\log P_k}{k}=0,           \tag{8}
$$
仍可在一批末端把几何缺额精确分解，改成除以同一份压力费用。已有次一次幂上界还不能保证 (8)。以下不再假定 (1)。

具体地，对每个 $i$ 可取 $k_i>i^2$ 趋于无穷，使 $P_{k_i}\le2P_{k_i-i}$。否则对某个固定的 $i$，在整个尾部迭代 $P_k>2P_{k-i}$ 就与 (8) 矛盾。令 $B_i=P_{k_i}$，在
$$
       (k_i-i)\ell\le T_i\le (k_i-i/2)\ell
$$
取末端。此时 $P_{\lfloor T_i/\ell\rfloor}$ 与 $B_i$ 可比，不用更远处的巨大费用把整个前缀归一到零。式 (3) 中的各项和[方环局部费用](../secant/ring.md#方环只剩闭口)都能选为 $o(B_i)$，先用给定有限项的积分上界 $O(B_i)$，再按区间长度趋无穷取对角列。对[双肩作功](work.md#前缀上的三项分解)也能加进每个固定角和标签范围的要求。允许先选子列。

在本页上文的全部极限中，保留积分的末端 $T_i$ 及半径 $e^{T_i}$，仅将除数 $T_i$ 换成 $B_i$。则 (2)、(4)、(7)、[闭口公式 (6)](../secant/ring.md#有号的完整前缀)、[不平衡端点 (3)](corner.md#不同距离的代价)、[两半径分解 (3)](work.md#前缀上的三项分解)、[阶梯消角 (7)](torque.md#在已选前缀上的后果)都成立。事实上每项可用误差只要求归一后末端趋零，所有删角费只用 $P_{k_i}/B_i=1$，其余变上端、取极限和非负性论证不变。这里得到的是按压强计的质量分解，不能用它代替[按普通时间选取磁场](window.md)。

特别地，若 $B_i/T_i\to\infty$，只要有一个固定 $v_0>0$ 使[紧支试验](transport.md#读数) $G_{v_0}$ 在某个尾部有常数下界，就有
$$
            f(v)=x=y\qquad(0<v\le v_0),
            \qquad n_*=\alpha=p_*=j_0=0                           \tag{9}
$$
（$f$ 先在二进值上读，余下可按单调性，$v_0$ 自身亦可加入取列）。确实 $G_{v_0}$ 的负部积分至多为 $O(T_i)=o(B_i)$，去掉紧支试验只损失末端的固定长度窗，因而 $f(v_0)\ge x$。用 $F_{v_0}\le F_v\le Y$、$y\le x$ 及上述各式即可。若 (9) 中任一项失败，实际 $G_{v_0}$ 必在一列时刻趋于负无穷。
