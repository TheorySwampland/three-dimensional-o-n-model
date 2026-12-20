# Q1　初态平方均值下的远处估计

用[梯度波动方程](cone.md)的全部约定，$\Delta=|\theta-\beta|$，$T=1+u$。下面将该页式 (1) 加强为
$$
 \boxed{\qquad
    \Delta T^{3/2}\log(2+T)\le c\quad\Longrightarrow\quad
    |M(u)-m_\beta|\le C m_\beta
                  \frac{\Delta T^2}{\log(2+T)} .
 \qquad}                                                           \tag{1}
$$
对于 $m_\theta<m_\beta/2$ 和充分小的 $\Delta>0$，由此有
$$
              u_{1/2}\ \ge\
             c'\sqrt{\frac{\log(1/\Delta)}{\Delta}} .               \tag{2}
$$
确实，在 $T$ 不超过右侧一个足够小的常数倍时，(1) 的条件一致成立，而 $T^2/\log(2+T)$ 在 $T\ge1$ 递增。结合[时间聚点的 Gibbs 性](relaxation.md)，重入时这个首次减半时间必存在。

关键是外层盒中不再把整盒密度比取上确界。改在初态的平方均值中计算，非自伴性在增长指数里只需付温差平方。

## 一　改变内积

固定任意 $\Lambda_r$ 的外部条件。算子 $A_i=\sqrt{a_i}(1-\gamma_i)$ 始终取目标温度 $\theta$，$H=\sum_i A_i^2$，$K$ 是[梯度方程第一节](cone.md)中同一个算子。这里 $A_i^2$ 指合成，改变内积后 **不改** $H,K$ 的代数定义。具体地，记 $A^\natural$ 为把各分量左乘 $A_i$ 后求和，$B^\natural$ 为把 $B$ 的算子块只转置位置而不取伴随，则
$$
    H=A^\natural A,\qquad K=AA^\natural+B^\natural B,\qquad
    KA=AH .
$$
在任意 $\rho$ 介于 $\beta,\theta$ 的 $L^2(\mu_\rho)$ 中用 $\dagger$ 记真正的伴随。则
$$
        \|A_i^\dagger-A_i\|\le C\Delta,\qquad \|A_i\|\le C .
$$
因为单点条件密度之比在 $e^{\pm12\Delta}$ 内，故两个温度的单点条件期望之差的算子范数至多 $C\Delta$，直接在给定外部后对密度比减一用 Cauchy–Schwarz 即可。速率平方根不含本点，与 $\rho$ 的单点投影也对易。

令 $v=|\Lambda_r|\asymp r^3$。将上述误差按分量平方求和，有
$$
 \|A^\natural-A^\dagger\|+\|B^\natural-B^\dagger\|
                                      \le C\Delta\sqrt v.
$$
对 $B$ 可先看转置误差的伴随，每个输入分量出现于至多 $v$ 个点对，每一输出只含两项。于是
$$
 \begin{aligned}
 \operatorname{Re}\langle x,Hx\rangle
       &\ge\tfrac12\|Ax\|^2-C\Delta^2 v\|x\|^2,\\
 \operatorname{Re}\langle w,K w\rangle
       &\ge\tfrac12(\|A^\natural w\|^2+\|Bw\|^2)-C\Delta^2 v\|w\|^2 .
 \end{aligned}                                                      \tag{3}
$$
例如第一项 $\langle w,AA^\natural w\rangle$ 先写成 $\langle A^\dagger w,A^\natural w\rangle$ 再吸收误差。第一行对只保留部分更新中心的 $H'$ 同样成立。

## 二　梯度热演化的远端界

令 $d_i$ 为 $i$ 到 $\Lambda_R$ 的格距离，$E$ 为对角乘子 $E_{ii}=e^{\lambda d_i}$，$0\le\lambda\le1$。有
$$
       \operatorname{Re}\langle w,E K E^{-1}w\rangle
                     \ge -C(\Delta^2 v+\lambda^2)\|w\|^2 .          \tag{4}
