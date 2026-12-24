# 沿报告给稀疏累加加场

**研究推导，待复核。** 取[一列正权](row.md)的 $N=3,4$ 偶周期磁化率端点 $\beta_*$、二荷纪录及测量盒，仍在实际报告律下。这里证明两份额外后验的一点均值差只要有逐点的自适应上界，便足以代回开关。证明无需将整个报告平移到另一份概率律，也不要求二荷高矩对阶数有多项式控制。为达到这个上界而减速以后的实际精度，仍须满足[平均分位条件](finite.md#速率和矩条件)，这一点没有证明。

## 用两份额外后验估计指数矩

固定对齐块 $D_0$ 及一套非负可预测权 $a_k$，取
$$
 \begin{aligned}
     &M=n b v^{1-\eta},\quad
              \int_{D_0}\sum_k a_k\omega_k^{-1/8}\,ds\le n v^{2-\delta},
                   \qquad 0\le a_k\le1,\\
     &W_s=\int_{D_0\cap[0,s]}\sum_k a_k q_k\,dt,\quad
        V_s=M^{-1}\int_{D_0\cap[0,s]}\sum_k a_k(q_k-\widehat q_k)\,dt.
 \end{aligned}
$$
各被积函数在 $t$ 取值。记 $\pi_s$ 为实际开关后验，$\pi_s^r$ 是再按 $\exp(r W_s/M)$ 倾斜后的概率，取 $r=\alpha,-\alpha$，其中 $\alpha>0$。定义
$$
        \Delta_k^r=\pi_s^r q_k-\pi_s q_k,\qquad
                    L_s^r=\pi_s \exp(r V_s).
$$
由后验 FKG，$r\Delta_k^r\ge0$。在实际报告的创新布朗运动 $B^{\rm in}$ 下，
$$
     \boxed{\qquad
        \frac{dL_s^r}{L_s^r}
             =\sum_k\sqrt{\lambda_k}\Delta_k^r\,d B_k^{\rm in}
                      +\frac rM\sum_k a_k\Delta_k^r\,ds .
            \qquad}                                                \tag{1}
$$
在每一时刻先固定系数，对给定的指数函数用[创新公式](../symmetric/adaptive.md#振幅和旋转)。其余增量来自累加权和已知中心项，这些是绝对连续过程。对固定格距也可将 $V_s$ 写成有限个报告可测系数乘各格点振幅再加一常数，对后验矩函数作 Itô 公式。归一化后的指数密度正是 $\pi_s^r$ 相对 $\pi_s$ 的密度。速率可以由这些后验共同决定，只要取自同一份已读资料。

若对两种 $r$，在 $a_k>0$ 时有
$$
             \omega_k^{1/8}|\Delta_k^r|
                           \le C b v^{-1+d},\qquad d>\delta ,
                                                                    \tag{2}
$$
则 (1) 的对数漂移中正项的累计量至多
$C\alpha n v^{2-\delta} b v^{-1+d}/M = C\alpha v^{d-\delta+\eta}$。
用指数鞅或将正漂移乘积分因子消去，得到
$$
          \mathbb E_\nu e^{r V_s}
             =\mathbb E_\nu L_s^r
                   \le\exp(C\alpha v^{d-\delta+\eta})
                              \qquad(s\in D_0).
                                                                    \tag{3}
$$
固定格距的 $\Delta$ 有界，速率上界确定，故也可直接用真鞅。更一般地，只要两份正漂移积分逐路径各自有上界即可，(2) 足够而非必要。

令 $\alpha=v^{-\chi}$，$0<\chi<d-\delta$。则对任意固定阶 $p$，有 $\|V_s\|_p\lesssim_p v^\chi$。若这在每个对齐块对[正权表](row.md#只按振幅协方差选取正权)成立，取 $0<\xi<1/4$ 和 $p>(1+\xi)/\chi$，$\eta$ 按该页足够小，便由该页的 (1) 排除 $D/\tau,\tau\to0$。

## 更强的时钟条件

只要所有 $|r|\le\alpha$ 的后验在 $a_k>0$ 时有
$$
    \omega_k^{1/8}\operatorname{Cov}_{\pi_s^r}(W_s,q_k)
                   \le C Y v^{\gamma-\zeta},\qquad\gamma=1-3\eta ,
$$
就有 (2)，取 $d=1-\zeta-\chi-2\eta$。确实把协方差除以 $M$ 后即为 $\partial_r\Delta_k^r$。故允许 $0\le\zeta<1-\delta-2\eta-2\chi$。因 $W_s$ 各点权至多一，在上式左边也可用该块的全正和代替 $W_s$ 来验证。对只用 (2) 的方法无需检验中间场强。

(1) 也给出不涉及分母的精度积分。由 $\mathbb E V_s=0$ 和条件 Jensen，$\mathbb E\log L_s^r\ge0$。故
$$
           \mathbb E\int_{D_0}\sum_k\lambda_k(\Delta_k^r)^2 ds
                            \le C\alpha v^{d-\delta+\eta} .          \tag{4}
$$
在 (4) 右边还没有得到 $v^{2d}$ 量级的因子，也没有小的 $\tau$。这里仅给出代回的依据。
