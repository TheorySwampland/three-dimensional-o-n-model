# 窄能带和小荷窗口仍达到球面磁型的最优常数

**条件定理，研究推导待复核。** 采用[二荷球面二次型](potential.md)的全部假设、常数及记号。仍取 $q=1$ 或 $2$，$l=L_q$，$\gamma=l/3$，$\rho=(1-\gamma)^{-1}$。记 $Q$ 为径向空间内部整数荷，$E$ 为趋于无穷的实能量。任给 $w(E)\to\infty$，均可选 $\epsilon(E)\downarrow0$。令 $\Pi_E$ 为同时满足下列条件的谱投影。

* $|D-E|\le\epsilon(E)E$。
* $|Q|\le w(E) E^{1/3}$，且 $Q\in q\mathbb Z$。
* 空间旋转标量。

则
$$
  \boxed{\quad
        \sup_{\|v\|=1,\ \Pi_Ev=v}
                     |\mathfrak m_q[v]|
                 =(C_q^*+o(1))E^\gamma .\quad}                     \tag{1}
$$
换成 $D\le E$ 的硬截能，并保留另外两项限制，仍有 (1)。因而在这些窗口内存在非负 $m\in q\mathbb Z$ 及两个单位向量，分别属于荷 $m,m+q$，其 $\mathfrak m_q$ 矩阵元的模至少为 $(C_q^*-o(1))E^\gamma$。向量可以是同一窄带内的多层线性组合。没有断言某一对单独本征态达到了此下界。

能量 $E$ 处的基态荷尺度约为 $E^{2/3}$，此处甚至可取 $w$ 任意慢增长。故单独得到 (1) 的最优常数还不能用来反推高荷基态的跃迁下界。

## 贴近极窄无源层的一点磁化

写 $a=a_q,\ A=A_q$，指数倾斜均取 $\lambda>0$，令
$$
        r=(\lambda/(4\pi))^{-1/(3-l)},\qquad \Lambda=\lambda^\rho.