$$
对角块不变。非对角块只有近邻 $K_{ij}=A_i A_j$，且 $\|K_{ij}-K_{ji}^\dagger\|\le C\Delta$。把 $ij,ji$ 成对处理，令 $z=\lambda(d_i-d_j)$，则实部改变量由
$$
        (e^z-1)K_{ij}+(e^{-z}-1)K_{ji}^\dagger
$$
控制，范数至多 $C(\Delta\lambda+\lambda^2)$。每点只有六个邻点，结合 (3) 得 (4)。

沿用半径 $R=\lceil\sqrt T\rceil$ 的窗口平均 $X$，取 $4R\le r\le L\le C_4' T$，$L$ 为[原截断半径](cone.md#三截断半径与求和)。由 $A e^{-sH}=e^{-sK}A$，用 (4) 对加权范数平方求导。初始梯度在 $\Lambda_R$ 外为零，外半环上 $d_i\ge r/4$，故对 $0\le s\le u$，
$$
  \|\mathbf1_{\Lambda_r\setminus\Lambda_{r/2}} A e^{-sH} X\|_2
    \le C R^{-3/2}
         \exp[-\lambda r/4+C(\lambda^2+\Delta^2 v)u] .
$$
取 $\lambda=\eta r/T$ 且 $\eta$ 为充分小的固定正数。令 $H'$ 只更新内盒，算子差 $H-H'$ 正好是外半环上各个 $A_i^2$ 之和。用 (3) 得 $\|e^{-sH'}\|\le e^{C\Delta^2 v s}$，对两份热演化之差用 Duhamel 积分，设 $F=(e^{-uH}-e^{-uH'})X$，则
$$
          \|F\|_{L^2(\mu_\rho)}
        \le C T(r/R)^{3/2}\exp[-c_1r^2/T+C\Delta^2 r^3 T] .        \tag{5}
$$
其中 $r^{3/2}$ 来自外半环上对 $A_i(A_i e^{-sH}X)$ 作 Cauchy–Schwarz。因 $r\le C'_4T$，若 $\Delta^2 T^3$ 充分小，增长指数至多为衰减指数绝对值的一半。

注意 $F$ 本身不依赖 $\rho$。$\mu_\theta F=0$，因此对初态参数求导再积分，得
$$
      |G_r|=|\mu_\beta F|
       \le \left|\int_\theta^\beta
            \|U_r-\mu_\rho U_r\|_{L^2(\mu_\rho)}\|F\|_{L^2(\mu_\rho)}
                        \,d\rho\right|
       \le C\Delta r^3 T (r/R)^{3/2} e^{-c_2 r^2/T}.                \tag{6}
$$
这里用 $O(r^3)$ 的最粗总能量界即可。关键在于保留温差的因子，且避免 $e^{C\Delta r^3}$。

## 三　两个范围的拼接

取二倍半径序列 $2R,4R,\ldots,L$。对
$r\le R\sqrt{A_0\log(2+T)}$，使用[波动估计式 (6)、(7)](cone.md)。这里 $A_0$ 是下文固定的充分大常数。因为
$$
        \Delta r T\le 2\sqrt{A_0}\Delta T^{3/2}\sqrt{\log(2+T)},
$$
在 (1) 假设下可使 $C\Delta r^3$ 被原来的 $c_3r^2/T$ 及 $c_2 r$ 分别吸收一半。首个盒的指数代价也有界。

对更大半径，使用 (6)。取 $A_0$ 充分大，则在该范围内
$r^3 e^{-c_2r^2/(2T)}\le C$，因为 $r\le C_4'T$。因此除首个盒以外，统一有
$$
       |G_r|\le C\Delta\left[
                 r^3 e^{-c_3' r}+T (r/R)^{3/2} e^{-c_3' r^2/T}
                              \right] .
$$
对这些条件期望应用[局部奇函数的对数改进](reach.md)式 (1)，相对原有面积估计，每项至少省一个 $\log(2+R)$ 的因子。$L$ 以外直接按[提议截断式 (8)](cone.md)处理，误差仍至多 $C m_\beta\Delta e^{-c_4 L}$。按原二倍半径求和就得到 (1)。小的有界 $T$ 可以直接用[最初的时间多项式估计](relaxation.md)。

这一论证控制了变温后直至 (2) 所示时间的磁化损失，没有给出固定温差下任意长时间的正下界。
