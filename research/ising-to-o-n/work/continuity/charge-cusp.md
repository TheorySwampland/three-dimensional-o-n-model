# 两个平面取相同化学势处的压强尖点

三维最近邻零场球面铁磁，固定有限整数 $N\ge4$、$\beta>0$。横截面为边长 $L\ge4$ 的周期正方形，$A=L^2$。沿用[纵边中点转移](charge-wave.md#一在纵边中间作用) $K$、两个正交平面荷 $Q_1,Q_2$。置 $Q=Q_1+Q_2,\ D=Q_1-Q_2$，时间周期 $a\ge3$ 为整数。定义
$$
 p_{L,a}(\mu,t)=\frac1{aA}\log\operatorname{Tr}
                     (K^a e^{a\mu Q+a tD}),\qquad
 p_a(\mu,t)=\lim_{L\to\infty}p_{L,a}(\mu,t) .
$$
两平面的化学势是 $\mu+t,\mu-t$，取 $\mu\ge0$。写 $g$ 为单平面[体化学势增压](density-energy.md)，$\tau$ 为零场[轴向质量](charge-mass.md)。以下为研究证明，待复核。

## 结论

对固定 $\mu>\tau$ 有
$$
 \boxed{\quad
  \begin{aligned}
   \lim_{a\to\infty}\lim_{t\downarrow0}
      \frac{p_a(\mu,t)-p_a(\mu,0)}t &=0 ,\\
   \lim_{t\downarrow0}\lim_{a\to\infty}
      \frac{p_a(\mu,t)-p_a(\mu,0)}t &=g'_+(\mu)>0 .
  \end{aligned}
 \quad}                                                             \tag{1}
$$
在 $\beta_{\rm ord}$ 和 $\beta_*$ 可取任意固定 $\mu>0$。第一行的内极限对每个 $a$ 和每个 $\mu\ge0$ 都为零，且为双侧导数。

还有两个同时取极限的结论。记
$$
            S_{L,a}(\mu,t)
            =\frac{p_{L,a}(\mu,t)-p_{L,a}(\mu,0)}{t},\qquad t>0 .
$$
令 $L,a\to\infty,\ t\to0^+$，不改变 $\mu$。

* 若 $a=o(\log L)$ 且 $a=o(\log(1/t))$，则 $S_{L,a}(\mu,t)\to0$。若已先送 $L\to\infty$，只需第二个条件。
* 若 $\mu>\tau$，且 $at\to s\in(0,\infty]$，则
$$
       \boxed{\quad
      g'_-(\mu)\,\frac{\log\cosh s}{s}
          \ \le\ \liminf S_{L,a}(\mu,t)
          \ \le\ \limsup S_{L,a}(\mu,t)
          \ \le\ g'_+(\mu).
       \quad}                                                       \tag{2}
$$
无穷时左侧的比值取一。此处允许 $a$ 与 $L$ 任意相对速度。固定 $\mu$ 可微且 $at\to\infty$ 时得到精确斜率。未把两个区间之间的过渡位置确定下来。

最后，等化学势时的有限体积二阶导数满足
$$
          \partial_t^2 p_{L,a}(\mu,0)
                       \ge a\,\partial_\mu p_{L,a}(\mu,0).            \tag{3}
$$
故在 $\mu>\tau$ 及任意 $L,a\to\infty$ 下，左侧除以 $a$ 的下极限至少为 $g'_-(\mu)>0$。这里不将二阶求导与横截面极限交换。

## 一　两个热力学极限

在 $K$ 中可把 $C$ 换为 $C e^{\mu Q+tD}$，该乘积仍是单点正算子的张量积。每个单点荷绝对值之和不超过球谐次数，由[球谐次数尾](charge-thermal.md#二定荷首态读数)，迹在实参数紧集上一致有界。层内作用 $W$ 与两种全层荷对易。因此
$$
        K_{\mu,t}=K e^{\mu Q+tD}
           =(C e^{\mu Q+tD})^{1/2}e^W(C e^{\mu Q+tD})^{1/2}.
$$
切掉 $b$ 条横边，对应转移在二次型序下互差至多 $e^{\pm\beta b}$ 倍。由极小极大原理逐个比较本征值，再取 $a$ 次幂求和，故 $p_{L,a}$ 改变至多 $\beta b/A$。断开的图取张量积。按[横向平铺](density-energy.md#一扇区和横截面的拼接)即得所述 $p_a$ 及 $O_\beta(1/L)$ 的误差。

另一方面
$$
       0\le p_{L,a}(\mu,t)-\frac1A\log\|K_{\mu,t}\|
       \le \frac1{aA}\log
                           \frac{\operatorname{Tr}K_{\mu,t}}{\|K_{\mu,t}\|}
       \le C/a .
$$
最后一步在参数紧集一致，分母用常数函数试验、$W\ge-2\beta A$，分子用单点迹。由[荷合并 (2)](charge-sum.md#定理)，任意 $L,a\to\infty$ 时
$$
           p_{L,a}(\mu,t)\longrightarrow p_0+g(\mu+|t|) ,           \tag{4}
$$
$p_0$ 是原三维体压强，收敛在参数紧集一致。这里及后文采用原始绝对压强，$p_{L,a}$ 关于 $(\mu,t)$ 联合凸，关于 $t$ 偶。由[质量公式 (1)](charge-mass.md#定理)和凸性，$\mu>\tau$ 时 $g'_-(\mu)\ge g(\mu)/\mu>0$。这给 (1) 第二行。

## 二　用单圈比较两个方向的偏移

在[时间绕数展开](charge-cycle.md#一时间切面的计数空间)中，先保留无标签圈。一条绝对绕数 $w\in\mathbb Z_{\ge0}$ 的圈，求和所有标签的权为
$$
            N-4+4\cosh(a\mu w)\cosh(atw).
$$
对 $\mu\ge0$，令 $b_a(t)=a^{-1}\log\cosh(at)$。有
$$
       \boxed{\quad
          p_{L,a}(\mu+b_a(t),0)\le p_{L,a}(\mu,t)
                                 \le p_{L,a}(\mu+|t|,0).
               \quad}                                               \tag{5}
$$
确实 $\cosh(atw)\ge\cosh(at)^w$，而 $\cosh(x+y)\le e^y\cosh x$ 对 $x,y\ge0$ 成立，给出左侧比较。右侧直接用 $\cosh(x+y)\ge\cosh x\cosh y$。所有展开系数非负，可逐圈相乘再求和。两次求导左侧接触式即得 (3)，因为 $b_a''(0)=a$。等价地，用等化学势的圈律有
$$
 \partial_t^2 p_{L,a}(\mu,0)
      =\frac{a}{A}\operatorname{Var}(D)
      =\frac{a}{A}\mathbb E\sum_{\ell\ \mathrm{活动}}w_\ell^2 .
$$
第二个等号用给定活动圈和方向后独立公平的两种平面。

对左侧增量用 $p_{L,a}(\cdot,0)$ 在 $\mu$ 的左割线作下界，右侧增量用右割线作上界。分别以固定小步长取 (4)，再送步长趋零，用 $b_a(t)/t\to(\log\cosh s)/s$ 即得 (2)。同理得到 (3) 后的二阶导数下极限。

## 三　极小差值下的一阶上界

在 $t=0$ 的密度矩阵 $\rho=K_{\mu,0}^a/\operatorname{Tr}K_{\mu,0}^a$ 中，$D=2J_3$ 与 $2J_1$ 同律，因为等化学势保留全层 $\mathrm{SU}(2)$。对每个 $\epsilon>0$，
$$
        \Pr_\rho(|D|\ge\epsilon A)
                   \le C_\epsilon\exp[-c_\epsilon A e^{-C_\epsilon a}].
                                                                         \tag{6}
$$
这里常数可对 $\mu$ 的任一给定紧集统一选取。逐项核对[有限时间的估计 (4)、(6)、(7)](charge-thermal.md)，将 $C$ 换成 $Ce^{\mu Q}$。它仍与各点第一平面转动对易，局部扭转只改变层内的 $W$，同一 Schatten 范数证明适用，直接在全空间取迹。设 $Y=\sum_i N_i\log(1+N_i)$，用
$\rho\preceq K_{\mu,0}/\|K_{\mu,0}\|$，第一节的单点迹上界在乘入 $e^{bY}$ 后对充分小的 $b>0$ 仍有效，故
$$
                 \mathbb E_\rho e^{bY}\le e^{CA}.
$$
在此基础上截去高次球谐、按互相远离的点着色，再对所有颜色用 Hölder，即按所引 (7) 得到 (6)。

因 $|D|\le\sum_i N_i\le Y/\log2$，对充分小的固定 $u_0>0$ 有
$\mathbb E_\rho e^{u_0 |D|}\le e^{C' A}$。对 $0\le u\le u_0$ 内插，得
$\mathbb E_\rho e^{u |D|}\le e^{C' u A/u_0}$。在事件 $|D|\ge\epsilon A$ 上用 Cauchy 和 (6)，在补集上直接用 $e^{\epsilon u A}$。因此有
$$
   u_*=b_\epsilon e^{-C_\epsilon a}>0,\qquad
   \mathbb E_\rho e^{u_*D}\le e^{\epsilon u_* A}
                    +C_\epsilon'\exp[-c_\epsilon' A e^{-C_\epsilon a}],
$$
只须把 $b_\epsilon$ 取到足够小。按定义和凸性，对每个 $0<t\le u_*/a$ 同时有
$$
    0\le S_{L,a}(\mu,t)\le S_{L,a}(\mu,u_*/a)
         \le\epsilon+
             \frac{C_\epsilon'}{u_* A}
                       \exp[-c_\epsilon' A e^{-C_\epsilon a}].          \tag{7}
$$
固定 $a$ 先送 $L\to\infty$，再送 $t\downarrow0$ 和 $\epsilon\downarrow0$，得到 (1) 第一行的内极限。若 $a=o(\log L)$，固定 $\epsilon$ 时 $u_* A\to\infty$。而 $a=o(\log(1/t))$ 使 $at\le u_*$ 最终成立。故 (7) 也证明同时极限的小参数断言。

## 四　分别固定总荷时的读法

在 $Q=q\ge1$ 的热迹中，只对差值 $D$ 加权。记未加权的条件期望为 $\mathbb E_{a,q}$，$t$ 改为 $u/a$。则对全部实 $u$，
$$
      \mathbb E_{a,q} e^{uD}\ \ge\ (\cosh u)^q,\qquad
      \mathbb E_{a,q} D^2\ \ge\ q .                                  \tag{8}
$$
事实上给定活动圈和方向后的左侧是 $\prod_{\ell\ \mathrm{活动}}\cosh(u w_\ell)$，且 $\sum_{\rm 活动}|w_\ell|\ge q$。这也给出右式。直接在总荷空间对 (6) 用[原来的大偏差估计](charge-thermal.md#三横向总角动量的大偏差)，同样有 (7) 的上界，改用左端 $ (atA)^{-1}\log \mathbb E_{a,q}\exp(at D)$，只需 $1\le q\le A$。

固定 $L,q$ 先送 $a\to\infty$ 时，[绕数分拆](charge-cycle.md#四切面上的置换)或首空间权分解给出 $D$ 在 $-q,-q+2,\ldots,q$ 上均匀。二阶矩也趋于 $q(q+2)/3$，用次数指数矩或热迹中保留一步作支配即可。因此仅由 (8) 还看不到长时间下的二次量级。
