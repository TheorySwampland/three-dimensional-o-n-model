# 轴向磁化与整份无向直线记录

考虑三维最近邻 XY 模型，取 $Q_n$ 内全对齐边界 $e_1$，记自旋律为 $\Lambda_n$，根为原点，$m_n=\Lambda_n(X_0)>0$。假定 $m_n\to0$。在这页 $m_n$ 只指半径 $n$ 的盒。

令
$$
       v_\theta=(\cos\theta,\sin\theta),\qquad
       w_\theta=(\sin\theta,-\cos\theta),\qquad
       t_j^\theta=(v_\theta\cdot s_j)^2,\qquad
       \mathcal P=\sigma(s_js_j^{\mathsf T}:j\in Q_n).
$$
$\mathcal P$ 记录每个格点的无向直线。等价地，可记录 $t^0$ 和 $t^{\pi/4}$，因为后者减 $1/2$ 就是 $X_jY_j$。写
$$
      a_\theta=\Lambda_n(v_\theta\cdot s_0\mid t^\theta),\qquad
      b_\theta=\Lambda_n(w_\theta\cdot s_0\mid t^\theta),\qquad
      p=\Lambda_n(s_0\mid\mathcal P),\qquad D_n=\Lambda_n(|p|^2).
$$
对 $0\le\theta\le\pi/2$，两份外部投影分别为 $\cos\theta,\sin\theta$，所以 $a_\theta,b_\theta$ 均非负。

下面证明一个必要条件。若沿给定子列有 $\Lambda_n(a_0^2)\ge c\,m_n$，$c>0$ 固定，则沿此子列
$$
           \boxed{\qquad \frac{D_n}{m_n}\longrightarrow\infty .\qquad}  \tag{1}
$$
这里比较的是两种记录下的**二阶矩**，没有要求无向直线条件下的后验沿 $e_1$ 非负。

## 各轴的二阶矩

固定振幅平方取值 $t$，记 $r_j=\sqrt{t_j}$，$u_j=\sqrt{1-t_j}$。在 $\theta$ 轴基中，给定 $t^\theta=t$ 后，两色分别是耦合为 $\beta r_jr_k$ 和 $\beta u_ju_k$ 的独立 Ising 模型。外邻的两色振幅分别为 $\cos\theta,\sin\theta$，符号均正。由 Ising Griffiths 不等式，$a_\theta(t)$ 随 $t$ 递增，随 $\theta$ 递减。再记 $\lambda_\theta$ 为 $t^\theta$ 的边缘分布。若 $0\le\theta\le\phi\le\pi/2$，则
$$
                         \lambda_\theta\succeq\lambda_\phi.