$$
圆柱磁化的记号 $m_H(t,\omega)$ 指在非负实源
$\int H(t,\omega)\Re Y_c(t,\omega)\,dt\,d\omega$ 中的 $\Re Y_c(t,\omega)$ 均值。只指一枚点矩核的积分，不用欧氏点值。对有界紧支源，按[固定首点的可积估计](potential.md#在有限长实源中达到变分上确界)有定义。对源逐点不减，由原格同号 Ginibre 及[最近点积分](bulk.md#最近距离的积分常数)传递。球面单点的角度可任取。

设 $H$ 在 $|u-t|\le R_\lambda r$ 的柱段内等于 $\lambda$，其中 $R_\lambda\to\infty$，允许去掉总宽 $o(r)$ 的几个时间区间，余处只要求非负。则
$$
              m_H(t,\omega)\ \ge\
                       (\rho A-o(1))\lambda^{\rho-1} .               \tag{2}
$$
此式在删去的薄区间内也有效。证明先看平直空间单位源。记 $m_R$ 为 $[-R,R]^3$ 放 $\Re Y$ 的单位源时，中心实腿均值。它单调增加，且 $m_R\to\rho a$。确实由[体压强 (1)](bulk.md#强场的局部常数)及伸缩，立方上常场 $s>0$ 的单位体积压强趋于 $a s^\rho$。取凸函数在 $s=1$ 的左右差商，立方平均磁化趋于 $\rho a$。对任意固定 $R$，大立方离边 $R$ 以上处磁化至少 $m_R$。反向，$m_{2R}$ 不小于 $[-R,R]^3$ 上的平均磁化。

在圆柱点 $x=e^t\omega$ 作欧氏坐标 $y=x+e^t r z$。只留下 $[-R,R]^3$ 内的指定场，则源相对 $dz$ 的权变为 $|\omega+r z|^{l-3}$，附乘未删区指标。删去区在此立方中体积趋零，因 $z\mapsto \log|\omega+r z|$ 沿 $\omega$ 方向导数与 $r$ 可比。故固定首点的绝对可积估计给 $r^l m_H(t,\omega)\ge m_R-o(1)$，对角度一致。先固定 $R$，再令其趋于无穷，即得 (2)，因 $a r^{-l}= A\lambda^{\rho-1}$。

## 长度也趋零的热转移

记 $Z_\lambda(t)=E e^{\lambda B_{(0,t)}}$。只要 $T=T_\lambda$ 满足 $T/r\to\infty$，则
$$
       \log Z_\lambda(T)\sim A T\Lambda,\qquad
       (\log Z_\lambda)'_+(T)\sim A\Lambda .                         \tag{3}
$$
上界由[柱压强 (2)](bulk.md)的上确界公式。下界用
$$
   \frac{\log Z_\lambda(T)}{T\Lambda}=
    \int_0^1\!\int_0^1\!\int_{S^2}
         \lambda^{1-\rho}
         m_{s\lambda\,\mathbf1_{(0,T)}}(uT,\omega)\,d\omega\,du\,ds .
$$
固定 $s>0$、$0<u<1$ 用 (2)，余处用非负性，Fatou 给下界 $\int_0^1\rho A s^{\rho-1}ds=A$。长度导数用反射正性给出的对数凸性，分别取 $T/2,T,2T$ 即可。

取[实源转移](potential.md#实源转移)的单位态
$$
              v_\lambda=K_T^\lambda 1/Z_\lambda(2T)^{1/2}.
$$
由[有限源的变分等式](potential.md#在有限长实源中达到变分上确界)，
$\lambda\Re\mathfrak m_q[v_\lambda]-\mathcal E(v_\lambda)
=(\log Z_\lambda)'_+(2T)=(A+o(1))\Lambda$。在 $(1\pm\delta)\lambda$ 代入同一态，用压强和两侧差商再送 $\delta\downarrow0$，得
$$
         \Re\mathfrak m_q[v_\lambda]\sim \rho A\lambda^{\rho-1},
         \qquad \mathcal E(v_\lambda)\sim (\rho-1)A\Lambda .         \tag{4}
$$

## 能量分布的集中

固定 $\tau>0$，取 $s=\tau/\Lambda=o(r)$，$Z_{\rm gap}$ 为长 $2T+s$ 的柱中只去掉中央长度 $s$ 的实源配分。则
$$
 \begin{aligned}
     (v_\lambda,e^{-\tau D/\Lambda}v_\lambda)
          &=\frac{Z_\lambda(2T+s)}{Z_\lambda(2T)}
                              \frac{Z_{\rm gap}}{Z_\lambda(2T+s)},\\
     \log\frac{Z_\lambda(2T+s)}{Z_\lambda(2T)}
          &\longrightarrow \tau A,\qquad
     \log\frac{Z_{\rm gap}}{Z_\lambda(2T+s)}
          \le-\tau\rho A+o(1).
 \end{aligned}                                                       \tag{5}
$$
第一项用 (3) 两端的长度导数夹逼。第二项把中央源从零加到 $\lambda$，在所有中间参数上，中央区的磁化均有 (2) 的同一下界。由 (4) 和谱 Jensen，第一行左侧下极限至少 $\exp(-\tau(\rho-1)A)$，故取等。于是 $D/\Lambda$ 的态谱分布趋于 $(\rho-1)A$ 的点质量，且一阶矩收敛。具体也可取 $\tau=1,2$ 得 $e^{-D/\Lambda}$ 的方差趋零。结合 (4)，非负的 $D/\Lambda$ 在这族分布下统一可积。

## 内部荷窗口

$v_\lambda$ 是空间转动标量，只含 $q\mathbb Z$ 荷。将内半段作角 $\theta$ 的整体内部旋转，所得配分与 $Z_\lambda(2T)$ 之比正是 $(v_\lambda,e^{i\theta Q}v_\lambda)$。令 $B_-$ 和 $C_-$ 分别为该半段的实、虚磁积分。记 $\langle\cdot\rangle_\lambda$ 为原两段同向实源的归一均值。两次求导得
$$
 \begin{aligned}
      \|Qv_\lambda\|^2
         &=q^2\big(\lambda\langle B_-\rangle_\lambda
                   -\lambda^2\langle C_-^2\rangle_\lambda\big)\\
         &\le \tfrac12 q^2\lambda\,\partial_\lambda
                                          \log Z_\lambda(2T)
            \le C T\Lambda .                                       \tag{6}
 \end{aligned}
$$
求导可直接用体指数矩，左侧的定义域也由特征函数二次差商和 Fatou 得出。末步用源强凸性在 $\lambda,2\lambda$ 的差商，长度在求导时固定。取 $E=(\rho-1)A\Lambda$，可令 $T=r\,w(E)$，于是 $T\Lambda=O(w(E)E^{2/3})$。由 (6) 所删荷段的态质量为 $O(1/w(E))$。

综合两种集中性，选趋零充分慢的 $\epsilon(E)$，则
$$
     u=(1-\Pi_E)v_\lambda,\qquad
           \|u\|^2+\mathcal E(u)/\Lambda=o(1).
$$
确实两谱投影可交换，荷的例外集用 $D/\Lambda$ 的一致可积性。由[变分上界 (1)](potential.md)及极化，$\lambda\mathfrak m_q$ 相对平方范数 $\mathcal E(z)+C\Lambda\|z\|^2$ 有一致型界。故把 $v_\lambda$ 改成 $\Pi_Ev_\lambda$ 并归一只改变 $\mathfrak m_q$ 的值 $o(\Lambda/\lambda)$。结合 (4) 及平均能量上界即得 (1)。若要能量硬截在 $E$，先把本段中心换到 $(1-\delta)E$，$T$ 仍用 $w(E)$ 选取，取固定 $0<\delta<1$ 后再送到零。

最后按荷数正交分解该单位态。所有相邻块的两向量范数乘积之和至多为一。升荷型只在相差 $q$ 的块间有值，故至少有一个块的范数达到所述下界。负荷块可用内部复共轭和取伴随改成非负荷块，因为只用了 $q\mathbb Z$。
