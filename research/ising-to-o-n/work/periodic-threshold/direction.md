# 随机响应的时间尺度与测试方向

沿用[随机梯度场路径](filter.md)的偶周期图，初始温度参数 $\alpha$ 取正紧区间中的任意值，可依赖 $L$。写 $G=\nabla s$，$V=L^3$，$Y_t=tG+W_t$，
$$
     K_t=\operatorname{Cov}_{\nu_t}(G),\qquad
     \kappa_t=\|K_t\|_{\rm op},\qquad
     \nu_t=\nu_{L,\alpha+t,\nabla^*Y_t}.
$$
这里只测原格梯度的协方差。以下使用[参考边恢复 (1)](edge.md)改进先前由五次估计得到的时间范围。特别地，[零模停止 (1)](filter.md#零模的停止)中的条件可换成 $e^b\le c T^3\chi_L$，因为其证明只在末端使用了一次后验方差上界。

## 一　每个固定时刻的弱场

对 $0<t\le1$ 令
$$
    B_t=\{y:\|y\|_\infty\le C\sqrt{t\log L}\},\qquad
    k_t=\sup_{y\in B_t}\|\operatorname{Cov}_{L,\alpha+t,\nabla^* y}(G)\|_{\rm op}.
$$
常数足够大时
$$
                    t k_t\ge 1-\frac{C'}{t^3\chi_L}.                \tag{1}
$$
事实上，$F=V^{-1/2}\sum_i X_i$ 的先验方差为 $\chi_L/N$。限制到 $Y_t\in B_t$ 后的联合律仍有 $F$ 对称，方差至少 $\chi_L/(2N)$。这是因为 $|F|\le\sqrt V$，$\chi_L\ge1$，而补事件概率至多 $L^{-10}$，常数可再增大。限制后 $F$ 的平均后验方差至多 $C t^{-3}$。

若 $t k_t<1$，在该立方体上记录密度的负对数 Hessian 为 $t^{-1}I-K_t$，故 Poincaré 常数至多 $t/(1-t k_t)$，见[立方体上的证明](gradient.md#四后验的曲率)。后验均值 $m(y)=\mathbb E[F\mid Y_t=y]$ 的梯度是 $\operatorname{Cov}(F,G\mid Y_t=y)$，平方至多 $k_t\operatorname{Var}(F\mid Y_t=y)$。故全方差公式给
$$
       \frac{\chi_L}{2N}
          \le C t^{-3}\left(1+\frac{t k_t}{1-t k_t}\right).
$$
这证明 (1)。例如 $\alpha$ 固定且 $\chi(\alpha)=\infty$ 时，对任意 $a\in(0,1/3)$，$t=L^{-a}$ 下右边的主项为一，误差趋于零。

## 二　固定方向的同时控制

对任意事先选定的 $d$ 维实边测试子空间 $E$，有
$$
 \boxed{\quad
 \Pr\left\{\sup_{t\ge0}\sup_{f\in E,\ \|f\|_2=1}f^{\mathsf T}K_t f>r\right\}
                      \le C e^{C d-c r}.
 \quad}                                                             \tag{2}
$$
对固定单位向量 $f$，初态[周期高斯支配](../continuity/endpoint.md#周期盒的穿越)给
$\mathbb E e^{c\langle f,G\rangle^2}\le C$，常数对所取正紧区间一致。将指数变量对 $\mathcal F_t$ 取条件平均得到非负鞅，且不小于 $\exp(c f^{\mathsf T}K_t f)$。鞅极大不等式给该方向的上界。再对单位球取一个至多 $9^d$ 点的 $1/4$ 网，半正定阵在网上的最大二次型至少为其限制范数的一半，得到 (2)。

因此即使方向可以随整条记录路径选择，只要它被限制在预先给出的 $\exp(o(r))$ 个、各自维数 $o(r)$ 的子空间之一，也以指数趋近一的概率不可能产生 $>r$ 的方差。比如允许任意位置，支撑大小 $o(r/\log L)$ 的单坐标边测试组合也在此列。

## 三　典型路径上相对时间尺度的下界

给出一个明确的高概率版本。若
$$
       L^{1/2}\le\chi_L\le L^{3/2},\qquad T=L^{-1/200},
$$
则
$$
 \boxed{\qquad
            \Pr\{\sup_{0<t\le T}t\kappa_t\ge 1/24\}
                                         \longrightarrow1 .
 \qquad}                                                            \tag{3}
$$
可同时要求[弱场范围 (4)](filter.md#弱场范围和起点)。例如先选[首达 $\chi_L=L^{1/2}$ 的温度](filter.md#弱场范围和起点)就能无条件使 $\alpha\to\beta_*$。结合 (2) 取 $r=1/(48T)$，实现该量级的响应需要越出任意上述小规模测试族。以下证明不假设大梯度响应可以维持固定时间。

### 早时刻和块读数

对每个 $t\le1$ 和确定的记录值 $y$，有
$$
        \|\operatorname{Cov}_{L,\alpha+t,\nabla^*y}(G)\|_{\rm op}
                               \le C(1+tV+|y|^2).                    \tag{4}
$$
这里 $|y|$ 是全部实边坐标的欧氏范数。相对原自旋律的未归一化密度为 $\exp(y\cdot G-t|G|^2/2)$，其均值至少 $e^{-Ct V}$，用 Jensen 即得。对单位 $f$，分子另乘 $e^{c\langle f,G\rangle^2}$，用 Cauchy 及周期高斯支配得均值至多 $C e^{C|y|^2}$。再用 Jensen 取二阶矩即得 (4)。

取 $t_0=V^{-1/2}$。以趋于一的概率，在 $[0,t_0]$ 有 $\sup |Y_t|^2\le C V t_0$。事实上每个独立布朗运动的绝对极大值平方除以 $t_0$ 具有固定有限二阶矩，取和用大数律，漂移平方至多 $C V t_0^2$。因此可在 $[0,t_0]$ 只考虑 $\kappa_t\le A\sqrt V$，$A$ 是固定的充分大常数。

取
$$
 R=\lfloor L^{1/12}\rfloor,\qquad l=\lfloor L^{7/12}\rfloor,\qquad
 B=Q_R,\qquad
 F_x=|B|^{-1/2}\sum_{i\in B+x}(X_i-X_{i+v}).
$$
$v$ 取一个事先确定的 $l\le|v|_\infty\le 2l$ 的格点位移。可使
$$
    Q_0=\operatorname{Var}F_0\ge cR .
$$
确实，未作差的块方差至少 $cR$，否则在某个半径 $\le R$ 有[切面收缩](../continuity/cut.md#切面)，从而 $\chi_L\le C R^3$，与假设矛盾。两个块和的协方差在上述位移中取平均至多 $C R^3\chi_L/l^3=O(1)$，由二点非负并对位移求和。故可选到相应的 $v$。

置
$$
  U=V^{-1}\sum_x F_x^2,\quad U_t=\langle U\rangle_t,\quad
  \mu_t=(\langle F_x\rangle_t)_x,\quad
  Q_t=V^{-1}\sum_x\operatorname{Var}_t F_x=U_t-V^{-1}|\mu_t|^2 .
$$
用[两窗分解](factor.md)展开两个块平方，和[平移块方差](filter.md#平移块使鞅误差集中)完全相同，差的符号直接取绝对值得
$$
 \operatorname{Var}U\le C R^6\chi_L/V=O(L^{-1}),\qquad
                      \mathbb E Q_T\le C T^{-3}.
$$
后一式用每个块差系数二范数有界及[三次方后验界](edge.md#结论)。鞅极大不等式给 $\mathbb E\sup_{t\le T}|U_t-Q_0|^2\le C L^{-1}$。

### 允许时变上界的鞅控制

与[滤波恒等式](filter.md#滤波恒等式)一样，令 $B_t^{\rm in}$ 为记录的创新鞅，$H_t=\operatorname{Cov}_t((F_x)_x,G)$，则
$$
 d\mu_t=H_t\,dB_t^{\rm in},\qquad
             0\le V^{-1}\|H_t\|_{\rm F}^2\le\kappa_t Q_t .
$$
用 $F_x$ 的块差结构，每一项 $X_i-X_{i+v}$ 沿长度至多 $6l$ 的路望远镜。按平移卷积的 $\ell^2$ 算子范数估计，
$$
 \|\operatorname{Cov}_t((F_x)_x)\|_{\rm op}\le C R^3 l^2\kappa_t,\qquad
 \|H_t\|_{\rm op}^2\le C R^3 l^2\kappa_t^2 .
$$
这里没有用全环面尺度 $L$ 的 Poincaré 常数。

在 $U_t$ 首次达到 $2Q_0$、$\kappa_t$ 在早时段首次达到 $A\sqrt V$、或 $t\kappa_t$ 在 $[t_0,T]$ 首次达到 $1/24$ 时停止，最迟停在 $T$，记停止时为 $\sigma$。早时段可以增大 $A$ 以使提前停止概率趋零。到 $\sigma$ 为止有
$$
             \int_0^\sigma\kappa_t^2\,dt\le C_A\sqrt V.
$$
记 $\mathcal N_t=2V^{-1}\int_0^t \mu_s^{\mathsf T}H_s\,dB_s^{\rm in}$。用 $|\mu_s|^2\le V U_s$，有
$$
 \mathbb E\sup_{t\le\sigma}|\mathcal N_t|^2
                    \le C_A Q_0 R^3 l^2/\sqrt V .
$$
除以 $Q_0^2$ 后至多 $C_A R^2 l^2/\sqrt V=O(L^{-1/6})$。因此
$$
       \sup_{t\le\sigma}|U_t-Q_0-\mathcal N_t|
                           =o_{\mathbb P}(Q_0 L^{-1/16}) .
$$
确切地，这表示两边用 $Q_0 L^{-1/16}$ 归一化后的左端依概率趋于零。

若未提前触发停止条件，则
$$
           \int_0^T\kappa_t\,dt\le A+\tfrac1{24}\log(T/t_0)
                                  \le A+\tfrac1{16}\log L .
$$
由 $Q_t=U_t-\mathcal N_t-V^{-1}\int_0^t\|H_s\|_{\rm F}^2 ds$ 用积分因子，得到
$$
 Q_T\ge Q_0 e^{-\int_0^T\kappa_s ds}
                   -2\sup_{u\le T}|U_u-Q_0-\mathcal N_u|.
$$
而 $T^{-3}=L^{3/200}=o(L^{1/12-1/16})$。由 $\mathbb E Q_T\le C T^{-3}$，未触发停止条件的概率趋于零。除去关于 $U_t$ 和早时段的两个小概率事件，即证 (3)。

(1) 在每个时刻给存在性，(3) 则在真实路径上允许随机时刻。尽管 (2) 对所有固定方向成立，这些估计尚未限制随记录变化的整个算子在无序温区内的范数。
