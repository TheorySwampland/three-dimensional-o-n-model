# 角谐波在横向高斯空间中的作用

**条件推导，待复核。** 在[点向量的共同极限](coherent.md#向量及共同极限)中，把[同向角谐波矩阵](angular.md#读数)写成算子。只主张指定矩阵元及由其得到的范数下界。两个相反方向的放大插入在同一实测度中的混合矩仍另需控制。

## 正负角数

写 $\mathcal H=L^2(\mathbb R^2,d^2p)$，
$$
   g(p)=(2\pi\sigma^2)^{-1/2}e^{-|p|^2/(4\sigma^2)},
                    \qquad |y\rangle=e^{iy\cdot p} g(p).
$$
在多项式乘任一这类波函数的线性包中置
$$
      A_j=-i\left(\partial_{p_j}+\frac{p_j}{2\sigma^2}\right),
     \qquad A_j^\dagger=-i\left(\partial_{p_j}-\frac{p_j}{2\sigma^2}\right),
                             \quad j=1,2 .
$$
它们互为形式伴随，$[A_i,A_j^\dagger]=\sigma^{-2}\delta_{ij}$，且 $A_j|y\rangle=y_j|y\rangle$。令 $A_\pm=A_1\pm iA_2$，$A_\pm^\dagger$ 为相应伴随。于是
$$
                 [A_+,A_-^\dagger]=0,\qquad
                 [A_-,A_-^\dagger]=2\sigma^{-2}.
$$
对正角数 $m$ 的一形式 $F$，令 $P_F(x,y)=\sum_{\ell=0}^m p_\ell x_+^\ell y_+^{m-\ell}$，取
$$
                Q(F)=\sum_{\ell=0}^m p_\ell
                            (A_-^\dagger)^\ell A_+^{m-\ell}.        \tag{1}
$$
负角数时交换两个方向的下标。零角数取 $v_d(F)\mathbf1$。可见
$$
        \langle x|Q(F)|y\rangle
                         =e^{-\sigma^2|x-y|^2/2}P_F(x,y).
$$
对任意同向的 $F_j$，$Q(F_j)$ 彼此交换，它们的乘积正给[真实放大角窗 (2)](angular.md#读数)的共同矩阵极限。这里算子乘积之所以可用，是因为已知两边把多个流同时插入的极限，不需要从逐个算子的弱收敛推出乘积收敛。

按[各系数的独立性](rank.md#独立性)，只用指定正时间开环中的真实流窗，$Q(F)$ 可取 (1) 中任意一份多项式。特别取一次角窗可以得到 $A_-^\dagger$ 及 $A_+$，反向也可得到 $A_+^\dagger$ 及 $A_-$。不同方向之间在极限高斯空间的代数关系来自该空间和各自的矩阵元；没有把它们的非零交换子认作原正测度上同一时刻两个标量读数的交换子。

## 用固定波包检验

设 $f,h$ 为 $\mathbb R^2$ 上光滑紧支系数，取
$$
       u_s(f)=\int f(x)\psi_s(x)\,d^2x,\qquad
       u(f)=\int f(x)|x\rangle\,d^2x .
$$
这两份积分均在相应 Hilbert 空间存在。对[完整欧氏配对 (1)](matrix.md#坐标和正核)按 $\overline{f(x)}h(y)$ 双重积分，(1) 和有限个同向乘积的公式仍然成立，因紧集上的收敛一致。$\{u(f)\}$ 稠密，因为可用核近似每个 $|x\rangle$。在以 Fourier 变换 $f\mapsto\widehat f(p)=\int f(x)e^{i x\cdot p}d^2x$ 的约定下，$u(f)=\widehat f g$。特别涉及纯梯度的右窗若实现 $A_+$，则
$$
                       A_+ u(f)=u(x_+ f).
$$
这是[真实 Ward 公式](angular.md#梯度读数)在横向小位移下的极限。具体地，若纯梯度测试的势在正磁点附近为 $-z_+/b$，在更远处作紧支的旋转不变截断，则对每个有界横移 $y$，真实右窗 $s^{1/2}Y(d\phi)$ 恰给 $(n/(bk))y_+$。该作用在右词向量上也有范数收敛，系数由 Ward 逐配置确定。

## 同向多槽的反射下界

现在每个 $F_j$ 均支在严格正时区，均为正角数。记 $r=\sum_j m_j$。对给定 $y$ 令 $V_s(y)$ 为右词 $\psi_s(y)$ 中加入全部 $\prod_j s^{m_j/2}Y(F_j)$ 的真实向量。任取有限个 $x$，所有 $\langle\psi_s(x),V_s(y)\rangle$ 都趋于
$\langle x|\prod_j Q(F_j)|y\rangle$。故
$$
       \liminf\|V_s(y)\|^2
                         \ge\left\|\prod_j Q(F_j)|y\rangle\right\|^2 . \tag{2}
$$
确实在右边对所有 $|x\rangle$ 的有限线性组合取对偶范数，先固定组合，左边用 Cauchy 及 Gram 收敛，再取上确界。对多份 $V_s$ 的任何固定线性组合也成立，故给出矩阵序意义的下界。若另知这些向量有共同范数界，右边便是它们在该稠密波包试验下所确定的弱极限范数。

令 $y=0$，即对准时间轴的真实两端。以 $\Theta F=-R^*\overline F$ 记时间反射。因为 $A_\pm g=0$，
$$
  \boxed{\quad
   \liminf s^r\,
       \mathbb E_{s;d}\prod_j Y(\Theta F_j)Y(F_j)
                \ \ge\
         r!\left(\frac2{\sigma^2}\right)^r
                        \left|\prod_j p_{m_j}(F_j)\right|^2 .
       \quad}                                                      \tag{3}
$$
这用 $[A_-,A_-^\dagger]=2/\sigma^2$ 逐个交换得出。只要各首项的纯左系数不为零即严格为正，可在任意给定的正时环中选到。对单个或多份右窗的普通绝对平方期望也有同一数值的下界，因为反射后两边的普通绝对平方期望相同，故可用 Cauchy 控制反射配对。式 (3) 给的是所见横向子空间的贡献，不声称所有反向角插入也在该阶有紧性。