$$
事实上两色配分函数的乘积满足[振幅格条件](../../ising-ii/prism/quadrant.md#同一盒两种符号)。从 $\phi$ 改成 $\theta$ 时，第一色外振幅增大，新增配分比随 $r$ 递增，第二色外振幅减小，对应配分比随 $u$ 递减。两项都随 $t$ 递增，用正关联即可。配分比的单调性也可直接对外振幅微分对数配分函数，所得是边界点非负加权的第一色或第二色振幅乘符号磁化。

将两份 $t$ 作有序耦合，则 $1\ge a_\theta\ge a_\phi\ge0$，且两者的均值分别为 $m_n\cos\theta,m_n\cos\phi$。由 $x^2-y^2\le 2(x-y)$ 得
$$
         0\le\Lambda_n(a_\theta^2)-\Lambda_n(a_\phi^2)
                       \le 2m_n(\cos\theta-\cos\phi).                  \tag{2}
$$
注意这个耦合只用来比较矩。固定同一份自旋同时读取两根轴时，未断言这样的逐点序。

取充分小的 $\theta_*>0$，则 (1) 假设下，所有 $0\le\theta\le\theta_*$ 都满足 $\Lambda_n(a_\theta^2)\ge c\,m_n/2$。取 $\delta=c/4$，置 $E_{\theta,n}=\{a_\theta\ge\delta\}$，有
$$
       \Lambda_n(a_\theta^2\mathbf1_{E_{\theta,n}})
                    \ge c\,m_n/4,\qquad
       \Lambda_n(E_{\theta,n})\le m_n/\delta .                        \tag{3}
$$

## 单个强磁化事件的尾限制

对任意整格自旋场，令 $A_\phi$ 表示耦合 $\beta\sqrt{t_j^\phi t_k^\phi}$ 的冻结 Ising 规格有多个 Gibbs 态。它可由最大态在某点磁化为正来读取，是 Borel 事件，周期为 $\pi$。这是个尾事件，因为改变有限多个坐标时，指数重加权在新旧规格的所有 Gibbs 态间给出双射。即使有限个耦合变成零也适用这一论证。

在同一份自旋上，令
$$
    \Gamma_{\theta,n}=m_n^{-1}\mathbf1_{E_{\theta,n}}\Lambda_n .
$$
补上外部固定自旋。每一个弱极限 $\Gamma_\theta$ 都满足
$$
 \boxed{\quad A_\theta,\quad A_{\theta+\pi/2}^c,\quad
          \mathbf1_{A_\phi}=\mathbf1_{A_{2\theta-\phi}}
                             \quad(\phi\in\pi\mathbb Q)
                 \quad\Gamma_\theta\text{ 几乎处处} .\quad}            \tag{4}
$$
下文只对 $\theta\in\pi\mathbb Q$ 使用此式。

事实上，固定 $R$，第一色在 $Q_R$ 取外振幅一、外符号全正的根磁化乘 $r_0$，是连续柱函数，在 $n>R$ 时支配 $a_\theta$。这是给定盒外符号后按场单调性比较所得。故在极限中所有这些柱函数都至少为 $\delta$，令 $R\to\infty$ 就得到 $A_\theta$。

对第二色，由
$$
          d\Gamma_{\theta,n}\le(\delta m_n)^{-1}a_\theta\,d\Lambda_n
$$
及振幅正关联，每个非负递减振幅柱函数 $F$ 都满足
$$
        \Gamma_{\theta,n}(F(t^\theta))
                   \le\delta^{-1}\cos\theta\,\Lambda_n(F(t^\theta)).
$$
右端未加权自旋局部趋于[参考态](../../continuity/order.md)。对第二色任一点的有限盒最大磁化用上式，先送 $n$ 到无穷，再增大有限盒。由[参考态的条件唯一性](../../ising-ii/quartet.md#一维块也可只取绝对值)，极限中第二色几乎处处唯一。

为证最后一项，将 $t^\theta$ 及两组符号 $\sigma,\tau$ 一并保留取极限，使用
$$
         s_j=r_j\sigma_j v_\theta+u_j\tau_j w_\theta .
$$
由于额外权只读 $t^\theta$，给定 $t^\theta,\sigma$ 后，$\tau$ 的每一个固定窗的条件更新都是第二色 Ising 更新。有限窗更新连续，故该结论传入弱极限。于是 $\tau$ 的条件律是唯一态，尾平凡且共同反号不变。给定 $t^\theta,\sigma$ 后，$A_\phi$ 成为 $\tau$ 的尾事件，其指示函数在几乎每份 $\tau$ 及其反号像上相等。而反号正是所有自旋关于 $v_\theta$ 轴反射，故 $A_\phi$ 变成 $A_{2\theta-\phi}$。对可数角度合并得到 (4)。

## 两个反射的限制

取可数角集 $\Theta=\{\pi/2^j:j\ge3,\ \pi/2^j\le\theta_*\}$。任意两个不同的 $\theta,\phi\in\Theta$，(4) 中相应的自旋事件互斥。否则，对同一份自旋，所有有理倍角读数 $\mathbf1_{A_\alpha}$ 同时在关于 $\theta$ 和 $\phi$ 的反射下不变，故也在平移 $2(\theta-\phi)$ 下不变。写 $\theta-\phi=k\pi/2^l$，其中 $k$ 奇，$l\ge3$。平移 $2^{l-2}$ 次就得到 $k\pi/2$，所以 $\mathbf1_{A_\theta}=\mathbf1_{A_{\theta+\pi/2}}$，矛盾。

因此对任意两个这样的角有
$$
          \Lambda_n(E_{\theta,n}\cap E_{\phi,n})=o(m_n).             \tag{5}
$$
若不成立，可以选取子列使交事件上的自旋测度除以 $m_n$ 有非零弱极限。同时令两份 $\Gamma_{\theta,n},\Gamma_{\phi,n}$ 收敛即可。交的极限受两者的极限支配，与 (4) 的互斥矛盾。

## 后验二阶矩

因为 $t^\theta$ 的信息包含在 $\mathcal P$ 中，塔式法则和条件 Jensen 给
$$
      \Lambda_n(|p|^2\mathbf1_{E_{\theta,n}})
                 \ge \Lambda_n(a_\theta^2\mathbf1_{E_{\theta,n}})
                 \ge c\,m_n/4 .
$$
任取 $\Theta$ 中 $k$ 个不同角，将这些下界相加，再减去所有两两交上的积分。由 $|p|\le1$ 和 (5)，得到
$\liminf_n D_n/m_n\ge kc/4$。$k$ 任意，故 (1) 成立。

实际上每一固定 $\theta\in\Theta$ 满足
$$
 \begin{aligned}
      \Lambda_n(|p|\mathbf1_{E_{\theta,n}})
             &\ge \delta\Lambda_n(E_{\theta,n}),\\
      \Lambda_n(\{|p|\ge\delta/2\}\cap E_{\theta,n})
             &\ge \tfrac{\delta}{2}\Lambda_n(E_{\theta,n})
              \ge c\delta\,m_n/8 .
 \end{aligned}
$$
由同样的并集下界可见
$$
           \boxed{\qquad
              \Lambda_n(|p|\ge c/8)/m_n\longrightarrow\infty .
                  \qquad}                                          \tag{6}
$$
因此为排除假设，证明每个固定正阈值下的尾概率为 $O(m_n)$ 已足够。用任意固定正阶矩给出相同上界也足够。

给定无向直线后，可任取可测单位代表 $d_j$，外部取 $d_j=e_1$。写 $s_j=d_j\xi_j$，则后验正是符号 $\xi$ 的 Ising 模型，耦合为 $\beta d_j\cdot d_k$，外符号固定为正。于是 $|p|=|\langle\xi_0\rangle|$。这些耦合可变号，不能直接使用逐边铁磁单调性。本文没有给出 (6) 所需的相反上界。

结论的假设是同一个有限盒内的实际后验 $a_0$ 的二阶矩。只知道振幅加权极限上 $A_0$ 有正概率时，第一色的极限符号核未必已知是该振幅的最大态，仍需说明如何得到这个二阶矩下界。
