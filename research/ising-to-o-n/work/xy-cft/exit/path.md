# 沿任意尺度链积累的局部后验代价

**研究推导，待复核。** 在[多尺度磁重叠](hierarchy.md)的前提下，取同一份磁场的任意一张有限表，所有窗直径、幅度、单位球内的窗数一致有界。$1<q=2\Delta<3/2$，记 $\beta=3-q$。沿[布朗观测](bridge.md)的全程用同一真实信号及噪声，
$$
              Y_t=tX+B_t,\qquad Z_t=Y_t/\sqrt t .
$$
给定中心和长度 $R\ge1$ 的盒 $D$，只在盒内选任意一批坐标。记
$$
       C_{t,D}=\operatorname{Cov}(X_D\mid Y_{t,D}).
$$
这里**只给定同一个盒的报告**。从局部预测转到给定全表的协方差仍是额外问题。

## 结论

$t_j$ 是任意有限个正时间，按递增排序后相邻比至少 $b>1$。令 $R_j=t_j^{-1/\beta}$，只取 $t_j\le1$。$D_j$ 在任意边长 $C R_j$ 的盒中，即使同一格在许多级出现也允许。令 $L$ 为级数。则对每个固定 $A<\infty$，
$$
       \boxed{\qquad
          \mathbb E\exp\left(A\sum_j t_j
                            \|C_{t_j,D_j}\|_{\rm op}\right)
                                        \le e^{C_A L} .
          \qquad}                                                  \tag{1}
$$
$C_A$ 可依赖 $b,C$ 和场，独立于表长及所有中心的位置。若分成相邻的二进时间段 $I_j=[2^{-j-1},2^{-j}]$，$D_j$ 位于边长 $C2^{j/\beta}$ 的盒中，则同样
$$
       \boxed{\qquad
        \mathbb E\exp\left(A\sum_j
                \int_{I_j}\|C_{t,D_j}\|_{\rm op}\,dt\right)
                                         \le e^{C_A L} .
          \qquad}                                                  \tag{2}
$$
不要求把盒子按一条特定路径连接。即使预先有 $K^L$ 条不同的盒链，再取左边指数中和的最大值，右边也只增加因子 $K^L$。这里允许每级的顶方向根据本级全部已见数据变化。

## 单盒在纯噪声下的指数矩

