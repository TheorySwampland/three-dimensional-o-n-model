# 只用真实协方差的全分量积分三角界

**研究推导，待复核。** 加强[含标记核的分母](entropy.md)。新分母只看两份实际后验协方差。对比的标记路不必在终式中出现，且在交换两点以前保留了协方差漂移的方向。

## 结论

沿用[全分量报告](entropy.md#结论)的有限图、$N\ge2$、非负窗 $f$、后验矩阵 $C_i,C_{ki},G_i$、三阶张量 $T_{ik}$ 及可预测速率 $\lambda_i$。$w_i$ 为有界非负不增的适应过程，$w_i\ge\lambda_i$。取任意确定上界 $L>0$ 使 $|C_i|\le L$，$|\cdot|$ 表 Frobenius 范数。则对 $0<\delta\le L$，
$$
 \boxed{\quad
    \mathbb E\int_0^t\sum_{i,k\in S}
       \frac{\lambda_i\lambda_k |T_{ik}|^2}
                     {\delta+|C_i|+|C_k|}\,ds
    \le c_N\log(2+L/\delta)\,
             \mathbb E\int_0^t\sum_i w_i |G_i|\,ds .
      \quad}                                                       \tag{1}
$$
也可给出每行各自的任意 $H_i>0$，有
$$
 \boxed{\quad
    \mathbb E\int_0^t
      \sum_{\substack{i,k\in S\\ |C_i|\le H_i,\ |C_k|\le H_k}}
       \frac{\lambda_i\lambda_k |T_{ik}|^2}{H_i+H_k}\,ds
        \le c_N \mathbb E\int_0^t \sum_i w_i |G_i|\,ds .
       \quad}                                                      \tag{2}
$$
因此在各点报告至首次 $|C_i|\ge H_i$ 的试验中，可去掉左边两行门槛的指示，取 $w_i=\lambda_i$。$G_i=\sum_k\lambda_k C_k C_{ki}$，故右边还可用 $\sum_{i,k} w_i\lambda_k |C_k|\,|C_{ki}|$。允许 $w_i,\lambda_i$ 全程恒定。

## 两份凸函数

对实 $N$ 阶矩阵 $C$，写
$$
       P C=\tfrac12(C+C^\top)-N^{-1}(\operatorname{tr}C)I,\qquad
       \Pi_C B=B-\frac{\langle C,B\rangle}{|C|^2}C .
$$
$C=0$ 时取 $\Pi_C B=B$。对增量张量，在其前两轴上作用。给定 $\epsilon,H>0$，令
$$
 \begin{aligned}
      U_\epsilon(C)&=N^{-1/2}\left(\sqrt{\epsilon^2+|C|^2}-\epsilon\right),\\
      V_H(C)&=\frac{\operatorname{tr}C}{N}
                +\frac1N\left(\sqrt{H^2+|P C|^2}-H\right).
 \end{aligned}
$$
两者都凸，梯度有统一上界，并均至多 $\|C\|_{\rm op}$。对第二个函数，$\lambda_{\max}(P C)\ge |P C|/N$，因为无迹阵的负特征值绝对值之和不超过 $(N-1)\lambda_{\max}$，正特征值平方和至多 $(N-1)\lambda_{\max}^2$。这里 $P C$ 实对称。于是用对称部分的最大特征值即可。若 $C=z I$ 且 $z\ge0$，则 $V_H(C)=z$，$U_\epsilon(C)\ge z-\epsilon/\sqrt N$。

写 $K_i$ 为相同的后验标记上界，令 $-B_i$ 是该非负超鞅的漂移率，$B_i\ge0$，见[真实报告的桥式 (1)](../overlap/current.md#有限图上的试验)。起点 $C_i(0)=K_i(0)I$。取 $\phi=U_\epsilon,V_H$，在 $w_i(K_i-\phi(C_i))\ge0$ 上用 [Itô 公式](entropy.md#在真实报告上积分)，得到
$$
 \begin{aligned}
 \frac12\mathbb E\int_0^t w_i
       \sum_k\lambda_k\nabla^2\phi(C_i)[T_{ik},T_{ik}]\,ds
   \le {}&\mathbb E\int_0^t w_i
            \big(\langle\nabla\phi(C_i),G_i\rangle-B_i\big)\,ds\\
         &+\mathbb E w_i(0)\big(K_i(0)-\phi(C_i(0))\big).
 \end{aligned}                                                      \tag{3}
$$
Hessian 对最后一轴按正交基求和。此处只需 $\|C_i\|_{\rm op}\le K_i$，无需控制 $K_i$ 的任何场微分。

取 $\phi=U_\epsilon$，送 $\epsilon\downarrow0$，用 Fatou 得
$$
    \mathbb E\int_0^t w_i\sum_k\lambda_k
            \frac{|\Pi_{C_i}T_{ik}|^2}{|C_i|}\,ds
       \le 2\mathbb E\int_0^t w_i
          \left(\frac{\langle C_i,G_i\rangle}{|C_i|}
                                -\sqrt N B_i\right)ds .
                                                                    \tag{4}
$$
$C_i=0$ 时左端的 Hessian 极限除非 $T_{ik}=0$ 否则为正无穷。故对正权的积分几乎处处，$C_i=0$ 时 $T_{ik}=0$，零分母的比值都取零。取 $\phi=V_{H_i}$，简单求导得
$$
  \mathbb E\int_0^t w_i\sum_k\lambda_k
          \frac{H_i^2 |P T_{ik}|^2}
                  {(H_i^2+|P C_i|^2)^{3/2}}\,ds
      \le 2\mathbb E\int_0^t w_i
        \left(\operatorname{tr}G_i+
           \frac{\langle P C_i,P G_i\rangle}{\sqrt{H_i^2+|P C_i|^2}}
                            -N B_i\right)ds .
                                                                    \tag{5}
$$

## 交换两个分量指标

有一个确定的张量估计
$$
      |T_{ik}|^2
         \le c_N\left(|P T_{ik}|^2+
               |\Pi_{C_i}T_{ik}|^2+|\Pi_{C_k}T_{ki}|^2\right).
                                                                    \tag{6}
$$
确实写 $T_{ik}=C_i\otimes u+D$，$D=\Pi_{C_i}T_{ik}$。若 $|P C_i|\ge |C_i|/4$，则 $|C_i||u|\le4(|P T_{ik}|+|D|)$。其余情形 $C_i$ 的第二奇异值至少为 $c'_N |C_i|$。这是紧性和下式的推论
$$
            |P(ab^\top)|^2
                =\tfrac12 |a|^2 |b|^2
                         +(\tfrac12-1/N)(a\cdot b)^2 .
$$
将 $T_{ki}=C_k\otimes v+D'$ 的后两指标交换，所得正是 $T_{ik}$。在 $i$ 分量指标上投影到 $v^\perp$，第二个展开的主项被消去，第一个主项的范数仍至少为 $c'_N |C_i||u|$。两种展开相减后应用三角不等式即得 (6)。

在 (2) 的限制中，(5) 左端的权至少 $1/(2^{3/2}H_i)$。(6) 的另外两项分别用 (4) 在 $i$ 或 $k$ 的估计，因 $|C_i|,|C_k|\le H_i+H_k$。乘 $\lambda_i\lambda_k$ 后用 $\lambda_i\le w_i$ 或交换后用 $\lambda_k\le w_k$，即得 (2)。对 (1) 只须把 $H_i$ 取遍 $\delta,2\delta,\ldots$ 到首个不小于 $L$ 的二进倍数，对每行取满足 $H_i\ge|C_i|$ 的第一档的 (5) 被积函数，右边则对全部档求和。对 (4) 的两项不必分档，得到 (1)。

### 单行首次放大

也可先只用 (4)–(5) 控制前两指标上的偏离，再与 (6) 结合。设 $H_i>0$，$\tau_i$ 是 $|C_i|$ 首次达到 $H_i$ 的时刻与 $t$ 的较小者。不改报告，取 $w_i=\mathbf1_{s\le\tau_i}$，得到
$$
  \mathbb E\int_0^{\tau_i}\sum_k\lambda_k
      \big(|P T_{ik}|^2+|\Pi_{C_i} T_{ik}|^2\big)\,ds
              \le c_N H_i \mathbb E\int_0^{\tau_i}|G_i|\,ds .
                                                                    \tag{7}
$$
此式中 $k$ 不需要满足任何门槛。若 $f$ 为有号窗，上述定理可对两份预定非负窗分别应用。其初值为标量矩阵的取等用到了非负性，尚不能把 (3) 右端直接换成一份有号窗的漂移。
