# 一串高度函数和每一层的新法向

**研究推导，待复核。** 本页为几何构造。取 $M\ge 8,\ s_i=M^{n-i}$，$0\le i\le n$。目标是在全路径的首次越过给定高度处保留下界，同时允许在每一层对独立于旧路径的法向扰动作积分。以下空间为 $\mathbb R^3$，长度未除以格距。

取充分小的 $\delta>0$。每层 $0\le i<n$ 做独立随机变换
$$
 \begin{aligned}
    \phi_i(x)&=x+\delta s_i V_i(x/s_i),\\
    V_i^k(t)&=\sum_{j=1}^3
         \left(A_{kj}^{(i)}\sin t_j+B_{kj}^{(i)}\cos t_j\right),
              \quad 1\le k\le3,\\
    F_{-1}(x)&=x_1,\qquad F_i(x)=F_{i-1}(\phi_i(x)).
 \end{aligned}                                                        \tag{1}
$$
所有系数在 $[-1,1]$ 独立均匀。$F_i$ 在本页是高度，不是二点函数。存在绝对常数 $C$，使
$$
 \begin{gathered}
       |F_i(x)-x_1|\le C\delta s_0,\quad
       (1-C\delta)^{i+1}\le|\nabla F_i(x)|\le(1+C\delta)^{i+1},\\
       \|D^2 F_i(x)\|\le C\delta\,|\nabla F_i(x)|/s_i .              \tag{2}
 \end{gathered}
$$
前两式用映射位移的和以及每个微分的奇异值。末式用链式法则，前一层二阶导数对系数 $\sup s_i\|D^2F_i\|/|\nabla F_i|$ 的贡献至多为旧系数乘 $(1+C\delta)^2/(M(1-C\delta))$，新项至多 $C\delta$。因而在任一固定倍数 $L s_i$ 的窗口内，梯度长度之比至多 $e^{C L\delta}$，单位法向的变化至多 $C L\delta$。此外尾变换 $\phi_{i+1}\circ\cdots\circ\phi_{n-1}$ 的位移处处至多 $C\delta s_{i+1}$，所以
$$
          |F_{n-1}(x)-F_i(x)|
                         \le C\delta s_{i+1}|\nabla F_i(x)| .        \tag{3}
$$
本构造的次序是先以最新的变换移动实空间坐标。这保证即使 $n$ 很大，法向的相对变化仍由 (2) 控制。

## 新一层不需要同点以外的独立性

给定此前的全部变换，固定一个位置 $x$。则
$$
                    n_i(x)=\nabla F_i(x)/|\nabla F_i(x)|
$$
相对于单位球面积的条件密度至多为 $C\delta^{-2}$。同一结论允许给定与第 $i$ 层系数无关的其它记录。

事实上对每个 $(k,j)$ 将系数对正交变换为该点的函数值和导数系数
$$
        a_{kj}=A_{kj}\sin(x_j/s_i)+B_{kj}\cos(x_j/s_i),\qquad
        d_{kj}=A_{kj}\cos(x_j/s_i)-B_{kj}\sin(x_j/s_i).
$$
联合密度有界，支于一个固定盒。先固定全部 $a$，不除以它们的边缘密度，于是 $u=n_{i-1}(\phi_i(x))$ 已定（$n_{-1}=e_1$）。新的未归一化方向为 $u+\delta d^{\mathsf T}u$。取 $|u_k|\ge1/\sqrt3$ 的一行，固定其余 $d$，沿此行到三维向量的 Jacobian 至少为 $c\delta^3$。向量长度在 $[1-C\delta,1+C\delta]$。对径向及其它有界变量积分，得到所述球面界。这里不能先要求在给定全部 $a$ 时也有相同的密度常数。

## 在子胞上作一项筛选

取边长 $s=s_i$ 的胞 $C$，以 $Q(C)$ 表其中心周围最大范数半径 $8s$ 的盒子。$D$ 为 $C$ 的边长 $r=s_{i+1}$ 的子胞。$c_D$ 为中心，用[入盒规则](stop.md)的 $\tau_D$。定义
$$
   E_D=\{ F_i(z)\le F_i(c_D)+A r|\nabla F_i(c_D)|
               \text{ 对全部在 }\tau_D\text{ 以前且属于 }Q(C)
                           \text{ 的步列位置 }z\}.                   \tag{4}
$$
$A$ 取充分大绝对常数。给定一条实际步列，若在 $b\in D$ 结束且 $F_{n-1}(b)$ 不小于此前所有高度，则该步列在每个祖先层都满足 (4)。由 (3)，在 $Q(C)$ 内的误差至多 $C\delta r|\nabla F_i(c_D)|$，再由 (2) 支付终点到中心的改动即可。真实终点的高度可有任意超越量。式 (4) 在到达时只用 $D$ 的编号，不使用 $b$ 在 $D$ 内的位置或尚未选取的细层波形。

若取 $\delta$ 充分小，在 $Q(C)$ 内所有法向距固定的 $n_i(c_C)$ 至多 $C\delta$。因此对 $b\in D$、$|y-b|_2\le 2s$ 且 $n_i(c_C)\cdot(y-b)>c|y-b|_2$ 的点，只要 $\delta$ 对固定 $c>0$ 足够小，就有
$$
       F_i(y)-F_i(c_D)
              \ \ge\ (c\,|y-b|_2/2-Cr)|\nabla F_i(c_D)|.
$$
这些点在 $|y-b|_2\gg_c r$ 时不能早于 (4) 中的停止，且在放大半径为 $Kr$ 时，可令距离超过 $4Kr$，使其小固定比例邻域与入盒位置也分开。
