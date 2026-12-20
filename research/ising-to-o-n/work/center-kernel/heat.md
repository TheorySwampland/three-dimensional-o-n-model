# 层间布朗桥与预测的精确耗散

## 一　连续切口

取有限柱，对每个真实层写 $X_k\in\mathbb R^d$，$d=N|B|$，$B$ 是横截面。层内权允许任意正连续函数，场可逐点不同。层间作用为
$$
                 e^{\beta X_k\cdot X_{k+1}},\qquad\beta>0 .
$$
因 $|X_k|^2=|B|$，它恰与时长一的热核
$$
      p_t(x,y)=\left(\frac{\beta}{2\pi t}\right)^{d/2}
                      e^{-\beta|x-y|^2/(2t)}
$$
相差正常数。给定所有层后，在每个整数区间独立地在两端之间插入扩散系数 $1/\beta$ 的布朗桥，仍记坐标为 $X_t$。特别
$$
      X_{k+s}=(1-s)X_k+sX_{k+1}
                     +\sqrt{s(1-s)/\beta}\,\xi,\qquad 0<s<1,
                                                                         \tag{1}
$$
在指定时刻 $\xi$ 为独立标准高斯。新路径在每一时刻仍有左右条件独立性，整数处恢复原柱。

对支在 $k$ 层及以前的有界实读数 $F$ 和支在 $k+1$ 层及以后的有界实读数 $H$，置
$$
                A_t(x)=\mathbb E[F\mid X_t=x],\qquad
                B_t(x)=\mathbb E[H\mid X_t=x],
       \qquad k\le t\le k+1 .
$$
在开区间内可取光滑版本。下文记 $\langle G_t\rangle=\mathbb E G_t(X_t)$。有
$$
     \langle A_t B_t\rangle=\mathbb E[F H],
      \qquad
 \boxed{\quad
      -\frac d{dt}\langle\phi(A_t)\rangle
       =\frac1{2\beta}\langle \phi''(A_t)|\nabla A_t|^2\rangle .
 \quad}                                                               \tag{2}
$$
$\phi$ 可取为在 $F$ 的闭值域凸包的邻域上 $C^2$ 的凸函数。对 $B_t$ 去掉左侧的负号。对整个闭区间积分成立，允许连续拼接不碰到测试支撑的各段。若给定桥的位置，左右的预测梯度分别为
$$
 \nabla A_{k+s}(x)=\frac\beta s\operatorname{Cov}(F,X_k\mid X_{k+s}=x),
 \qquad
 \nabla B_{k+s}(x)=\frac\beta{1-s}\operatorname{Cov}(H,X_{k+1}\mid X_{k+s}=x).
                                                                         \tag{3}
$$

事实上，把柱从该步切开，左右送到对应整数端的有限正测度记为 $\mu,\nu$，则 $X_{k+s}$ 的密度正比于
$$
       l_s(x)r_s(x),\qquad
        l_s(x)=\int p_s(y,x)d\mu(y),\qquad
        r_s(x)=\int p_{1-s}(x,y)d\nu(y).
$$
把 $F$ 插入左端得到 $\mu_F$，相应的热卷积为 $l_s A_{k+s}$。$r_s B_{k+s}$ 同理。直接微分给 (3)，以及
$$
     \partial_s A_{k+s}=\frac1{2\beta}\big[
                \Delta A_{k+s}+2\nabla\log l_s\cdot\nabla A_{k+s}\big].
$$
对 $l_s r_s \phi(A_{k+s})$ 的积分求导，利用 $r_s$ 的反向热方程分部积分，得 (2)。在开区间的任一紧子段，所有分部积分均由端点测度紧支和高斯尾保证。

说明端点处的连续性。$A_t(X_t)$ 是给定从 $t$ 起整条未来时对 $F$ 的条件期望，故其二阶矩不增。当 $t\downarrow k$，利用 $X_t\to X_k$ 和连续函数在 $L^2$ 中稠密，以 $X_t$ 的有界连续函数近似 $A_k(X_k)$，得 $A_t(X_t)\to A_k(X_k)$ 于 $L^2$。当 $t\uparrow k+1$，$l_s A_{k+s}$ 与 $l_s$ 在每个紧集上一致收敛，极限分母处处正，故有界收敛给 $A_t(X_t)\to A_{k+1}(X_{k+1})$。$B$ 反向相同。这证明闭区间上的断言。整个论证不把非整数时刻当作原球面转移的分数幂。

