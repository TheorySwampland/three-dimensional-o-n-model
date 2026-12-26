# 把真实后验创新作高斯旋转

**条件定理，研究推导待复核。** 对[匹配布朗路径](../exit/bridge.md)可直接构造普通有限参数的同伦。它只用相同的真实信号及标准高斯噪声，不必在桥上微分期望。沿整条创新路径的一枚终点雅可比可同时控制所有子段。故即使不知其高矩，也可先在大导数的路径上截断。该方法和先取[桥条件期望的外幂](../exit/bridge.md#一个桥判据)各有适用范围，后一种可以利用矩阵符号消去。

## 条件和估计

令 $\mu$ 为 $n$ 个实报告 $Y=X+Z$ 的律，各信号有统一正阶平方指数矩，$Z$ 是独立标准高斯。在
$$
        Y_t=tX+B_t,\qquad
        m_t(x)=\mathbb E[X\mid Y_t=x],\qquad
        C_t(x)=\operatorname{Cov}(X\mid Y_t=x)
$$
中，$B$ 是独立标准布朗运动。确定的初值微分沿实际路径解
$$
             \partial_t J_{s,t}=C_t(Y_t)J_{s,t},\qquad J_{s,s}=I .
$$
对 $H\ge1$，记
$$
                          a(H)=\Pr(\|J_{0,1}\|_{\rm HS}>H).
$$
给定 $1<q<p<\infty$ 和 $1\le j\le4$，置 $\delta=1/q-1/p$。对每个[光滑多项式增长](../exit/form.md#局部微分形式估计)的 $j$ 形式 $\omega$，有同类 $(j-1)$ 形式 $\eta$ 满足
$$
 \boxed{\begin{aligned}
    \|\eta\|_{L^q(\mu)}&\le C n^C H^j\|\omega\|_{L^p(\mu)}+\tau,\\
    \|\omega-d\eta\|_{L^q(\mu)}
       &\le C n^C H^{j+2}
         \left(\|d\omega\|_{L^p(\mu)}+
                    a(H)^{\delta/2}\|\omega\|_{L^p(\mu)}\right)+\tau .
 \end{aligned}}                                                     \tag{1}
$$
$\tau>0$ 任意，$C$ 只依赖固定次数、指数及共同的单坐标矩界。方向导数的代价没有对罕见路径取期望。

## 路径的左右两个映射

取以零为起点的任意连续路径 $w$。记 $Y^w$ 为积分方程的解，$\mathcal F(w)$ 为其终值，
$$
              Y_t^w=w_t+\int_0^t m_s(Y_s^w)\,ds,\qquad
                                  \mathcal F(w)=Y_1^w .
$$
速度对空间变量光滑，至多线性增长，见[无界信号的后验估计](third.md#信号无界时直接使用真实路径)。所以有全局唯一解，对有界的有限参数光滑路径族可以逐次微分。给定终点 $y$，取独立标准布朗桥 $\beta$（两端为零），定义
$$
      A_t(y,\beta)=t y+\beta_t,\qquad
      \mathcal R(y,\beta)_t=A_t(y,\beta)-\int_0^t m_s(A_s(y,\beta))\,ds .
$$
有 $\mathcal F(\mathcal R(y,\beta))=y$。在 $y\sim\mu$ 时，$A_\bullet$ 恰为真实观测的全路径律，因给定终点后的桥与 $X$ 无关。因此 $\mathcal R$ 为标准布朗运动，见[创新分解](../exit/bridge.md#真实观测及其微分)。反过来，标准布朗运动作 $\mathcal F$ 的输入给出同一真实路径律。

再取独立标准布朗运动 $W'$。对固定的 $\beta,W'$，在 $[0,\pi/2]\times\mathbb R^n$ 上有光滑映射
$$
        w(\theta,y)=\cos\theta\,\mathcal R(y,\beta)+\sin\theta\,W',
                         \qquad f(\theta,y)=\mathcal F(w(\theta,y)).
$$
第一端 $f(0,y)=y$，第二端 $f(\pi/2,y)$ 不依赖 $y$。而在 $y,\beta,W'$ 的联合律下每个时刻的 $w$ 都是标准布朗运动。以下微分只取 $\theta$ 和初始 $y$，没有对布朗时间求导。

## 一枚终值控制全部导数

在 $\mathcal F$ 的路径上写 $C_t=C_t(Y_t^w)$。对连续路径变化 $v$ 有
$$
       D_w Y_t^w[v]=v_t+\int_0^t J_{s,t} C_s v_s\,ds .               \tag{2}
$$
这是变分积分方程的解，可代入验证。对任意 $s\le t$，有
$$
                         \|J_{s,t}\|_{\rm op}
                                     \le \|J_{0,1}\|_{\rm op}.       \tag{3}
$$
因为 $\partial_t |J_{s,t}u|^2=2(J_{s,t}u)^\top C_t(J_{s,t}u)\ge0$，每个子段的逆矩阵范数至多一，再分解 $J_{0,1}=J_{t,1}J_{s,t}J_{0,s}$。

下文以 $P_*$ 表示若干非负随机因子，各固定阶矩至多 $C_r n^{C_r}$，对 $\theta$ 一致。它们可相加、相乘。所需因子只有
$$
    1+\|W'\|_\infty+\|\mathcal R(y,\beta)\|_\infty,\qquad
   \int_0^1\!\left(\|C_t(A_t(y,\beta))\|+
           \|C_t\|+\|\nabla C_t(Y_t^w)\|\right)dt .
$$
第一项用布朗最大值的固定矩。第二项中两个位置分别来自真实路径，$\nabla C$ 是第三中心矩，用条件 Jensen、坐标数和原信号矩即可。$\partial_y\mathcal R$ 在方向 $u$ 上等于
$t u-\int_0^t s C_s(A_s)u\,ds$，故 $\|D_{(\theta,y)} w\|\le P_*$。在 $\|J_{0,1}\|_{\rm HS}\le2H$ 时，由 (2)–(3)，
$$
                \sup_t\|D_{(\theta,y)}Y_t^w\|\le H P_*,
                  \qquad \|D_{(\theta,y)}J_{0,1}\|_{\rm HS}
                                                  \le H^3 P_* .     \tag{4}
$$
后式对初值微分方程再作一次参数微分，右侧正是对
$J_{t,1}(\nabla C_t[D Y_t^w])J_{0,t}$ 的积分，维数因子可并入 $P_*$。

## 截断外微分

取光滑 $0\le\chi\le1$，在 $[0,1]$ 为一，在 $[2,\infty)$ 为零。对固定的 $\beta,W'$，在上述有限维参数空间取
$$
                \Omega=\chi(\|J_{0,1}\|_{\rm HS}/H) f^*\omega .
$$
记 $\chi_\theta$ 为该截断函数。由 (4)，
$$
 \begin{split}
        |\Omega|&\le H^j P_*|\omega(f)|,\\
        |d\Omega|&\le H^{j+1}P_*|d\omega(f)|
                  +H^{j+2}P_*\mathbf1_{\{\|J_{0,1}\|_{\rm HS}>H\}}
                                                          |\omega(f)|.
 \end{split}
$$
因此令 $\mathcal I$ 表收缩第一槽 $\partial_\theta$ 后对 $[0,\pi/2]$ 积分，由乘积域上的外微分公式有
$$
                 \chi_0\omega=-d\mathcal I\Omega-\mathcal I d\Omega.
$$
另一端是常值映射，正次数形式为零。取 $\eta=-\mathbb E_{\beta,W'}\mathcal I\Omega$，残差中需补 $(1-\mathbb E_{\beta,W'}\chi_0)\omega$。每个 $\theta$ 下 $f$ 的边缘为 $\mu$，导数截断带的概率至多 $a(H)$。Hölder 给 (1) 的两个估计，在截断带上取 $P_*$ 的 $2/\delta$ 阶矩。所有平均可在分布外微分下通过，因 $\mu$ 在紧集有正的密度下界。最后以图范数磨光，费用至多 $\tau$。

若已有 $\|J_{0,1}\|_{\rm HS}$ 的充分高固定矩至多为 $n$ 的多项式，可直接取 $\chi\equiv1$，用 (2)–(3) 及 Hölder，(1) 的范数只付 $n$ 的固定幂且删去例外项。这也为[后验三次矩条件](third.md#一项可测量的量)提供了不用桥上偏微分方程的证明。

## 只在直接观测上验尾

在[四级交叠](truncate.md#四级交叠)的几何中，$h$ 为格胞宽度，$n\le C h^3$。若对无界的一列 $A$，有 $B_A\ge1$、$B_A=o(A)$，使各交叠表满足
$$
              \boxed{\quad a(h^{B_A})\le C_A h^{-A},\quad}          \tag{5}
$$
则 (1) 给出[双侧有限表](../exit/assemble.md#输入与结论)需要的全部局部原函数。参数选择同[截断热流](truncate.md#四级交叠)，只把 $n^C H^{j+2}$ 计入 $h^{C(1+B_A)}$。这是检验匹配观测路径的尾，不是给定终点后再对最坏的桥检验。

还可以把 (5) 换成
$$
             \Pr\{V>B_A\log(2h)\}\le C_A h^{-A},
               \qquad B_A=o(A),                                    \tag{6}
$$
其中 $V$ 为[三次矩积分](third.md#一项可测量的量)。确实沿每一坐标方向，令 $s=0$，由[抵消二次漂移](third.md#抵消二次漂移)，
$$
         \log|J_{0,1}e_i|
                    \le C\log(2n)+V/2+M_i,\qquad [M_i]\le V .
$$
初值 $G_0$ 是确定矩阵，范数至多 $Cn$。对 $v=B_A\log(2h)$，由指数局部鞅得
$$
       \Pr\{M_i>u,\ [M_i]\le v\}\le\exp(-u^2/(2v)).
$$
取 $u=\sqrt{2(A+4)B_A}\log(2h)$ 并对 $n$ 个坐标求和。于是 (5) 的指数可取 $C(1+B_A+\sqrt{(A+4)B_A})$，仍为 $o(A)$。此处只在 $\{V\le v\}$ 上估计随机积分，对补集不需任何导数上界。
