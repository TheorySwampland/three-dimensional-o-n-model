# 任意自适应线性观测下的预测与后验协方差

用[整盒熵定理](entropy.md)的 $Q,U,A,d_R$，即 $U_x=s_x/\sqrt{X_R}$。仍假设该文 (1) 且沿所用半径的磁场极限均为高斯。下列 $o(1)$ 对固定的 $Q$ 和 $T<\infty$ 一致。观测不限于独立的逐点报告。

## 有限总精度

依次给出
$$
        Y_j=B_j U+Z_j,\qquad
        \tau_j=\sum_{i\le j} B_i^{\mathsf T}B_i\le T I .               \tag{1}
$$
$Z_j$ 是相互独立、独立于 $U$ 的标准实高斯。矩阵 $B_j$ 可依赖先前报告及辅助独立随机数。矩阵上界按半正定序，要求每份历史都满足。可用任意有限步，步数和矩阵维数均可随 $R$ 增加，允许提前停止。按最后的历史 $\mathcal F$ 条件化，写
$$
 m=\mathbb E[U\mid\mathcal F],\quad C=\operatorname{Cov}(U\mid\mathcal F),\quad
 H=(I+A\tau)^{-1}A,\qquad m^G=H\sum_j B_j^{\mathsf T}Y_j ,
$$
$\tau$ 取最终值。$m^G,H$ 是将先验换成同协方差高斯后，在相同历史处的后验均值和协方差。

**结论。** 对这些试验统一有
$$
 \boxed{\qquad
   \mathbb E\|m-m^G\|_2^2=o(1),\qquad
   \mathbb E\|C-H\|_{\rm HS}=o(1).
   \qquad}                                                          \tag{2}
$$
第一项用全部格点坐标的平方和。第二项是 Hilbert–Schmidt 范数的一阶矩。取一组事后按报告选择的实线性组合 $B U$，行数 $k$ 固定，$\|B\|_{\rm op}\le A_0$，则
$$
 \mathbb E\, d_{\rm BL}
   \big(\mathcal L(BU\mid\mathcal F),\,
              \mathcal N(Bm^G,BHB^{\mathsf T})\big)=o(1),             \tag{3}
$$
$d_{\rm BL}$ 对上确界和 Lipschitz 常数分别至多一的测试取上确界。选择 $B$ 时可读全部报告，但不另读信号。

## 一个强观测可以模拟整个试验

先作全盒精度 $T$ 的报告，以充分统计量 $S=TU+\sqrt T Z$ 表示。到第 $j$ 步之前，设剩余量在给定 $U$ 和已输出报告后为
$$
           S\sim\mathcal N(DU,D),\qquad D=TI-\tau_{j-1}.
$$
取 $B=B_j$，$B^{\mathsf T}B\le D$。给定 $S$，只需抽取
$$
           Y_j\sim\mathcal N(BD^+ S,\,I-BD^+B^{\mathsf T}),
          \qquad  S\leftarrow S-B^{\mathsf T}Y_j ,
$$
$D^+$ 表示广义逆。确实 $B$ 在 $\ker D$ 上为零且 $BD^+B^{\mathsf T}\le I$。给定 $U$ 和旧历史时，输出 $Y_j$ 有要求的均值、协方差，它与新剩余量是交叉协方差为零的联合高斯，新剩余量的参数为 $D-B^{\mathsf T}B$。故递推成立。模拟核完全不依赖先验。

以 $P$ 表示真实试验，以 $P^G$ 表示相同规则下的高斯输入试验。由数据处理有 $D(P_\mathcal F\Vert P^G_\mathcal F)\le d_R(T)$。另给一份独立报告 $V_b=\sqrt b\,U+Z'$，$b>0$ 固定。用 $T+b$ 模拟全部实验，再用相对熵链式法则，得到
$$
  \mathbb E_P D\big(
      \mathcal L(V_b\mid\mathcal F)\,\Vert\,
      \mathcal N(\sqrt b\,m^G,I+bH)\big)\le d_R(T+b).                \tag{4}
$$
给定报告时，各 $B_j$ 已确定。高斯先验乘上按实际顺序的高斯似然后配方，就给出所写的 $m^G,H$，即使矩阵是自适应选择的。

## 后验估计

取 $b=1$，设 $D_0=(I+H)^{-1/2}(I+C)(I+H)^{-1/2}$，特征值为 $\lambda_i$。在 (4) 左侧改用同条件均值与协方差的高斯代替第一律，只会降低相对熵。因此
$$
 \mathbb E\left[\|(I+H)^{-1/2}(m-m^G)\|^2+
                      \sum_i(\lambda_i-1-\log\lambda_i)\right]
                 \le 2d_R(T+1).
