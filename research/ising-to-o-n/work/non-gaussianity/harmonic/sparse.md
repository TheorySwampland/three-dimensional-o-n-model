# 周期端点可留下任意多枚分开的弱剂量点

**研究推导，待复核。** 在[全格大剂量](../schur/dose.md)的 Schur 比较中，让一批格点的剂量任意，测试也支在这些点。所需的间距是固定常数，和体积无关。零步的严格余量来自一颗星的线性回归，再对该线性残差作有限范围的二阶差分，使得远处的相关在每张偶周期图上已绝对可和。

## 结论

取三维零场最近邻单位球面，固定整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md#定理) $\beta=\beta_*$ 取边长 $L$ 的偶周期立方体。用
$$
      X_i=\sqrt2\,s_i^1,\quad V_{ij}=\mathbb E X_i X_j,\quad
       V_t(i,j)=\int e^{-t\cdot\ell(\gamma)}\,d\mu_{ij}(\gamma),
       \quad T=\operatorname{diag}t ,
$$
其中 $\mu$ 是质量 $V$、$\ell$ 为实际停留时间的[普通桥](../traceaxis/active.md#普通链的绝对时间)。有常数 $L_0,d_0,M<\infty$ 和 $\delta>0$，使 $L\ge L_0$ 时成立以下结论。设 $D$ 是任意点集，其中各异点的环面最大范数间距至少 $d_0$。允许 $D$ 上各点有任意 $t_i\ge0$，要求 $D$ 以外 $t_i\ge M$。则
$$
  \boxed{\qquad
     0\prec (V_t)_{DD}^{-1}
           \preceq \Big([(V^{-1}+T)^{-1}]_{DD}\Big)^{-1}-\delta I .
               \qquad}                                             \tag{1}
$$
左边先取主子阵再取逆。$D$ 外任意多处可送剂量到无穷。特别在 $D$ 外全禁止而 $D$ 内不加剂量时，得到[硬命中比较](../fock/leaf.md#两种全图命题等价)对禁集 $D^c$ 的常数一结论，此时可在全格上读二次型，因两边只在 $D$ 块非零。有限剂量下本页只处理 $D$ 上的测试。这里不假设 W。

## 一颗星的严格余量

记 $\alpha=N/2$，$H=\beta\sum_{j\sim0}s_j$，沿用[单点场的根](lattice.md#单点场的根)
$$
        P(q)=\mathbb E_0 e^{\sqrt q\,H^1}
                 =\prod_j(1+\lambda_j q),\qquad
         \theta_j=\frac{\lambda_j}{1+\lambda_j},\qquad
          a=\sum_j\theta_j,\quad b_2=\sum_j\theta_j^2 .
$$
$\mathbb E_0$ 是删去原点的图，$a=\mathbb E(H\cdot s_0)/2$。由 $|H|\le6\beta$ 和 $\mathbb E_0 (H^1)^2\ge 6\beta^2/N$，有
$3\beta^2 e^{-6\beta}/N\le a\le3\beta$，下界在 $P'(1)$ 只留常数项即可。由该文 (3) 还有 $b_2\le a/2$。

在 $X_0$ 上用邻点线性预测。因 $P(q)$ 第 $n$ 次系数为
$\mathbb E_0 |H|^{2n}/(4^n n!(\alpha)_n)$，有
$$
          \tfrac14\mathbb E|H|^2
        =\frac{\alpha P'(1)+P''(1)}{P(1)}
        =\alpha a+a^2-b_2 .
$$
因此以 $R_0=X_0-c\sqrt2 H^1$ 表最佳单系数残差，有
$$
            \mathbb E R_0^2
               =\frac1\alpha\left(1-\frac{a^2}{\alpha a+a^2-b_2}\right)
                        \le \frac1{\alpha+a},                       \tag{2}
$$
系数 $c$ 一致有界。

另一方面，在原点一次停留而无边步的质量为
$$
         k(u)=\int_0^1 e^{-ux}w(x)\,dx,\qquad
         w(x)=(1-x)^{\alpha-1}\prod_j(1-\theta_j x).
$$
按[单次停留](lattice.md#一段不含步的实际时间)，这是端点剂量 $u$ 下的真空比。令 $Z$ 为独立 Bernoulli 变量的和，参数为各 $\theta_j$，则
$$
   k(0)-\frac1{\alpha+a}
      =\frac1{(\alpha+a)^2}
         \mathbb E\frac{(Z-a)^2}{\alpha+Z}\ \ge\ \epsilon>0 .        \tag{3}
$$
确实 $\operatorname{Var}Z=a-b_2\ge a/2$，由 $\mathbb E e^Z\le e^{(e-1)a}$ 得三阶矩一致有界，故可用 Cauchy 得到与体积无关的 $\epsilon$。在 $x\ge1$ 处将 $w$ 延为零。由对数凹性和 $w(0)=1$，$w(x)-\exp[-x/k(0)]$ 至多从正到负变号一次，在正半轴积分为零。故
$$
                    k(u)^{-1}\le k(0)^{-1}+u \qquad (u\ge0).        \tag{4}
$$

## 一批残差的共同预测

以 $R_i$ 记 (2) 的平移。对第 $j$ 个坐标的平移 $\tau_j$，令
$$
       D_j=I-\frac1{2h}\sum_{l=h}^{2h-1}(\tau_j^l+\tau_j^{-l}),
                  \qquad W_i=D_1D_2D_3 R_i .
$$
先取充分大整数 $h\ge3$，再取 $L$ 足够大。由[周期极限态的二点上界](../../continuity/endpoint.md#定理)，
$$
                    \lim_{h\to\infty}\limsup_{L\to\infty}
                             \mathbb E|W_i-R_i|^2=0 .
$$
事实上每一根格轴的平均在无限体积二次均值平方为 $O(\log(2h)/h)$，其余平均是收缩；$c$ 可以随 $L$ 变化，只用一致有界。于是可固定 $h,L_0$ 使 $\mathbb E W_i^2\le k(0)-\epsilon/2$。

在当前有限图上还有
$$
           |\mathbb E W_iW_j|\le C_h r^{-4},
              \qquad r=\operatorname{dist}_\infty(i,j)\ge16 h .      \tag{5}
$$
为说明这一点，沿实现最大间距的格轴看真实层转移 $T_0$。把层内作用指数各一半放在两侧，层间核为 $\exp(\beta\sum_x s_x\cdot s_x')$，由逐项幂展开知 $T_0$ 为紧的正自伴算子。对两个单点坐标读数，对应层上有界乘法算子 $A,B$。法向分隔 $d$ 层的期望为
$$
         \frac{\operatorname{tr}(A T_0^d B T_0^{L-d})}
              {\operatorname{tr}(T_0^L)} .
$$
先展开其余两个轴的差分和 $R$ 的邻点项，故 $d$ 与 $L-d$ 都至少 $r-2$。法向两端还需分别作对称二阶差分，步长 $l,l'\le2h$。设 $T_0$ 的两个本征值为 $u\le v$，未作差时相应因子为 $u^d v^{L-d}$。作差后的模至多为
$$
          \tfrac14 v^L (u/v)^{d-l-l'}
                     (1-(u/v)^l)^2(1-(u/v)^{l'})^2
                        \le C_h v^L r^{-4},
$$
$v=0$ 时为零。反序情形交换两个本征值及 $d,L-d$。本征向量之间的矩阵元乘积按较小本征值的指标求绝对和，至多为 $\|A\|\|B\|$，再对较大者求和即与分母相消。每个差分的总变差有界，这给 (5)。

取 $d_0$ 充分大，则 $W_i$ 中本点 $X_i$ 的系数为一，其余均在 $D^c$。由 (5) 的可和性，$D$ 上的每行非对角绝对和至多 $\epsilon/4$。将这些预测用于 $D$ 上任意实线性组合，得
$$
      ((V^{-1})_{DD})^{-1}\preceq
                     (\mathbb E W_i W_j)_{i,j\in D}
                           \preceq (k(0)-\epsilon/4)I .
$$
从而
$$
              (V^{-1})_{DD}\succeq(k(0)^{-1}+2\delta)I               \tag{6}
$$
可取与体积无关的 $\delta>0$。这和 (4) 已证 $D$ 外完全禁止时的 (1)。

## 其余位置仍有有限剂量

先看预测一侧。$V\succeq c_0 I$ 有体积一致的 $c_0>0$，因为给定奇格点后偶格点独立，单点条件密度相对于球面先验一致有正下界；交换奇偶后对两个方差下界取平均即可。故 (6) 和 Schur 补给
$$
        \Big([(V^{-1}+T)^{-1}]_{DD}\Big)^{-1}
             \succeq T_{DD}+(k(0)^{-1}+2\delta-c_0^{-2}/M)I .        \tag{7}
$$

令 $B$ 是 $D$ 上对角阵，$B_{ii}=k(t_i)^{-1}$。对开路一侧有一致估计
$$
               \|B[(V_t)_{DD}-B^{-1}]B\|_{\rm op}\lesssim M^{-1}.
                                                                    \tag{8}
$$
确实已经减去了所有不走边的项。任一剩余步列从 $D$ 到 $D$，步数 $n\ge2$，内部至少 $\lceil n/2\rceil$ 次停留在 $D^c$，因为每一对连续点至少一点在外面。每次停留用单独时间 $v\in[0,1]$，按[绝对时间密度](../traceaxis/active.md#普通链的绝对时间)去掉余量限制和至多为一的径向因子及配分比。两端各付
$$
             k(t_i)^{-1}\int_0^1 e^{-t_i v}\,dv\lesssim1
$$
由 (4) 即得。每次内部的外点停留付至多 $M^{-1}$，其余至多一。步权的行和至多 $(3\beta)^n$，故所有步数的行和为 $O(M^{-1})$。用对称性即得 (8)。

由 (8) 和 $B^{-1}\preceq\alpha^{-1}I$，$M$ 充分大时 $(V_t)_{DD}$ 正定，其逆为 $B+O(M^{-1})$，误差按算子范数且不依赖最大的 $t_i$。例如令 (8) 中的误差矩阵为 $E$，则逆阵为 $B-E(I+B^{-1}E)^{-1}$。再用 (4)、(7)，将 $M$ 增大一次即可得 (1)。
