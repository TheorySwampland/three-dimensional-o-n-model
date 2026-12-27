# 只在同一薄层终点检验高于一次的矩

**研究推导，待复核。** 用[逐列实验](stripprice.md)的原图报告，取[分离的两位置](stripcross.md)的全部参数。三维最近邻 $N=3,4$，在原温度偶周期磁化率端点先取热力学极限，$\rho=1+\eta$，$0<\eta\le1/100$。这里每一档只使用一份报告律。相比[点对下界](../discovery/tilt/pair.md)，同时改变了减速规则、读数时刻和所需矩阶。不需要对先验另加磁场。

## 结论

记 $C^B_{jk}$ 为[逐列规则 (1)](stripprice.md#设置与判据)下，第 $B$ 段结束时 $q_j,q_k$ 的后验协方差。两处都是**本段**已经观察的点。每个 $t=l/R$ 仍用长 $l/2$ 的对齐块，$l=1$ 时用长一的块。置
$$
      x_{jk}=|j'-k'|_\infty/R,\qquad
                    R^B_{jk}=C^B_{jk}x_{jk}^{2\rho}/b_R^2 .
$$
取 $x_{jk}>0$，则 $\mathbb E R^B_{jk}\le C$，由非负超鞅及初值的轴向比较。对任一非负表 $F$，记
$$
     \mathcal M_{t,r}(F)=
        \frac{1}{n n_t r^2}
             \sum_B\sum_{\substack{j,k\in B\\r\le x_{jk}<2r}}
                                  \mathbb E F^B_{jk},
               \qquad n=R^3,\quad n_t=nt .
$$
位置限于本块激活处。$Rr\ge1/2$ 时总质量至多常数。

若 $D/\tau\to0,\ \tau\to0$，则有某个 $t\lesssim_\eta\tau^{1/(12\eta)}$ 和某个二进 $r$，满足
$$
 \boxed{\begin{gathered}
       \tfrac12 t^{1/2+14\eta}\le r\le C,\\
       \mathcal M_{t,r}\left(
              R^B_{jk}\mathbf1_{\{R^B_{jk}>t^{-1+54\eta}\}}\right)
                         \gtrsim_\eta \tau^{-1/2}t^{6\eta}.
 \end{gathered}}                                                     \tag{1}
$$
特别，若有固定 $\epsilon>0$ 使
$$
                 (1-54\eta)\epsilon\ge 6\eta,\qquad
                   \mathcal M_{t,r}\big((R^B_{jk})^{1+\epsilon}\big)
                                                  \le C ,           \tag{2}
$$
则有磁四阶亏损的严格正下界。上界只需在 (1) 的尺度范围内成立，允许在某列 $\tau\downarrow0$ 上先送 $R$ 到无穷取一致上极限。只求排除 W 与 $R^3 b_R$ 上指数二共存时，任一固定 $\epsilon>0$ 都可先选充分小的 $\eta$。[同侧两端](../discovery/front.md)给所需的相应纪录和磁窗。这里仍没有证明 (2)。

## 利用稀疏行

令 $a,\alpha',P^B$ 为[共同响应 (1)](stripcross.md#结论)所用的幅度档、间距幂和 Gram 矩阵。由[系数表 (2)](stripband.md#结论)，
$$
       0\le P^B_{jk}\le C_\eta,\qquad
        \sum_{j,k}P^B_{jk}\le C_\eta n_t^2 t^{2a-20\eta}.
$$
确实把每一行的一次和的平方用支撑数乘二次和上控，再以各列的二次和界收尾。代入[共同响应 (1)](stripcross.md#结论)，其中 $R^B_{jk}\le t^{-1+54\eta}$ 的部分至多
$$
     C_\eta \frac{n_t b_R^2}{Y_t}\,
                    t^{2a-20\eta-2\rho\alpha'-1+54\eta}
        = C_\eta t^{(10-2\alpha')\eta}.
$$
这里 $Y_t=n b_R^2 t^{1-2\eta}$，$\alpha'=a-1/2+13\eta\le1/2+14\eta$，故这项小于所需尺度。高值部分去掉 $P^B_{jk}$，按横向距离二进分档，得到
$$
      c_\eta \tau^{-1/2} t^{6\eta}
          \le C_\eta\sum_{\frac12 t^{\alpha'}\le r\le C}
                    (t/r)^{2\eta}
                       \mathcal M_{t,r}
                        \left(R^B_{jk}\mathbf1_{\{R^B_{jk}>t^{-1+54\eta}\}}\right).
$$
右端的系数之和有界，故 (1) 成立，甚至可在下界再乘 $t^{-2\eta(1-\alpha')}$。由 (2) 则左侧对应的高值平均至多 $C t^{(1-54\eta)\epsilon}$，与 $\tau\to0$ 冲突。

这个检验只要求块终点的协方差，无需给每对位置选各自的时间上确界。另一方面，(1) 中的事件可以逐对非常小，整个过程曾超过门槛的概率也至多 $C t^{1-54\eta}$。目前的非负超鞅界没有给出这些事件上的一次质量衰减。
