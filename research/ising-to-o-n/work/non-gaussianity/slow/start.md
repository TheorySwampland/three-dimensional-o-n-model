# 初始薄层上同时估计两份校正的低阶矩

**研究推导，待复核。** 给出[矩阵递进](../positive/controller.md#起点及公共停止)和[按间隙递进](../positive/ladder.md#起点和终止处的输入)中，$j<L$ 的起点估计。初始真实过去和目标薄层之间留有较宽的一段空带。本页对这批次数只用 $0\le g_0\le1$ 和最终筛选通过的条件概率至少一半。后一个条件允许最终事件读取未来自旋和报告。

## 结论

采用[初始累积量](../positive/remote.md)的球面模型、归一化 $Q=q/\sqrt Y$、零场 $\mu$、开关先验 $\nu$ 和实际历史。记 $E_0$ 为给定初始资料的条件期望，允许已知开关，初始资料和磁窗只用 $x\le0$ 的真自旋及独立噪声。所有信号位置在直径 $O(R)$ 的盒内，第一坐标落在长至多 $C vR$ 的一段中，且 $x\ge g$。取
$$
      R\ge n,\qquad v=n^{-a},\quad
      0<a<1,\qquad
      g\ge c R n^{-a_0},\qquad
      L=\lceil n^\kappa\rceil.
$$
先固定[形状权的参数](junction.md#参数) $A$，再选 $\kappa>0$ 相对 $a,A$ 足够小，取 $a_0=\kappa(A+1)$。$n$ 充分大。以下 $w(I)$ 为法向区间的相对宽度，按格点计至少为 $1/R$，无标号取一。下标 $I$ 只表示在任一指定槽上把第一坐标限在 $I$。

给任一事件 $G$，令 $\pi_0=E_0\mathbf1_G\ge1/2$，写 $E_0^G$ 为相应后验。用 $K_b^G,K_b^\mu$ 表 $Q$ 在两份律中的累积量，$T_0$ 是 $\log E_0^G e^{z\cdot Q}$ 在零点的三阶截断。取
$$
     W_r=\nabla^{\otimes r}e^{z\cdot Q-T_0(z)}\big|_{z=0},
       \qquad B_r^G=E_0^G W_r,\qquad
     \widetilde E_0 F=\pi_0^{-1}E_0[g_0 F],
                         \quad 0\le g_0\le1.
$$
对固定任意 $P>0$，除 $\nu$ 概率 $O_P(n^{-P})$ 的例外，同一份初始资料上对所有这些选择以及全部区间同时有
$$
 \boxed{\begin{aligned}
       \|(K_b^G-K_b^\mu)_I\|_{\rm HS}
                 &\le v^{0.13 b} w(I)^{0.01} &&(1\le b\le3),\\
       \|E_0[W_{r;I} W_{r;I}^*]\|_{S_4}^{1/2}
                 &\le v^{0.12 r} w(I)^{0.005} &&(1\le r\le L).
 \end{aligned}}                                                     \tag{1}
$$
第二式换成 $\widetilde E_0$ 或 $E_0^G$ 只须多乘 $\sqrt2$，也就得到 $\|(B_r^G)_I\|_{\rm HS}$ 的同样估计。以下先在二进区间上证明，任意区间可由固定数目个可比的二进区间覆盖。

## 单侧真面投影的高矩

写 $\mathcal P$ 为 $x\le0$ 的全部真自旋，
$$
     V(z)=\log\mu e^{z\cdot Q},\quad
       \mathcal A_r=\nabla^{\otimes r} e^{z\cdot Q-V(z)}\big|_{z=0},
                  \qquad Z_r=\mathbb E_\mu[\mathcal A_r\mid\mathcal P].
$$
对每个固定 $p\ge2$、$r\ge1$，
$$
      \sum_{\mathbf x:x_1\in I}\|Z_r(\mathbf x)\|_{p,\mu}^2
             \le (C_p r R/g)^{C r}v^{0.38r}
                                \min(1,w(I)/v),                    \tag{2}
$$
$C$ 绝对。这里及以后 $g$ 可先下调至不超过 $R$。$x_1$ 只表示第一枚位置的法向坐标。

先去掉标号。用[单侧 Appell 的平滑证明](fine.md#给单侧的-appell-表作平滑)，不取任何高频，大尺度取为 $R$，从一开始就在整盒位置上作估计。为明确幂次，取
$$
       N_*=\lceil C_* p^2 r^2 R/g\rceil,\qquad
       M=\lceil N_*^{1000}\rceil,\qquad \theta=10^{-6}.
$$
在[用镜像付平滑误差](fine.md#平滑误差与镜像自身)中，取平滑阶数 $K=\lceil C_\theta p r\rceil$。按[矩阶依赖](stratum.md#矩阶依赖)的计算，Lagrange 常数若使用 $(CK)^K$，则在与 $2p$ 阶界插值后只用 $N_*^{C r}$；保留的平滑幂仍可任意预给为 $(s_i/R)^{C_0 r}$，取 $C_\theta$ 足够大即可。容量、截幅和分拆常数也都只用 $N_*^{C r}$。
因此每一张固定位置表先得上界
$$
       \|Z_r(\mathbf x)\|_{p,\mu}^2
           \le N_*^{Cr} (B(R)^2/Y)^r W_*^2
           =N_*^{Cr}R^{-3r} W_*^2 ,
$$
$W_*$ 为[一枚的代价](../positive/branching.md#一枚的代价)中的最大费用，未更新及已退出在同一表上计两次。这里不必作外部消矩。用到 $V_i=M^{11}s_i(R/s_i)^\theta\le g/M^9$ 为止，$s_i=M^i$，末层与 $R$ 的尺度比至多损失 $M^C$。

在[位置计费](fine.md#格盒内)中增添每个标签第一坐标减去薄层一端的仿射行，所得秩记 $r_*$。完全按[薄层体积](../positive/bulk.md#薄层体积)对秩计费。在 $V_i\ge C vR$ 的层，$r$ 个法向坐标都已指定，其余在两根切向及和、差四向取伙伴。每个被要求取伙伴的稳定小簇中仍有一枚代表，这里由[单侧近对不变量](fine.md#合并)保证。四向的伙伴分属不同簇，随机排列至少给 $7/5$ 维附加秩。所以记该层的簇秩、大簇数及取伙伴簇数为 $c_i,h_i,b_i$，有
$$
    r_*(V_i)\ge r+2c_i+1.4 b_i,\qquad
         2\rho(c_i+h_i+b_i)+0.39r\le0.999 r_*(V_i).
$$
其它各层仍用原九向计数。提前结束的分支在后来的层不收费用，也可用上式取 $b_i=0$。按[逐层计费](../positive/rankgraph.md#逐层计费)合计，和[薄层 (3)](../positive/bulk.md#薄层体积)一样得到
$$
     2\log W_*+0.38 r\log(1/v)
             \le (1-10^{-4})\int_1^R r_*(z)\frac{dz}{z}
                                        +Cr\log M .
$$
遗漏的末端对数长度已在 $C\log M$ 内，故即使没有可用的薄层计费层也成立。现在按[位置表](../positive/rankgraph.md#位置表)求和即得 (2) 的无标号版本。

在 $w(I)<v$ 时，将整表沿法向共同向后移动 $0,\ldots,\lfloor vR\rfloor$。因为 $a_0<a$，每一份仍在空带至少 $g/2$、厚度至多 $(C+1)vR$ 的薄层内。由真面上的转移收缩，移前每个 $p$ 阶范数不超过移后的。固定移后的表，原来的第一槽在 $I$ 内只有 $Cw(I)R$ 种可能移量。按所有移量取平均即得 (2)。

## 初始资料下的两份表

选 $\kappa$ 充分小，使得对任意固定的 $p$ 和充分大的 $n$，(2) 在 $r\le2L$ 时开平方后至多为
$$
                    v^{0.185r}\min(1,w(I)/v)^{1/2}.
$$
确实只须 $C(\kappa+a_0)\ll a$。给出 $\mathcal P$ 后实际历史和开关不再改变前方预测。故 $E_0\mathcal A_r=E_0 Z_r$。用 Minkowski、先验密度和条件 Jensen，初始张量范数的任意固定概率矩仍有上述界乘固定常数。将区间因子换为 $w(I)^{0.02}$，至多多付 $v^{-0.02}$。按任意充分高固定矩及各档 $O(1/w)$ 份区间取并，除 $O_P(n^{-P})$ 概率外，
$$
                     \|(E_0\mathcal A_r)_I\|_{\rm HS}
                          \le v^{0.16r}w(I)^{0.02}
                               \qquad(1\le r\le2L).                \tag{3}
$$

对零场 $b=2,3$ 的任一单槽对余槽展开，由[低阶薄层 (5)](../positive/bulk.md#低阶核)及[平移给出的四次迹](translate.md#低阶核及筛选后的中心)，
$$
       \|K_{b;I}^\mu\|_{S_4}
            \le C\min(v^{a_b},w(I)^{1/4})
            \le C v^{0.20b}w(I)^{0.02},
                \qquad a_2=0.49,\quad a_3=0.99 .
$$
$r\ge4$ 则用[薄层平方和 (1)](../positive/bulk.md#结论)并同时平移所有标签，
$$
       \|K_{r;I}^\mu\|_{\rm HS}
                  \le(Cr)^{Cr}v^{0.19r}\min(1,w(I)/v)^{1/2}
                  \le v^{0.17r}w(I)^{0.02}
                                    \qquad(4\le r\le2L).           \tag{4}
$$
这里又可缩小 $\kappa$。记 $\mathcal A(z)=e^{z\cdot Q-V(z)}$，则
$$
       E_0[\mathcal A(z)\mathcal A(w)]
          = E_0[\mathcal A(z+w)]
               \exp\{V(z+w)-V(z)-V(w)\}.
$$
各列分别取 $r$ 及 $l$ 次导数。指数中的每一块都跨两列，二、三阶块按四阶 Schatten 范数估计，四阶起按 Hilbert–Schmidt 范数。余下的一张表直接用 (3)，其任意展开的四阶 Schatten 范数由平方和支配。
固定分拆以后，矩阵是这些因子的张量积再分别排列行和列，故范数相乘。一枚指定标号始终在这些因子之一。选择数至多 $(2L)^{r+l}$，因而有
$$
              \big\|E_0[\mathcal A_{r;I}\mathcal A_l^*]\big\|_{S_4}
                    \le v^{0.15(r+l)}w(I)^{0.02}
                      \qquad(1\le r,\ 0\le l,\ r+l\le2L).          \tag{5}
$$
将第二列也限制到一个区间不会增大这个上界。

## 允许筛选

由 $\pi_0\ge1/2$ 及 Cauchy，在任一单位方向 $T$ 有
$$
            |E_0^G[\langle T,\mathcal A_{r;I}\rangle]|^2
                \le2\,\|E_0[\mathcal A_{r;I}\mathcal A_{r;I}^*]\|_{\rm op}.
$$
由 (5)，前三阶的左边对 $T$ 取上确界再开根，至多为 $\sqrt2 v^{0.15r}w(I)^{0.01}$。在
$$
              \log E_0^G e^{z\cdot Q}-V(z)
                                =\log E_0^G\mathcal A(z)
$$
取头三阶导数并按张量积展开，即得 (1) 第一行。整个计算没有为 $G$ 相对于初始资料要求任何条件独立。

最后用
$$
       E_0[e^{z\cdot Q-T_0(z)} e^{w\cdot Q-T_0(w)}]
              = E_0[\mathcal A(z)\mathcal A(w)]
                    e^{V(z)-T_0(z)}e^{V(w)-T_0(w)} .
$$
两份指数的导数只用 (1) 第一行及 (4) 的平方和。给定两列后，落在这两个因子上的槽只把相应向量张量到原矩阵的两侧。
余下的矩阵由 (5) 控制，哪怕余槽只在一列或两列全空也可用。指定一枚标号在其中任一份上可得 $w(I)^{0.01}$。取两列各 $r$ 次导数，所有项合计方式数的 $(Cr)^{Cr}$ 由 $v^{0.01(2r)}$ 支付。开平方即得 (1) 第二行。

## 合计阶数

取 $d_2=a/100,d_3=a/80,d_4=a/60$，$0<\delta\le10^{-5}$，$\gamma<\kappa/100$，$u=n^{-\gamma}$，$v_0=u/4$。令
$$
                  a_r=n^{-d_4}\sqrt{r!}\,u^r .
$$
则 (1) 直接给
$$
             \sum_{4\le r<L}
                    \frac{\|(B_r^G)_I\|_{\rm HS}}{a_r}
                                \le n^{-a/10} w(I)^\delta .
$$
二、三阶初值的零场核部分可先逐项取绝对值，再使用上面相同的四次迹估计。余项先取绝对值不改变 (1) 第一行的 Hilbert–Schmidt 界。

在[起点的 Gram 矩阵](../positive/controller.md#起点及公共停止)中，$1\le r<L$ 的各份对角块，将 $S_4$ 范数开平方后按阶相加至多
$$
              \sqrt2\sum_{1\le r<L}
                 \frac{v^{0.12r}w(I)^{0.005}}{\sqrt{r!}\,v_0^r}
                        \le n^{-a/10}w(I)^\delta .
$$
这里二进位置权及另附的终点指标仅相当于收缩。无标号时还要加至多 $\sqrt2$ 的零阶。对高阶起点合并[终止处的同一估计](junction.md#起始表)，交叉块仍由整个初始矩阵的半正定性控制。
高阶这一步使用[递减保留权 (1)](../positive/companion.md#保留过程)的 $g_0\le2\Pr(\zeta_b=1\mid\mathcal D,\mathcal Y_0)$，可直接把相应的 $\zeta_b$ 作高阶证明中的权。每份阶数对角块控制的是从该阶位置空间到同一个条件 $L^2$ 的算子八阶 Schatten 范数，故三角不等式给出的总和正是全矩阵所需的上界。这样就有初始全阶矩阵条件。这里 $\pi_0\ge1/2$ 的失败概率由[整段筛选](../positive/companion.md#保留过程)另行支付。
