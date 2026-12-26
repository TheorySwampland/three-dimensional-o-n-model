# 连续后验与半格点采样的导数比较

**有限维化归，待复核。** 沿用[周期高斯桥](bridge.md)的欧氏坐标、格 $\Lambda$ 和向量 $u,b$。把[整流格的切平面号 (6)](theta.md#缺的格不等式)改写为同一个后验函数在两种取样下的二阶比较，也给出先验与观测精度的比较形式。此处只作等价变换，不声称这些比较已经成立。

## 完全相同的后验

记
$$
   f(x)=\sum_{\ell\in\Lambda}e^{-|x+\ell|^2},\qquad
   \pi_x(X)=f(x)^{-1} e^{-|X|^2},\qquad X\in x+\Lambda .
$$
设 $D$ 是 $\Lambda$ 上权 $e^{-|D|^2/2}$ 的随机向量，$G=(\tfrac12\Lambda)/\Lambda$。在连续环面或有限群 $G$ 上分别按 $f^2$ 取概率密度，记两种期望为 $E_{\rm c}, E_{\rm d}$。对每个 $x$，置
$$
          m_u(x)= E_{\pi_x}e^{\mathrm i u\cdot X},\qquad
          B_{u,b}(x)=
                 \operatorname{Cov}_{\pi_x}(b\cdot X,e^{\mathrm i u\cdot X}).
$$

有
$$
 \begin{aligned}
       E_{\rm c}|m_u|^2=E_{\rm d}|m_u|^2
           &= E\cos(u\cdot D),\\
                4 E_{\rm d}|B_{u,b}|^2
           &=-\operatorname{Cov}((b\cdot D)^2,\cos(u\cdot D)).
 \end{aligned}                                                     \tag{1}
$$
所以要证的切平面号恰为
$$
        \boxed{\qquad E_{\rm c}|B_{u,b}|^2
                            \le E_{\rm d}|B_{u,b}|^2 .\qquad}       \tag{2}
$$
右侧没有随机外部场，只有 $2^{\dim\Lambda}$ 处的周期高斯取值。

给 $x$ 后取 $X,Y$ 两份独立的 $\pi_x$。连续情形中 $X-Y$ 的律是 $D$，见[奇偶表 (2)](bridge.md#一个有限奇偶表)。离散情形中，$X-Y$ 与 $X+Y$ 独立且都服从 $D$。确实这两个量遍历 $\Lambda^2$，半和半差唯一确定 $X,Y$，其共同半格类正是 $x$，权中 $f(x)^2$ 恰好消去分母。得到首式。对离散后验，$E_{\pi_x}X=0$，故
$$
   4 E_{\rm d}|B_{u,b}|^2
      = E_{\rm d}\!\left[
       \big((b\cdot(X+Y))^2-(b\cdot(X-Y))^2\big)
                              \cos(u\cdot(X-Y))\right] .
$$
此式右侧包含两份条件取样。用独立性得到 (1) 第二式，最后由[协方差平方 (3)](bridge.md#一个有限奇偶表)得到 (2)。

## 匹配的高斯观测

令 $P,Q$ 为正定对称矩阵，$D_P$ 在 $\Lambda$ 上按 $\exp(-d^\mathsf T P d/2)$ 取样，$Z$ 为独立标准高斯。记
$$
       Y_Q=Q^{1/2}D_P+Z,\qquad
       A(P,Q)=E\left|E[e^{\mathrm i u\cdot D_P}\mid Y_Q]\right|^2 .
$$
此时
$$
             A(P,P)=E\cos(u\cdot D_P).                              \tag{3}
$$
事实上先取 $P=I$。观测 $y$ 下的 $D_I$ 权正比于 $e^{-|D_I-y/2|^2}$，故 $X=D_I-y/2$ 服从 $\pi_x$，$x=-y/2\bmod\Lambda$。$y$ 的密度正比于 $e^{-|y|^2/4}f(-y/2)$，卷到 $x$ 后正是 $f(x)^2$ 的概率单位。相位增量不影响模，故用 (1)。一般 $P$ 将格换成 $P^{1/2}\Lambda$，向量换成 $P^{-1/2}u$ 即得。

以 $\partial^{(i)}_{bb^\mathsf T}$ 表第 $i$ 个矩阵的秩一方向导数。有
$$
                 \partial^{(2)}_{bb^\mathsf T} A(I,I)
                           = E_{\rm c}|B_{u,b}|^2 .                  \tag{4}
$$
给定原观测，另加一枚独立噪声的实观测 $z=\sqrt t\,b\cdot D_I+Z'$，$Z'$ 标准正态。两次观测的总精度就是 $I+tbb^\mathsf T$，由高斯似然展开可见。以下给出二次展开的取极限。给定原观测，把 $V=b\cdot D_I$ 减去其条件均值，$W=e^{\mathrm i u\cdot D_I}$，用 $E_*$ 记此条件下的平均。$z$ 同时减掉相应平移。新后验均值相对旧后验均值的均方增量为
$$
      \int \frac{\left|E_*[(W-E_*W)
                          e^{\sqrt t z V-t V^2/2}]\right|^2}
                      {E_* e^{\sqrt t z V-t V^2/2}}\,d\gamma(z),
$$
$\gamma$ 是标准正态分布。给定原观测后，中心化 $V$ 有一致的小正量平方指数矩，因为它只是 $\pi_x$ 上的中心化线性读数，$x$ 可限于有界基本域。由 Jensen 分母一致离开零。将分子中指数减一再除以 $\sqrt t$，绝对值被 $C(1+|z|) e^{C t z^2}$ 上盖，常数可依赖固定格和方向。故原均方增量除以 $t$ 后趋于 $|\operatorname{Cov}_*(W,V)|^2$，可继续对原观测平均。这就证明 (4)。

匹配点处 (3) 的共同方向导数是 $-\tfrac12\operatorname{Cov}((b\cdot D)^2,\cos(u\cdot D))$，即 $2E_{\rm d}|B_{u,b}|^2$。这类导数在正定矩阵附近连续，亦可直接将上面的后验写成有界基本域上的平移高斯和，在紧的正定参数集上所有所需导数有一致高斯尾。合并 (3)、(4)，(2) 又等价于
$$
       \boxed{\quad
           \partial^{(1)}_{bb^\mathsf T} A(I,I)
                    \ge \partial^{(2)}_{bb^\mathsf T} A(I,I).
         \quad}                                                     \tag{5}
$$
也就是在总精度保持不变的匹配点上，把精度从观测移向先验时，这一预测量的一阶增量非负。普通的增加观测只给 (4) 非负，尚不控制两种导数的次序。
