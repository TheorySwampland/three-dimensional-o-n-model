# 两条无穷布朗轨道上的同一个后验读数

[换尾](exchange.md)中的两端不必使用完全相同的分解。只要左半核相同，就能取一个**只由这个半核决定**的测试。对高斯分解，这个测试写成两个正解的商，沿任一侧的布朗观测可用到所有时刻，还能给出梯度平方积分的上界。

## 一　共用一个半核

用[换尾记号](exchange.md#一交换两段尾部)，固定 $2\le i<L$，取位移一格，置
$$
 U=X_{i-1},\qquad X=X_i,\qquad Y=X_{i+1},\qquad
 F_i=i v_i=\log(\sqrt{p_i}/d_i),\qquad w_1=\log(\psi/d_1).
$$
若 $T=A B^*=A \widehat B^*$，在 $U,X$ 和 $X,Y$ 两个位置分别补入相应中间记录 $Z_-,Z_+$，则
$$
       \mathcal F(z)=\log\frac{(A^*\sqrt{p_i})(z)}{(A^*d_i)(z)}
$$
满足
$$
 \boxed{\begin{aligned}
   \mathbb E\exp\{F_i(X)-\mathcal F(Z_+)\}&=1,\\
   \mathbb E\exp\{\mathcal F(Z_-)-(i-1)v_i(X)-w_1(X_0)\}&\le1 .
 \end{aligned}}                                                      \tag{1}
$$
第一式只用给定 $Z_+$ 后 $X$ 的密度正比于 $A(\cdot,Z_+)d_i$。第二式在[换尾第一节](exchange.md#一交换两段尾部)取 $\theta=0$，加权 $Z_-$ 密度为 $(A^*d_i)B^*(e^{v_i}\sqrt{p_i})$，乘上 $\exp\mathcal F$ 后积分是
$\langle \sqrt{p_i},T(e^{v_i}\sqrt{p_i})\rangle\le1$。
这两式分别成立，不要求两份记录的参考测度相同。只要 $A$ 各自差一个中间变量的正因子，$\mathcal F$ 相同，(1) 仍成立。

## 二　整个布朗观测轨道

在球面模型中，记 $D=N|\Lambda|$，$\Lambda$ 为横截面，单层指数权的平方根记为 $U_{\rm h}$，与自旋层 $U$ 区分。令
$$
   \mathcal A_g(h)=\int e^{\sqrt\beta\,h\cdot x}U_{\rm h}(x)g(x)\,d\sigma(x),
     \qquad
   \mathcal F(h)=\log\frac{\mathcal A_{\sqrt{p_i}}(h)}
                           {\mathcal A_{d_i}(h)},\qquad h\in\mathbb R^D .
$$
两个正函数满足同一个方程
$\Delta\mathcal A_g=\beta|\Lambda|\mathcal A_g$。取两个标准布朗运动，各自独立于原柱，令
$$
    Z_t^-=\sqrt\beta(X+tU)+B_t^-,\qquad
    Z_t^+=\sqrt\beta(Y+tX)+B_t^+,\qquad t\ge0 .
$$
两份运动之间可以相依。仅在 $t=1$，这两条轨道同时给出通常的对称高斯分解。固定 $t>0$，给定一条边 $x,y$ 的记录密度为
$$
  (2\pi t)^{-D/2}\exp\{-|h-\sqrt\beta\,y|^2/(2t)\}
   \exp\{\sqrt\beta\,h\cdot x-\beta x\cdot y-t\beta|\Lambda|/2\}.
$$
乘上 $T$ 时恰好消去 $x\cdot y$，故全部正时刻都可使用同一个左半核 $U_{\rm h}(x)\exp(\sqrt\beta\,h\cdot x)$。

记
$$
   \nu_i=p_{i-1}\log(d_{i-1}/d_i),\qquad
   \lambda_i=\nu_i-\nu_{i+1},\qquad
   J_i=\mathbb E[\mathcal F(\sqrt\beta\,Y)-F_i(X)] .
$$
**定理。** 有 $0\le J_i\le\Delta_{i+1}$，$\lambda_i\ge0$ 且
$\sum_{i=1}^{L-1}\lambda_i\le V_0$。对任意 $u>0$，
$$
 \boxed{\begin{aligned}
  \Pr\{\inf_{t\ge0}\mathcal F(Z_t^+)<F_i(X)-u\}
                                  &\le J_i/(e^u-u-1),\\
  \Pr\{\sup_{t\ge0}\mathcal F(Z_t^-)
                    >(i-1)v_i(X)+w_1(X_0)+2u\}
                                  &\le 2e^{-u}+\sqrt{\lambda_i/2}.
 \end{aligned}}                                                       \tag{2}
$$
两份概率分别计算，可在同一柱上使用，也可在[只匹配整数标签](exchange.md#四一格位移只匹配一个整数)的耦合上使用。在前一种情形，除去 (2) 的两份例外，
$$
    \inf_{t\ge0}\mathcal F(Z_t^+)
                 -\sup_{s\ge0}\mathcal F(Z_s^-)
                          \ge v_i(X)-w_1(X_0)-3u .
                                                                    \tag{3}
$$
若只匹配 $\lfloor i v_i(X)\rfloor$，用负侧记录所在样本的 $X,X_0$ 作右侧读数，再减一即可。

**证明。** 给定 $Y$ 及 $Z^+$ 轨道到时刻 $t$，$X$ 的后验密度正比于
$$
        U_{\rm h}(x)d_i(x)\exp(\sqrt\beta\,Z_t^+\cdot x).
$$
这由给定 $Y$ 的原条件律和常漂移布朗运动的似然相乘得到。于是 $\exp\mathcal F(Z_t^+)$ 是给定该轨道到 $t$ 后 $e^{F_i(X)}$ 的条件均值。由于 $Z_t^+/t\to\sqrt\beta X$，它在无穷时刻收敛到 $e^{F_i(X)}$。特别 $J_i$ 正是 $\mathcal J(F_i(X)\mid Y)$，由[单侧配平差 (2)、(3)](../center-plane/contraction.md#只看半柱对数比)有 $0\le J_i\le\Delta_{i+1}$。

置 $M_t=\mathcal F(Z_t^+)$。在观测滤过中，$Z_t^+$ 减去漂移预测的时间积分后是标准布朗运动 $W_t$，因为是连续鞅且协变差为 $tI$。用指数鞅的 Itô 公式，
$$
  d M_t=\nabla\mathcal F(Z_t^+)\cdot dW_t-\tfrac12 dA_t,\qquad
   A_t=\int_0^t |\nabla\mathcal F(Z_s^+)|^2ds,\qquad
     \boxed{\quad\mathbb E A_\infty=2J_i\le2\Delta_{i+1}.\quad}         \tag{4}
$$
固定体积时 $M_t$ 及其关于位置的梯度均有界，故对有限时刻取期望再取极限合法。

式 (2) 第一行的随机阈值不一定在起始时刻已知。为此令
$R_t=M_t-\min_{0\le s\le t}M_s$，$\phi(r)=e^r-r-1$。对 $\phi(R_t)$ 用 Itô 公式，运行最小值的项只在 $R_t=0$ 时有增量，此时 $\phi'(0)=0$。又 $\phi''-\phi'=1$，故
$$
           \mathbb E\phi(R_\infty)=\tfrac12\mathbb E A_\infty=J_i .
$$
这给出 (2) 第一行，且可用 $\sup_t R_t$ 代替 $R_\infty$，只须用首次越过时刻截断或非负次鞅的极大不等式。

再看负侧记录。给定 $X=x$ 后，$U$ 的实际条件密度是 $T(x,y)d_{i-1}(y)/d_i(x)$。保持 $X$ 边缘不变，将这个条件密度改为 $T(x,y)d_i(y)/d_{i+1}(x)$，记为新律。原两层律相对于新律的熵恰为 $\lambda_i$。这一计算也适用于 $i=1$。由
$$
 \nu_i\ \ge\ -\log p_{i-1}(d_i/d_{i-1})
           =\log(Z_{2L}/Z_{2L+1})\ge0,\qquad
                    \nu_1=p_0 w_1\le V_0
$$
得所列的求和界，最后一个不等式见[中心自耦合](../center-time/reverse.md#同一对路径的两个相对熵)。

在新律中给定 $X$ 后，$\exp\mathcal F(Z_t^-)$ 是 $e^{F_i(U)}$ 的后验均值。由正鞅极大不等式，
$$
          \Pr_{\rm 新}\{\sup_t\mathcal F(Z_t^-)
                                 >\mathcal F(\sqrt\beta X)+u\}
                                      \le e^{-u}.
$$
用 Pinsker 移回原律只损失 $\sqrt{\lambda_i/2}$。另一方面在 (1) 第二式取时刻零（也可从正时刻趋零），得到原律中
$$
    \Pr\{\mathcal F(\sqrt\beta X)>(i-1)v_i(X)+w_1(X_0)+u\}\le e^{-u}.
$$
合并即得 (2) 第二行。这个证明在移回原律时只比较 $(U,X)$ 及加在它们上的独立噪声，涉及 $X_0$ 的读数仍在原律下。

## 三　另一条轨道的梯度

保持原来的 $Z^\pm$。令 $V_{\rm r}=p_i\log(\sqrt{p_i}/T\sqrt{p_i})$，$A_i=iR_i-(i-1)R_{i-1}$ 为实际一步代价。则
$$
        R_i\le V_{\rm r}\le V_i,\qquad
           \mathbb E\mathcal F(\sqrt\beta X)=iR_i-V_{\rm r}+\nu_{i+1}.
                                                                    \tag{5}
$$
第一个下界由
$\langle e^{v_i}\sqrt{p_i},T\sqrt{p_i}\rangle\le1$
和 Jensen，上界是[一步自耦合检验](../center-time/concave.md#联合凸性)。等号用
$\mathcal F(\sqrt\beta X)=\log(T\sqrt{p_i}/d_{i+1})(X)$。

记 $m_g=\nabla\log\mathcal A_g$。在原律中有
$$
 \begin{aligned}
  \tfrac12\mathbb E\int_0^\infty |m_{d_{i-1}}-m_{d_i}|^2(Z_t^-)\,dt
       &=\lambda_i,\\
  \tfrac12\mathbb E\int_0^\infty |m_{d_{i-1}}-m_{\sqrt{p_i}}|^2(Z_t^-)\,dt
       &= A_i-V_{\rm r}+\tfrac12 D(p_{i-1}\Vert p_i).
 \end{aligned}                                                       \tag{6}
$$
事实上，把 $g$ 依次取为 $d_i,\sqrt{p_i}$。在原负侧轨道上，
$\mathcal A_g/\mathcal A_{d_{i-1}}$ 是 $g(U)/d_{i-1}(U)$ 的后验鞅；如 (4) 取对数，从时刻零到无穷的期望降落是
$$
         p_i\log(Tg/d_i)-p_{i-1}\log(g/d_{i-1}).
$$
代入前两个 $g$，第二式用
$p_{i-1}\log(\sqrt{p_i}/d_{i-1})
=(i-1)R_{i-1}-D(p_{i-1}\Vert p_i)/2$，
即得 (6)。因此
$$
 \left|
   \left(\tfrac12\mathbb E\int_0^\infty|\nabla\mathcal F(Z_t^-)|^2dt\right)^{1/2}
       -\left(A_i-V_{\rm r}+\tfrac12D(p_{i-1}\Vert p_i)\right)^{1/2}
 \right|\le\sqrt{\lambda_i}.                                         \tag{7}
$$
$A_i-V_{\rm r}\le\Delta_i$。这里另有一个方向固定的相对熵，不能用[原窗口的同向位移](shift.md)直接代换。

## 四　固定中心异常的必要条件

特别由 (5) 及 $\mathbb E\mathcal F(\sqrt\beta Y)=iR_i+J_i$ 有
$$
        (p_{i+1}-p_i)\big(\mathcal F(\sqrt\beta\,\cdot)\big)
                         = V_{\rm r}-\nu_{i+1}+J_i\ \ge H_i .         \tag{8}
$$
更强的是 (3) 给出两条轨道的整体分离。取普通立方体的[同时落差](ray.md)假设，在该文所列方向、任何 $L^a\le i\le L/3$，$a>0$ 固定，若 $J_i\le C\log^2(2L)$ 且 $\lambda_i=o(1)$，则存在同一批原柱正概率样本，在其上除去概率 $o(1)$ 的例外有
$$
       \inf_{t\ge0}\mathcal F(Z_t^+)-
             \sup_{s\ge0}\mathcal F(Z_s^-)\ \ge\ (2-o(1))\log i .
$$
这里用 $u=\sqrt{\log i}$ 及[中心上界](flux.md#二一个共同的中心上界)。对每个确定的 $i$ 使用时例外可依赖它。由 $\sum\lambda_i\le V_0=O(\log^2 L)$ 以及[共用层距](alternate.md#三一个对所有分解都适用的判据)，在 $1/i$ 权的相对比例趋一的指标上还可要求 (4) 右侧为 $o(H_i)$。例如对 $\lambda_i$ 取阈值 $L^{-a/2}$ 即可。

(4) 是带有真实信号漂移 $\sqrt\beta X$ 的观测轨道上的梯度预算。若改成从 $\sqrt\beta Y$ 出发的无漂移布朗运动，它的时刻一对应[单层加独立噪声](gaussian.md#结论)；这个替换还未证明保留小梯度或保留 (8) 的落差。