$$
因 $0\le H\le A$，并且 $u-1-\log u\gtrsim \min(|u-1|^2,|u-1|)$ 对 $u>0$ 成立，分开 $|\lambda_i-1|$ 是否超过一即得
$$
 \mathbb E\|m-m^G\|^2\le C_Q d_R(T+1),\qquad
 \mathbb E\|C-H\|_{\rm HS}
     \le C_Q\big(\sqrt{d_R(T+1)}+d_R(T+1)\big).
$$
这证明 (2)。在 (4) 中改取任意大但固定的 $b$，用 Pinsker，再将第二份报告映为 $B V_b/\sqrt b$，在两侧删去噪声的平均代价各至多 $A_0\sqrt{k/b}$。先令 $R\to\infty$ 再令 $b\to\infty$ 得 (3)。

还有一个时间积分版。对同一试验，允许在每一步用 $Y_j(s)=sB_jU+W_j(s)$ 连续披露，$0\le s\le1$，终值为 $Y_j$。记相应的后验量为 $m_{j,s},C_{j,s},m^G_{j,s},H_{j,s}$，累计精度为 $\tau_{j,s}$。则
$$
 \mathbb E\sup_{j,s}\|m_{j,s}-m^G_{j,s}\|^2+
 \mathbb E\sum_j\int_0^1
            \|(C_{j,s}-H_{j,s})B_j^{\mathsf T}\|_{\rm HS}^2\,ds
           \le C_{Q,T} d_R(T+1).                                   \tag{5}
$$
每步的布朗桥不提供额外的信号信息。事实上令 $L$ 为到当时的累计充分统计量，即完整步的 $B_i^{\mathsf T}Y_i$ 之和加 $B_j^{\mathsf T}Y_j(s)$。由[创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)，省略时刻下标，
$$
 d\big((I+A\tau)m-A L\big)
      =(I+A\tau)(C-H)B_j^{\mathsf T}
                         (dY_j(s)-B_j m\,ds).
$$
括号内为创新布朗增量，左侧是 $(I+A\tau)(m-m^G)$ 的增量。终值二阶矩由 (2) 的定量界控制。用 Doob 不等式和 Itô 等距，注意 $(I+A\tau)^{-1}=I-H\tau$ 的算子范数至多 $1+C_Q T$，即得 (5)。

## 线性外插和过去的记录

设 $J=u^{\mathsf T}U$ 为确定实读数，$\|u\|_2\le A_0$。允许 $u$ 依赖 $R$，例如固定光滑磁窗的实、虚部。只在过去 $x_1\le0$ 使用 (1)，即所有 $B_j$ 的其它列为零。写 $\mathcal L$ 为到全部过去自旋实坐标的闭线性包的投影，则
$$
            \|\mathbb E[J\mid\mathcal F]\|_2^2
                    \le\|\mathcal L J\|_2^2+o(1).                  \tag{6}
$$
确实 $u^{\mathsf T}Hu$ 对每一份实现的 $\tau$，都是相同精度的**固定线性**试验的最佳线性残差方差，故至少为 $\|J-\mathcal LJ\|_2^2$。用 (2) 及全方差公式即得。算法即使依赖先前资料选择新的线性组合也不能突破此界。

对[非线性预测差](../../large-charge/predictgap.md)的 $F_R$，若所用半径同时满足 (1) 的增长条件（即[整盒熵定理 (1)](entropy.md)）和该文的相邻放大比条件，则
$$
 \boxed{\qquad
    \sup_{\mathcal F}\ \|\mathbb E[F_R\mid\mathcal F]\|_2=o(1)
     \qquad}                                                        \tag{7}
$$
其中 $\mathcal F$ 为以上过去的试验，$T,Q$ 固定。原试验盒内不必装下 $F_R$ 的支撑。由该文 (4)，先按固定精度 $\eta$ 用有限个紧支磁窗逼近 $F_R$，扩大固定 $Q$ 包住全部测试，应用 (6) 并用 $\mathcal L F_R=0$，最后送 $\eta\to0$。实虚部可分别处理。

同理，由 (2)–(3)，给定同样记录后，$F_R$ 的条件律与方差为 $\mathbb E|F_R|^2$ 的中心圆高斯律在平均 $d_{\rm BL}$ 下的距离趋零。对固定逼近窗，由 (6) 和 (2) 知高斯预测均值的均方根至多 $O(\eta)+o(1)$。高斯条件协方差相对无条件协方差的损失半正定，每个对角元至多为相应过去的线性预测范数平方，即 $O(\eta^2)$。给条件高斯补这份独立噪声即可比较无条件高斯。再用均方逼近和方差连续性处理 $F_R$。

在原始自旋单位，(7) 允许测量矩阵的总精度至多 $T/X_R$。这与[带噪薄层](../mirror/window.md)读出预测差所需的充分精度 $A'/R$ 仍有距离。这里的两个半径条件须同时检查，不能仅因平方泡图比较失败就假定它们兼得。