## 二　原柱的端部似然

取[一步似然](../ising-ii/prism/bridge.md#沿柱的分解)的两端相距 $2L-1$ 的柱 $P$，在左端延伸一层再不读所加的一层，所得柱为 $P'$。布朗桥按相同条件律补上，故全路径似然为 $F=dP'/dP=r_0(X_0)$。把 $A_t$ 简记为 $r_t$，则
$$
              D(t)=\mathbb E_P[r_t(X_t)\log r_t(X_t)]
$$
在各整数处正是该文的 $D_k$。$F$ 在固定有限图有严格正上下界，用 (2) 得到
$$
 \begin{aligned}
 D(k)-D(k+1)
   &=\frac1{2\beta}\int_k^{k+1}\mathbb E_{P'}
                              |\nabla\log r_t(X_t)|^2\,dt\\
   &=\frac\beta2\int_0^1
      \frac{\mathbb E_{P'}|\,\mathbb E_{P'}[X_k\mid X_{k+s}]
                          -\mathbb E_P[X_k\mid X_{k+s}]\,|^2}{s^2}\,ds .
 \end{aligned}                                                         \tag{4}
$$
第二行用 (3)。各欧氏范数平方已经是按横截面格点的和。依[中心缺额](../ising-ii/prism/bridge.md#中心缺额)，若 $k=L-1$ 时 (4) 趋零，中心两层交换差即消失。这里要控制的是指定的一步，端部总预算本身不能证明它趋零。

## 三　横向预测的总预算

取[齐次中间场](../ising-ii/prism/uniform.md)的实际柱，左、右端场测试分别为 $L,R$，两原端面距离 $n$，纵场沿 $X$ 轴。下标 $X_t$ 始终指整层，坐标用上标区别。令 $Y,Z$ 为两条不同横轴，写
$$
      A_t^Y=\mathbb E[L\cdot Y\mid X_t],\qquad
      B_t^Y=\mathbb E[R\cdot Y\mid X_t].
$$
同理定义 $Z$ 方向。中间三分之一 $B_0$ 在此节指连续时间从 $a=\lceil n/3\rceil$ 到 $b=\lfloor2n/3\rfloor$。置
$$
             x(t)=\langle (A_t^Y)^2\rangle,\qquad
             y(t)=\langle (B_t^Y)^2\rangle,\qquad
             \gamma=\mathbb E[(L\cdot Y)(R\cdot Y)] .
$$
则
$$
 \begin{gathered}
         \gamma=\langle A_t^Y B_t^Y\rangle,\qquad
              \gamma^2\le x(t)y(t),\\
  0<x(t),y(t)\le C_\beta |B|/n,\qquad
           -\beta x'(t)=\langle|\nabla A_t^Y|^2\rangle,\qquad
            \beta y'(t)=\langle|\nabla B_t^Y|^2\rangle .              \tag{5}
 \end{gathered}
$$
这里 $B$ 仍为横截面，端场正。二阶矩上界只需在 $a,b$ 分别对左、右信号用一次[角速度的分离面估计](../ising-ii/prism/obstacle.md#同一个内场用于全部端场)，角速度从源面到中间三分之一的近端线性衰减至零，之后恒为零。中间场在零角速度区域，故不加入代价。整段再用 (2)。导数式在开步内成立，各段积分恰给端点差。特别
$$
      \int_{B_0}\big\langle|\nabla A_t^Y|^2+|\nabla B_t^Y|^2\big\rangle dt
                        \le C_\beta |B|/n .                            \tag{6}
$$
如果存在显著传输 $\gamma\ge c|B|/(n\log(2n))$，则
$$
     \int_{B_0}\left(
          \frac{\langle|\nabla A_t^Y|^2\rangle}{x(t)}
         +\frac{\langle|\nabla B_t^Y|^2\rangle}{y(t)}\right)dt
                   \le C_\beta(1+\log\log(2n)).
$$
事实上各预测二阶矩亦至少为 $\gamma^2 n/(C_\beta |B|)$，上式为对数变化量乘 $\beta$。

## 四　一阶回归和非线性项

对非整数 $t=k+s$ 写 $\xi=X_t$，以 $i$ 记横截面中的点，置
$$
 \begin{aligned}
   u_i(t)&=\mathbb E[\xi_i^Y A_t^Y]
        =(1-s)(KL)_{k,i}+s(KL)_{k+1,i},\\
   a_i(t)&=\langle\partial_{i,Y} A_t^Y\rangle,\qquad
   p(t)=\sum_i u_i(t)a_i(t),\qquad K_{ij}=\langle Y_iY_j\rangle .
 \end{aligned}
$$
最后一个 $K$ 用全图格点作下标。由 (1) 和塔式法则得第一行。$0\le u_i(t)\le1$，因为原图横向二点非负且总场的响应为磁化。由于 $A_t$ 在 $Y,Z$ 平面旋转下为向量，逐点微分有
$$
        A_t^Z(\xi)=
             \sum_i(\xi_i^Z\partial_{i,Y} A_t^Y(\xi)
                       -\xi_i^Y\partial_{i,Z} A_t^Y(\xi)).
$$
乘 $A_t^Z$ 取期望，用反射和旋转对称性即有
$$
 \begin{aligned}
   x(t)&=p(t)+c(t),\\
   c(t)&=\sum_i\left[
    \operatorname{Cov}(\xi_i^Z A_t^Z,\partial_{i,Y} A_t^Y)
     -\operatorname{Cov}(\xi_i^Y A_t^Z,\partial_{i,Z} A_t^Y)\right].
 \end{aligned}                                                         \tag{7}
$$
全部协方差在桥位置的真实分布中取。用 $U(t)=\sum_i u_i(t)^2$，由 (5) 得
$$
                p(t)^2\le -\beta U(t)x'(t) .
$$
$R$ 一侧的相应量记为 $V(t),p_R(t),c_R(t)$，满足 $p_R^2\le\beta V y'$。令 $h=(a+b)/2$，Cauchy 给
$$
 \begin{aligned}
   \int_a^h \frac{|p(t)|}{x(t)}dt
        &\le\left(\frac{\beta}{x(h)}
                        \int_a^h U(t)\,dt\right)^{1/2},\\
   \int_h^b\frac{|p_R(t)|}{y(t)}dt
        &\le\left(\frac{\beta}{y(h)}
                        \int_h^b V(t)\,dt\right)^{1/2}.
 \end{aligned}                                                         \tag{8}
$$
这里对 $-x'/x^2$ 直接积分，不丢对数因子。

因此，假设 $N\ge5$，$m_*=0$，若普通自由柱的固定中心平移失败，则沿[齐次中间场的显著样本](../ising-ii/prism/uniform.md#两个确定性条件)，可以在每个样本上选择一侧及相应的半段 $I$，使
$$
         \boxed{\qquad
         \frac1{|I|}\int_I\left|\frac{c(t)}{x(t)}-1\right|dt
                             \le C_\beta/\sqrt{b_n}\to0 .
         \qquad}                                                       \tag{9}
$$
选右侧时用 $c_R,y$。确实 $x(h)y(h)\ge\gamma^2$，至少一侧不小于 $\gamma$。该侧由[总响应上界](../ising-ii/prism/uniform.md#两个确定性条件)及线性插值有
$\int_{B_0}(U+V)\le C_\beta n^2\gamma/b_n$。代入 (8) 和 (7) 即得 (9)。

于是若能让两侧对应的平均导数贡献 $|p|/x$ 和 $|p_R|/y$ 在所列半段的平均值都有固定正下界，或证明 (7) 的协方差部分在其中一固定比例的时刻至多占 $1-\delta$，就能排除异常。这里只把问题约化到非线性预测与梯度的相关，没有以梯度平方总预算直接推出所需的相关估计。
