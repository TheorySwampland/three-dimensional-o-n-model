# 两份输入的潜在位置可以按任意次序逐个判别

**研究推导，待复核。** 采用[独立双样本及对差矩阵](twin.md)的有限图设定和[真实输入上的两套标记](latent.md)。每个格点可以自行安排启用时段，也允许按已见资料改变顺序。每一份试验都在判别同一对报告前已给出的标记 $\nu_i^F,\nu_i^G$。

## 一点一份时钟

令 $k_i(t)\ge0$ 可预测，在一段有限的确定时间内满足
$\int k_i(t)\,dt=T\le1$。以
$$
       \gamma_i=\frac{w_i}{(Rw)_i+a_i^F+a_i^G+\epsilon_i},
                \qquad\lambda_i=k_i\gamma_i
$$
代替[同时时钟](twin.md#先验与试验)中的速率。只在试验有解时使用，例如可在每个格点连续读 $T$ 个单位后，再按过往记录选择下一点。各 $\epsilon_i>0$ 确定，$\sum w_i\epsilon_i\le1$。每点另取独立的 $[0,T]$ 均匀数，在累计 $\int k_i$ 达到它的时刻 $\sigma_i$ 用当前的 $a_i^F,a_i^G$ 中较大的一方作为标号，平局独立公平选择。则
$$
  \boxed{\begin{aligned}
       &\operatorname{Var}\widehat P_{\rm end}\le T\operatorname{Var}P,\\
       &\int\mathbb E\sum_i\lambda_i a_i^F a_i^G\,dt
                                               \le2D+C T^2,\\
       &\mathbb E\sum_i w_i\min(a_i^F(\sigma_i),a_i^G(\sigma_i))
                                               \le C\sqrt{D/T+T}.
   \end{aligned}}                                                    \tag{1}
$$
$P$ 是任意平方可积双样本读数，帽表示给定当前报告的均值。用于选时刻的均匀数不参与报告控制。

第一式沿用[顺序时钟的伴随估计](../discovery/tilt/clock.md#伴随估计)，此处允许 $k_i$ 随报告改变。写 $U=q^+$，任取平方可积的可预测系数 $x_i$，令
$$
                V=\sum_i\int x_i(t)\sqrt{\lambda_i(t)}
                                        (U_i-\widehat U_i(t))\,dt .
$$
展开 $\mathbb E V^2$，时间 $s\le t$ 的一项先在 $t$ 条件化，所余的协方差绝对值至多 $R_{ij}(t)$。在两点均启用时，将系数的绝对值上控为
$$
 \frac12\left[
         x_i(s)^2\gamma_i(s)k_j(t)\frac{w_j}{w_i}
         +x_j(t)^2\gamma_j(t)k_i(s)\frac{w_i}{w_j}\right].
$$
第一项对 $t\ge s$ 的积分先条件回 $s$。由[潜在表示 (5)](twin.md#给定真实的和) $R_{ij}(t)=\mathbb E_t R^*_{ij}$，
$$
      \mathbb E_s\int_{t\ge s} k_j(t)R_{ij}(t)\,dt
         =\mathbb E_s\left[R^*_{ij}\int_{t\ge s} k_j(t)\,dt\right]
         =R_{ij}(s)\left(T-\int_{t<s}k_j(t)\,dt\right).
$$
第二项直接对早时积分。与 $s>t$ 的另一半合并，每个坐标的早晚两段恰好只付总量 $T$。再用 $\gamma_i (Rw)_i\le w_i$ 得
$\mathbb E V^2\le T\mathbb E\int\sum_i x_i^2$。与 $P$ 作内积，用对偶性及创新等距即得首式。

对第二式，和梯度的乘积对全部时间积分仍至多 $2D$，因只用终局后验的交换对称和格条件。要替换成对差梯度，固定各自任意停止时刻 $\tau_i$，以 $B=F,G$ 之一，按原两份输入独立及后验取协方差有
$$
 \begin{aligned}
       &\mathbb E\sum_i w_i (a_i^B-v_i^B)(\tau_i)
          =2\sum_i w_i
                  \operatorname{Cov}(\widehat B(\tau_i),
                                             \widehat q'_i(\tau_i))\\
       &\qquad =
          \mathbb E\int\sum_{i:\ t\le\tau_i}\sum_j
                      w_i\lambda_j v_j^B\operatorname{Cov}_t(U_j,U_i)\,dt\\
       &\qquad \le
          \mathbb E\int\sum_j k_j \gamma_j a_j^B(Rw)_j\,dt
               \le T\sum_j w_j\operatorname{Cov}(B,q_j).
 \end{aligned}                                                       \tag{2}
$$
第二行用了 $\widehat B=\widehat{B^+}/\sqrt2$、$\widehat q'_i=\widehat U_i/\sqrt2$ 及停止等距。最后一步因 $\gamma_j(Rw)_j\le w_j$，再用 $a_j^B(t)=\mathbb E_t a_j^{B,*}$。取 $\tau_i=\sigma_i$，乘 $T$ 就给每次替换的 $O(T^2)$ 代价，因 $\lambda_i a_i^B\le k_i w_i$。末式用同一潜在表示给出
$$
                 \mathbb E\int\sum_i k_i w_i^2/\gamma_i\,dt\le C T,
$$
再按随机时刻和 Cauchy 即得 (1)。

## 不同顺序的共同判别

取 $\epsilon_i=Yw_i$，$Y\sum w_i^2\le1$。固定任意确定的全序 $\preceq$，逐点运行上述试验。则存在 $r_i^\preceq(u)\in[0,1]$，只读 $j\preceq i$ 的输入，满足
$$
  \begin{aligned}
      |r_i^\preceq(u)-r_i^\preceq(v)|
           &\le\tfrac12\sqrt{T/Y}
                      \left(\sum_{j\preceq i}|u_j-v_j|^2\right)^{1/2},\\
      \sum_i w_i\left[\int(1-r_i^\preceq)d\nu_i^F
                     +\int r_i^\preceq d\nu_i^G\right]
           &\le C\sqrt{D/T+T}.
  \end{aligned}                                                       \tag{3}
$$
第一行用[固定输入下的漂移换元](latent.md#有间距的两套集合)至本点为止，第二行用 (1)。故在全部给定的 $m$ 套次序上，同时要求在各自输入处把标号以 $3/4$ 以上概率判对，所删的总标记质量至多 $C m\sqrt{D/T+T}$。即使这些试验从来没有共同运行，比较仍在同一份真实输入上成立。例如按一份坐标升序和降序，可用相反半空间分别选出同一标号。为去掉位置 $i$ 本身，直接将该坐标的输入改成零即可，每次只多付 $C\sqrt{T/Y}$ 乘两标记的总加权质量。

在[零场散度 (1)](divergence.md#可在报告前计算的矩阵)的假设下，给定任意确定次序都有
$$
       \boxed{\qquad
         \sum_i w_i\mathbb E
              \left(\sum_{j\preceq i}|Z_{ij}(U)|^2\right)^{1/2}
                   \gtrsim\sqrt{Y/D}.
           \qquad}                                                   \tag{4}
$$
只须在 (3) 取 $T=C_*D$，在第一行的子空间上作光滑逼近再用散度公式。若 $Y/D\to\infty$，还可只计 $j\prec i$。这里各行的先后次序须由一份共同试验实现。

## 只保留一份稀疏输入

令 $\mathcal I\subset I$ 为各位置以概率 $p\in(0,1]$ 独立保留的随机子集，与双样本独立。$Y\sum w_i^2\le1$。只给出这份集合和独立噪声下的报告
$$
                  \sqrt{\frac T{pY}}\,U_j+Z_j,
                     \qquad j\in\mathcal I,\quad Z_j\sim N(0,1).
$$
对每个 $i$，存在一份只读 $\mathcal I\setminus\{i\}$ 及其报告的判别，不须把 $i$ 包含在实际报告中。记在确定输入 $u$ 下选 $F$ 的概率为 $r_i(u)$，包含对 $\mathcal I$ 的平均。可同时在一份报告上实现全部判别，并有
$$
 \boxed{\quad
      \sum_i w_i\left[\int(1-r_i)d\nu_i^F+\int r_i d\nu_i^G\right]
             \lesssim
                    \sqrt{(1+(pY)^{-1})(D/T+T)} .
           \quad}                                                    \tag{5}
$$
这里假定 $|q_i|\le C_0$，常数允许依赖此界和 $F,G,H$ 的方差界。每份判别可另用独立随机数。尤其取 $T=\sqrt D$，只要 $pY\gg\sqrt D$ 就有误差趋零。允许 $pY$ 本身趋零。

证明先在给定 $\mathcal I$ 时只将它的各点列为报告点，取权 $w_j/p$ 及 $\epsilon_j=Yw_j$，并在各点按同一个确定次序读完。空集时不读。记 $H_{\mathcal I}=p^{-1}\sum_{j\in\mathcal I}w_j q_j$。在 (1)–(2) 的证明中先对 $\mathcal I$ 平均再用 Cauchy。事实上
$$
  \begin{aligned}
       \mathbb E_{\mathcal I}\operatorname{Var} H_{\mathcal I}
             &\le\operatorname{Var}H+C_0^2/(pY),\\
       \mathbb E_{\mathcal I}\operatorname{Cov}(B,H_{\mathcal I})
             &=\operatorname{Cov}(B,H),\qquad B=F,G,\\
       \mathbb E_{\mathcal I}\sum_{j\in\mathcal I}(w_j/p)\epsilon_j
             &\le1.
  \end{aligned}
$$
(2) 的误差只用第二行。因而重合费用首项仍为 $2D+C T^2$，逆速率预算的常数至多 $C(1+1/(pY))$。这样 (5) 的上界先控制了只在选中点判别、以 $w_i/p$ 求和的费用。每个选中点只用一份真实的潜在标记，(5) 中的测度不随子集改变。

对固定 $i$，把该点的费用条件到 $i\in\mathcal I$，因权有 $1/p$，正好回到原权 $w_i$。此时其余点仍各以概率 $p$ 独立选入。因此对每个目标使用试验集合 $\{i\}\cup(\mathcal I\setminus\{i\})$。所有点速率至多 $1/(pY)$，本点确定的输入换为零只付 $C_0\sqrt{T/(pY)}$，由 (3) 的同一漂移换元。这个误差乘上两种标记的总加权质量已在 (5) 中。

最后，每个保留点所需的累计精度不超过 $T/(pY)$。给定所列确定剂量的报告，用独立布朗桥可以补足全部较早的剂量；再按速率只读已经启用的部分，见[各自的时钟](../discovery/majority.md#自己的时钟)。给目标点的零输入另行模拟。因而所有虚拟试验可用同一份实际报告实现，每个目标的边缘费用保持不变。