在一个时间 $t$ 和盒 $D$ 上记 $f_\lambda$ 为
$\sqrt{\lambda t}\,X_D+Z$ 对标准高斯 $\gamma$ 的密度。由[单尺度情形](hierarchy.md#高斯读数)，每个固定 $\lambda>0$ 都有 $\int f_\lambda^2d\gamma\le C_\lambda$。先证明
$$
                    \int f_1^{-a} d\gamma\le C_a
                                      \qquad (a<\infty).            \tag{3}
$$
取 $\rho=\lambda^{-1/2}$，$P_\rho$ 为高斯平均 $y\mapsto \rho y+\sqrt{1-\rho^2}U$，则 $f_1=P_\rho f_\lambda$。在 $E=\{f_\lambda\ge1/2\}$ 上 $\gamma(E)\ge1/(4C_\lambda)$。置 $g=P_\rho\mathbf1_E$，则 $f_1\ge g/2$。有
$$
         \left|\nabla\sqrt{\log(1/g)}\right|
                          \le \frac{\rho}{\sqrt{2(1-\rho^2)}} .
$$
若 $g\equiv1$ 直接结束。否则微分给 $\nabla\log g$ 等于 $\rho/\sqrt{1-\rho^2}$ 乘给定事件后的 $U$ 均值，均值范数至多 $\sqrt{2\log(1/g)}$，由该条件高斯的相对熵及线性指数矩即得。因为 $\int g\,d\gamma=\gamma(E)$，上述根号在一个测度有固定正下界的集合上一致有界。标准高斯 Lipschitz 集中遂使它的上尾在超过一个常数后至多为 $e^{-c u^2/\rho^2}$，常数门槛可依赖 $\lambda$，指数中的 $c>0$ 可独立于 $\lambda\ge2$。先使 $\lambda$ 足够大再积分，证明 (3)。

取同一 $\lambda\ge2$。给定低精度读数 $y$，高精度读数可写成 $\rho y+\sqrt{1-\rho^2}U$，$U$ 相对标准高斯密度为
$$
             f_\lambda(\rho y+\sqrt{1-\rho^2}U)/f_1(y).
$$
按[高斯桥的后验公式](../isolation/broad.md#任意表)，
$$
       \operatorname{Cov}(U\mid y)= I+(\lambda-1)t C_{t,D}(y).
$$
对给定 $y$ 后的任意单位方向，用 Jensen 和 Cauchy，
$$
       \exp\left(\tfrac18(\lambda-1)t\|C_{t,D}(y)\|_{\rm op}\right)
                   \le C\,\frac{\sqrt{P_\rho(f_\lambda^2)(y)}}{f_1(y)} .
$$
增大 $\lambda$，再用 (3) 和 $\int f_\lambda^2d\gamma$ 的界，得任意固定 $A$ 下
$$
          \int \exp\big(A t\|C_{t,D}(y)\|_{\rm op}\big)d\gamma(y)
                                   \le C_A .                        \tag{4}
$$
(4) 特意按纯噪声积分。下面一次恢复整条链的真实信号。

## 整条链的密度

令 $\Gamma$ 为各 $B_{t_j,D_j}/\sqrt{t_j}$ 的联合高斯律，协方差为 $R$。不同实坐标间独立。每个坐标在所选时刻的相关系数为 $\sqrt{t_{\min}/t_{\max}}$，因此
$$
                     c_b I\le R\le C_b I .                         \tag{5}
$$
上界按几何级数行和，逆矩阵二次型按每个坐标相邻两次取样的高斯回归。若先后时刻比值的平方根倒数为 $\rho_j\le b^{-1/2}$，除首项外每步的平方代价为 $(x_{j+1}-\rho_j x_j)^2/(1-\rho_j^2)$，故逆矩阵也有统一上界。

令 $S=(\sqrt{t_j}X_{D_j})_j$。真实联合律对 $\Gamma$ 的密度 $p$ 满足
$$
             \int p^2d\Gamma
                    =\mathbb E\exp(S^\top R^{-1} S')\le e^{C_b' L}.
                                                                    \tag{6}
$$
$S'$ 使用独立的同律磁场。事实上固定原表坐标 $i$，该坐标上的信号始终是同一真数乘 $\sqrt{t_j}$。在逆矩阵的回归式中，$\sqrt{t_{j+1}}-\rho_j\sqrt{t_j}=\sqrt{t_{j+1}}(1-\rho_j^2)$。于是双线性型望远镜后该坐标只剩
$$
                       \max_{j:\ i\in D_j} t_j X_i X_i' .
$$
因此 (6) 只需每个坐标在最后一次测量时留下，用[磁重叠 (1)](hierarchy.md#结论)。若两分量分别选择，也可按各分量保留相应窗，由非负矩支配改成两色一起估计。这个证明不必把时间相关当作额外损失。

## 恢复乘积

给非负函数 $f_j$，(5) 的高斯比较给
$$
              \int\prod_j f_j(y_j)\,d\Gamma
                       \le \prod_j\|f_j\|_{L^{C_b}(\gamma_j)},       \tag{7}
$$
$\gamma_j$ 为各自的标准高斯边缘。给出一行热流证明。取 $p_0\ge1$ 且 $R\le p_0 I$，将 $f_j$ 换为
$g_j(t)=(P_{e^{-t}} f_j^{p_0})^{1/p_0}$。设 $a$ 为各 $\nabla\log g_j$ 拼成的向量。对 $\int\prod g_j(t)\,d\Gamma$ 求导并按 $\Gamma$ 分部积分，导数恰为
$$
                    \int (p_0|a|^2-a^\top R a)\prod_j g_j(t)\,d\Gamma
                                  \ \ge 0 .
$$
这里每个对角块是单位矩阵。送 $t\to\infty$ 即得 (7)，先对有正下界的有界光滑函数计算，再用逼近即可。

用 (6) 作一次 Cauchy，将 (1) 的平方测试改在 $\Gamma$ 下积分，再用 (7) 和 (4)，得 (1)。最后将所有二进段先按奇偶分组。每个段取独立 $dt/(t\log 2)$ 时间，按 Jensen 把指数内的时间平均改成随机点。每组的点列有相邻比至少二，因此由 (1) 控制，两组之间用 Hölder 得 (2)。

## 适用界限

结论对局部后验 $C_{t,D}$ 成立。给定其余坐标后，协方差只在条件期望意义下变小，不能逐个样本代入 (1)。此外在重叠盒间的非对角块还需要传播估计，才能用于[创新流的外幂](bridge.md)。单独把每个时间的所有盒取最大值会有多余的表长损失。这里的指数界允许先定整条位置链、最后在指数条链中取最大值。
