# 固定一张真实截面读全部尺度的长度二阶差

沿用[窗口位移](shift.md)的 $a_t,d_t,p_t$，$T$ 按首值归一。令 $k=2i$，$1\le i\le t\le L$。对一个**固定构形** $x$，写 $P_x(n)=\log(T^n b)(x)$，定义
$$
   C_{t,k}(x)=\frac{P_x(L+t-k)+P_x(L+t+k)-2P_x(L+t)}k
             =\frac1k\log\frac{d_{t-k}(x)d_{t+k}(x)}{d_t(x)^2}.
$$
这是把一张端面固定为 $x$、另一端保持自由后，对三种长度的对数配分作差。$d_{t+k}$ 总有定义。由于 $d$ 的归一化只改变仿射项，也可用未归一转移。以下没有对每个 $x$ 假设 $P_x$ 凸。

## 一　同一张截面的判据

取[六个方向的分离](ray.md)的普通零场自由立方盒，$N\ge2$，$m_*=0$。若原点固定的局部极限 $\eta$ 不同于唯一平移不变 Gibbs 态 $\pi$，则存在该文的固定方向集合 $\mathcal D$、$\epsilon_L\downarrow0$ 及满足 $\log J_L=o(\log L)$ 的 $J_L\to\infty$，使
$$
 \boxed{\quad
 \liminf_L\Pr\!\left(
    C_{t,2i}(X_{a,\sigma t})\ge(2-\epsilon_L)\log i
    \quad\text{对所有 }(a,\sigma)\in\mathcal D,\quad
                              J_L\le i\le t\le L
                \right)>0 .
 \quad}                                                              \tag{1}
$$
这里 $X_{a,\sigma t}$ 是第 $a$ 轴在有向位置 $\sigma t$ 的真实整层。$\mathcal D$ 至少有四个方向，含每根轴的一个代表；若有一轴的经验均值未在二阶均值下收敛到参考值，可取全部六个方向。特别可取 $t=L$，此时半柱中心或内部的任何自旋都不需要给出，单读**原自由柱外边界**的自旋即可看出该轴上的全部这些大落差。

**证明。** 先固定一个方向，省去 $a,\sigma$。记 $Z_0=v_0(X_0)$，$Z_i=v_i(X_i)$，$w_s=s^{-1}\log(\psi/d_s)$，$1\le s\le 2L$。有
$$
 \begin{aligned}
     \frac{d_{t-2i}}{d_t}(X_t)
          &=\mathbb E[e^{2i Z_i}\mid X_t],\\
     \frac{d_{t+2i}}{d_t}(X_t)
          &=\mathbb E[e^{-2i w_{2i}(X_0)}\mid X_t].
 \end{aligned}                                                       \tag{2}
$$
第一式用 $d_i e^{2i v_i}=a_i=d_{-i}$，从第 $i$ 层施加 $T^{t-i}$。第二式从中心施加 $T^t$。若 $U>0$，则 $\Pr(U>e^u\mathbb E[U\mid X_t])\le e^{-u}$。取 $u=5\log(2L)$ 用于 (2)，对有限方向及所有 $i,t$ 求和，除去概率 $o(1)$ 的部分后同时有
$$
           C_{t,2i}(X_t)\ge Z_i-w_{2i}(X_0)-u/i .
$$
又由[共同中心上界](flux.md#二一个共同的中心上界)，
$\Pr(\max_{s\le2L} w_s(X_0)-Z_0>v)\le C e^{-v/2}$。该证明只用 $d_s=T^s\psi$ 的 Schur 界，上限从 $L$ 增至 $2L$ 不改常数。取 $v=\sqrt{\log J_L}$，并把[原事件](ray.md#一结论)的 $J_L$ 增至至少 $(\log(2L))^2$，结论 (1) 即得，可将 $\epsilon_L$ 略增使其容纳 $v/\log J_L+u/(J_L\log J_L)$。

## 二　沿柱的均值单调性

以下先在一般的真实柱使用。记
$$
 D_{t,k}^-=D\!\left(p_t\,\middle\|\,
                 \frac{Z_{2L}}{Z_{2L-k}}a_t d_{t-k}\right),\qquad
 D_{t,k}^+=D\!\left(p_t\,\middle\|\,
                 \frac{Z_{2L}}{Z_{2L+k}}a_t d_{t+k}\right).
$$
两份参考密度均来自负向柱的长度变更。设
$$
               Q_k=q_{2L-k}+q_{2L+k}-2q_{2L}.
$$
$q_n$ 为[端部余项](../ising-ii/center.md)，也可对 $n=0$ 用该定义。则有
$$
 \boxed{\qquad
       p_t C_{t,k}=Q_k/k-(D_{t,k}^-+D_{t,k}^+)/k,\qquad
                 R_i-V_0\le p_t C_{t,k}\le Q_k/k .
 \qquad}                                                             \tag{3}
$$
等号是密度公式。随 $t$ 增加，$D^\pm_{t,k}$ 分别不增，因为这两种长度改变都不影响从当层向正方向走的条件核。因而均值随 $t$ 不减。取 $t=i$，第一项 $k^{-1}p_i\log(d_{i-k}/d_i)=R_i$，第二项由 (2) 和 Jensen 至少为 $-p_0 w_k\ge-V_0$，最后用[自耦合检验](../center-time/reverse.md#同一对路径的两个相对熵)。这证明下界。

还可将 $D_{t,k}^\pm$ 看作保留第 $t$ 层和更外侧**所有层**后的相对熵。这使 (3) 给出精确的逐层增加量，等于移过当前位置时两份条件相对熵之和除以 $k$。对 $k\le L$ 且截面积 $A\le C_0 L^2$ 的三维最近邻单位球面模型，有
$$
                         0\le Q_k/k\le C\log^2(2L).                 \tag{4}
$$
事实上 $q_n$ 非负、凸且不增，所以 $Q_k/k\le(q_L-q_{2L})/L$，再用端部上界。

## 三　同一批截面的梯度平方和

仍取 $A\le C_0 L^2$。若 $k=2i\le L$，则
$$
 \boxed{\quad
    \sum_{t=i+1}^{L-1}\mathbb E_{p_t}|\nabla C_{t,k}|^2
             \le \frac{C L\sqrt{\log(2L)}}{k^2}
                          \big[Q_k-k(R_i-V_0)+L^{-2}\big].
 \quad}                                                              \tag{5}
$$
这次的两个梯度都要在原来的 $p_t$ 下计算。

**证明。** 在[任意截面的梯度界](radial.md#一两个相邻的条件相对熵)中依次读取 $t+1,t,t-1$，分别将负向柱缩短、加长 $k$ 步作为参考律。给定其余两层后，中层条件核完全相同。给到 $t$ 时两份对数似然分别是 $\log(d_t/d_{t\pm k})$ 加常数，相应的两个条件增量为
$$
        D_{t,k}^\pm-D_{t+1,k}^\pm,\qquad
        D_{t-1,k}^\pm-D_{t,k}^\pm .
$$
它们非负，按 $t$ 和两种变化求和后总共至多
$$
                2(D_{i,k}^-+D_{i,k}^+)\le2[Q_k-k(R_i-V_0)] .
$$
用截面界 (1) 的对角块情形，$u$ 取 $\sqrt{\log(2L)}$ 的充分大固定倍数。对水平层两种颜色分别求迹，付出的倍数为 $C\sqrt A$。对两项梯度相加、除以 $k$ 后求模方，即得 (5)。

例如取 $I_L=[L/4,L/3]\cap\mathbb Z$，取任意 $J\le L/8$，则
$$
   \frac1{|I_L|}\sum_{t\in I_L}
       \sum_{\substack{i=2^h\\ J\le i\le L/8}}
           \mathbb E_{p_t}|\nabla C_{t,2i}|^2
                           \le C\,\frac{\log^{5/2}(2L)}{J}.          \tag{6}
$$
用 (4)、(5) 对 $i$ 求几何级数即可。故在 (1) 允许再增大 $J_L$ 至至少 $\log^3(2L)$ 后，存在相对比例趋于一的确定性层距 $t\in I_L$，对每个这种 $t$，把全部方向及上式各尺度的梯度模方相加，其期望趋零，一致于所选层距。在这些真实截面，(1) 仍在同一份正概率事件上成立。

(6) 只给出了局部梯度趋零。它允许对数二阶差本身很大，也没有将加长、缩短柱后相同构形的出现概率与原柱统一比较。
