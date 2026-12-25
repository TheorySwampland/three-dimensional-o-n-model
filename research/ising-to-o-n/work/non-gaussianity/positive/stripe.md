# 一份等厚区域内粗格协方差的算子增量

**研究推导，待复核。** 对[辅助观测](pilot.md)需要估计的协方差，这里先在受各切向距离行和限制的一份时钟下估计它的增长。所有原始位置仍逐点观测。两个协方差标签都先在同一尺度上平均。下述估计不处理其中一枚标签比另一枚深得多的情形，也没有验证辅助观测内全部格胞的逆速率限制。

## 结论

取[两开关的先验](../cascade/switch.md#两个相反方向的开关)，$N=3,4$，测量区域及其固定加厚与磁窗之间留有固定比例的坐标空带。也可取没有开关的零场先验。采用[偶周期磁化率端点](../../continuity/endpoint.md)，令 $R$ 为二进半径，假设
$$
     b_l\le C_0 b_R(R/l)^\rho,\quad 1\le l\le R,\qquad
     1<\rho<3/2,\qquad e=3-2\rho,\quad Y=R^3 b_R^2 .
$$
取边长 $W$ 的一层格胞 $B_j$，第一坐标相同的区间，横向按正方格排列，记
$$
      n=R/W\ge2,\qquad M=W^3,\qquad B=b_R n^\rho,\qquad
      X_j=(MB)^{-1}\sum_{i\in B_j} q_i .
$$
其中 $q_i$ 是第一块的平方振幅减去该块维数占比，$M B^2=Y n^{-e}$。格胞数至多 $C n^2$。活动位置的法向坐标在同一格胞层的 $CW$ 加厚内，横向及全部格胞都在直径 $CR$ 的区域内。

以 $[a,b]$ 表这批活动位置所用的报告时段，允许此前已有任意逐点振幅的可预测布朗报告。记 $E_s$ 为报告后验期望，
$$
         C_{ij}(s)=\operatorname{Cov}_s(q_i,X_j),\qquad
              H_s=\operatorname{Cov}_s(X,X).
$$
$C_{ij}$ 中第一个指标是原始位置，第二个指标是整座格胞。记 $d(i,j)$ 为横向最大模距离除以 $W$ 后下截一，距离量到格胞中心。记 $A_u(i)=\{j:u\le d(i,j)<2u\}$，其中 $u\ge1$ 取二的幂。设 $\chi_i(s)$ 是确定的非负函数，$\int_a^b\chi_i(s)\,ds\le1$。实际精度速率 $\lambda_i(s)$ 满足，对每个 $u$，
$$
 \boxed{\qquad
     \lambda_i(s)\sum_{j\in A_u(i)} C_{ij}(s)
                   \le \frac{\tau}{Y}\,\chi_i(s) B u^{e-1},
                 \qquad 0<\tau\le1.
       \qquad}                                                       \tag{1}
$$
$\chi_i=0$ 时令 $\lambda_i=0$，也允许完全不测有些点。

令
$$
                     \zeta(e)=\frac{2(e+2)}{4-e}.
$$
对任意 $\eta>0$，
$$
 \boxed{\qquad
  \mathbb E\sup_{a\le s\le b}
       \lambda_{\max}(H_s-H_a)
          \le C_\eta\sqrt\tau\, n^{(\zeta(e)-e)/2+\eta}
                              + C_\eta n^{-10}.
        \qquad}                                                      \tag{2}
$$
常数不依赖 $R,W$ 或已有报告。特别地，若
$$
                 e>(5-\sqrt{13})/3 ,
$$
则 $\zeta(e)<3e$，故 (2) 的右端为 $o(n^e)$。相应地，原格点协方差压到格胞常数子空间，除以 $Y$ 后的正向算子增量期望有严格的 $n$ 负幂。确实该归一化的矩阵就是 $n^{-e}H_s$。

## 先验量和逆速率

由[初始四张量的反射](../discovery/tilt/pair.md#点对选择)及[二荷包络](../twoplane/envelope.md#分离多点)，
$$
  0\le\operatorname{Cov}_0(q_i,q_k)
         \le C b_R^2\left(\frac R{1+|i-k|_\infty}\right)^{2\rho}.
$$
这里下标零取全部报告开始以前。上述反射只要空带中的镜面及磁倾斜的二阶范数界。$i=k$ 时用有界性，$b_R R^\rho$ 有正下界。$u$ 有界时由 $2\rho<3$ 先在一座格胞内求和，$u$ 大时直接用距离下界，故
$$
              \sum_{j\in A_u(i)} C_{ij}(0)\lesssim B u^{e-1}.
                                                                    \tag{3}
$$
全部报告后验仍有格条件，故各 $C_{ij}$ 非负且为超鞅，漂移是两份非负的协方差乘积的负和。因此一份可用的速率是
$$
   \lambda_i(s)=\frac{\tau\chi_i(s)}{Y}
       \left(1+\sum_{u}
          \frac{\sum_{j\in A_u(i)} C_{ij}(s)}{B u^{e-1}}\right)^{-1}.
$$
在 $\chi_i(s)>0$ 处有 $\mathbb E[\chi_i(s)/\lambda_i(s)]\lesssim
 (Y/\tau)\log(2n)$。这只控制一份确定位置、时刻的期望。

记
$$
      Q(D)=\frac1{MB}\sum_{i\in D} q_i .
$$
若 $D$ 在法向厚度 $CW$、横向宽度 $uW$ 的区域内，$u\ge1$，则
$$
                  \|Q(D)\|_p\le C_p u,\qquad p\ge2.                 \tag{4}
$$
在零场由[薄层线性矩](../slow/axisbound.md#结论)即可，因为平方核行和至多 $CMB^2$，点数至多 $CMu^2$。转到开关先验只用磁倾斜的二阶范数。特别单座格胞的 $X_j$ 有全部固定阶矩。

## 不同时刻的一组正协方差

对活动位置的确定子集 $D$ 和格胞编号的确定子集 $E$，假设 $D$ 在横向宽度 $C u W$ 的范围内，$E$ 在横向宽度 $C v W$ 的范围内。则
$$
   \left\|\int_a^b\sum_{i\in D}\chi_i(s)\sum_{k\in E} C_{ik}(s)\,ds
     \right\|_p
                       \le C_p MB u v,\qquad 1<p<\infty .            \tag{5}
$$
特别是每个位置只在自己所属的一张面上读取时，也无须在右边乘面数。

事实上写 $D_{ik}(s)$ 为 $C_{ik}$ 从 $a$ 起累加的负漂移的相反数。它非负且不减。令 $L_{ik}=C_{ik}(b)+D_{ik}(b)$。则 $C_{ik}(s)\le E_s L_{ik}$。先对
$\sum_{i\in D,k\in E} L_{ik}$ 作估计。首项是 $\sum_{i\in D}q_i$ 与 $\sum_{k\in E}X_k$ 的末时协方差，按条件 Cauchy 及 (4)，其 $p$ 阶范数至多 $C_p MBuv$。第二项为两份读数的预测鞅在 $[a,b]$ 上的交叉变差，由 Cauchy、鞅平方函数及 (4) 仍有相同上界。对任意非负终端测试 $F$，(5) 左边范数内的积分乘 $F$ 取期望，至多为
$$
                  \mathbb E\left[
                       \sup_{a\le s\le b}E_s F
                            \sum_{i\in D,k\in E} L_{ik}\right].
$$
这里按每个 $i$ 使用 $\int_a^b\chi_i\le1$。用 Doob 及对偶即得 (5)。

## 一项带号积分

为在交换公式中截断，先记录另一个不同时刻的求和。对任何实函数 $F,G$，只要 $\|F\|_2+\|G\|_4\le L$，有
$$
   \left|\mathbb E\int_a^b\sum_i\chi_i(s)E_s[q_i F]E_s G\,ds\right|
                            \le C L^2 MB n^3 .                      \tag{6}
$$
事实上令 $M_s=E_s G$，只须估计 $\int M_s\sum_i\chi_i(s)q_i\,ds$ 的二阶范数。用一份确定测度 $\sum_i\chi_i(s)ds$ 连续二分时间，按左端取近似值。可先给这份测度加一份总量一的正均匀测度，故最大时间间距趋零。在第 $k$ 层的任一段 $J$，令 $\omega_i=\int_J\chi_i$，则 $0\le\omega_i\le1$，$\sum\omega_i\lesssim M n^2 2^{-k}$。有
$$
        \left\|\sum_i\omega_i q_i\right\|_4
              \lesssim MB n^3\, 2^{-k(1/2+e/6)} .
$$
这是[任意集线性矩](../slow/axisbound.md#结论)的一个直接推论。若 $m=\sum_i\omega_i$，对任意不超过一且总和不超过 $m$ 的权，按距离求和有 $\sup_i\sum_j B^2 (W/(1+|i-j|))^{2\rho}\omega_j\lesssim B^2 W^{2\rho} m^{e/3}$。该页的正权矩证明可直接保留权。也可将 $\omega$ 写成至多 $\lceil m\rceil$ 个点的指示的凸组合，对每一项用该页的结论，得到 $C B W^\rho m^{1/2+e/6}$。这里 $m\ge1$ 时用 $\lceil m\rceil\le2m$，否则直接用单点有界性和 $B W^\rho\gtrsim1$。换到开关先验仍然成立。

第 $k$ 层到第 $k+1$ 层的左端近似之差，等于各父段左半的 $M_s$ 增量与右半的信号积分的乘积之和。逐样本 Cauchy 以后，前者平方和开根的四阶范数由离散鞅平方函数界至多 $C L$，后者至多 $C MBn^3\, 2^{-ke/6}$。用 Hölder 后按层求和，连同整段左端项，即得 (6)。在每份有限实验中用连续版本的 $M_s$ 和有界信号可传到积分。

## 截断三阶量

记 $K_{i,j,k}(s)=\operatorname{cum}_s(q_i,X_j,X_k)$。取固定 $0<\epsilon<\eta/10$，将 $K$ 写成对 $j,k$ 对称的 $L+E$，使
$$
 \begin{aligned}
    |L_{i,j,k}|&\le 2 n^\epsilon \min(C_{ij},C_{ik}),\\
    \mathbb E\int_a^b\sum_{i,j,k}\lambda_i |E_{i,j,k}|^2\,ds
                &\le C_{\epsilon,A}\tau n^{-A}
                               \quad(A>0).
 \end{aligned}                                                       \tag{7}
$$
其中 $L$ 只在满足首行时等于 $K$，否则为零。

确实取当前后验的两份独立样本，第二份加星号。写 $\Delta F=F-F^*$，$F^+=F+F^*-2E_sF$。令
$$
         Z_{ij}=\tfrac12 E_s[\Delta q_i\,\Delta X_j\mid\mathcal U],
$$
其中 $\mathcal U$ 是各原始位置的逐点无序对。由[交换符号的正关联](../discovery/plane.md#一枚新点的预测)，$Z_{ij}\ge0$，且 $E_s Z_{ij}=C_{ij}$。$X_k^+$ 由这批无序对可读，故 $K_{i,j,k}=E_s[Z_{ij} X_k^+]$。在 $|K|>2n^\epsilon C_{ij}$ 时，取 $l$ 为任一正整数，按 $|X_k^+|\le n^\epsilon$ 分开，用 Cauchy 得
$$
    |K|^2\le4 n^{-\epsilon(2l-2)} C_{ij}
                                      E_s[Z_{ij}(X_k^+)^{2l}].
$$
由 (1) 有 $\lambda_i C_{ij}\le(\tau/Y)\chi_i B$，因为 $e<1$。又
$$
    \mathbb E\int_a^b\sum_i\chi_i(s)E_s[Z_{ij}(X_k^+)^{2l}]\,ds
                            \le C_l MB n^3 .
$$
在左边先把 $Z_{ij}$ 换回两个差的乘积的一半。展开 $X_k^+$，每一项都可写成 $E_s[q_i F]$ 乘若干个 $E_s G_j$，其中 $F,G_j$ 是 $X_j,X_k$ 的固定次幂的乘积。对后面若干项的乘积用 (6) 的同一证明，只需对相邻时刻的乘积之差逐个作差。具体地，该乘积的离散增量平方和开根按三角至多为各因子自己的增量平方和开根乘其余因子的时间极大值之和。所需固定高矩由 (4)、Doob 及鞅平方函数估计一致控制。故这份求和估计成立。交换 $j,k$ 后同理。因 $M B^2/Y=n^{-e}$ 且 $(j,k)$ 只有 $O(n^4)$ 对，取 $l$ 充分大即得 (7)。

## 两种切向距离

把 $L$ 按 $j\in A_u(i),\ k\in A_v(i)$ 截为 $L^{uv}$，以下暂略 $s$。考虑
$$
          T^{uv}_{(s,i,k),j}=\sqrt{\lambda_i}\,L^{uv}_{i,j,k},
$$
行按 $ds$ 乘计数。对任一欧氏单位向量 $x$，由逐行 Cauchy，
$$
 \begin{aligned}
     \|T^{uv}x\|^2
       &\le\int_a^b\sum_{i,k}\lambda_i
             \left(\sum_j|L^{uv}_{i,j,k}|\right)
             \left(\sum_j |L^{uv}_{i,j,k}|x_j^2\right) ds\\
       &\le C n^\epsilon\frac{\tau}{Y} B u^{e-1}
             \max_j\int_a^b\sum_{i,k}\chi_i(s)|L^{uv}_{i,j,k}|\,ds .
 \end{aligned}                                                       \tag{8}
$$
这里用 (1)、(7)。对最后一项可分别使用下列三种估计，所列数量都已经除去 $C n^\epsilon MB$。

* 用 $C_{ik}$，不再限制 $i$ 相对 $j$ 的位置。由 (3)、超鞅性以及全部活动位置至多 $CMn^2$ 个，所得公共上界的均值至多 $n^2 v^{e-1}$。
* 用 $C_{ij}$，对 $k$ 直接计数。固定 $j$，$i$ 在横向宽度 $C uW$ 内，$k$ 有至多 $C v^2$ 个。由 (5) 取 $E=\{j\}$，得到任意固定 $p$ 阶范数至多 $C_p u v^2$。
* 在 $u\le v$ 时也可用 $C_{ik}$，保留 $i$ 相对 $j$ 的位置限制。$i,k$ 这时分别在以 $j$ 为中心、宽度 $C uW,C vW$ 的范围内。(5) 给任意固定 $p$ 阶范数至多 $C_p u v$。

后两种按 $j$ 取最大时，取 $p>2/\epsilon$ 至多再付 $C_p n^\epsilon$。由 (8) 及 $M B^2/Y=n^{-e}$，
$$
   \mathbb E\|T^{uv}\|_{\rm op}^2
       \le C_\epsilon\tau n^{-e+3\epsilon} u^{e-1}
           \begin{cases}
                \min(n^2 v^{e-1}, u v), &u\le v,\\
                \min(n^2 v^{e-1}, u v^2), &u>v .
           \end{cases}                                              \tag{9}
$$

取两项最小值时，在第一行给前项权重 $e$、后项权重 $1-e$ 作几何平均。乘上 $u^{e-1}$ 后得
$n^{2e}v^{(1-e)^2}\lesssim n^{1+e^2}$。在第二行取前项权重
$\theta=(e+2)/(4-e)$，得到
$n^{2\theta}(u/v)^{e-\theta}\le n^{2\theta}$。因为
$1+e^2\le 2\theta=\zeta(e)$，两种都可用同一指数。$O(\log^2(2n))$ 个距离对在算子范数中相加，用 (7) 上控误差的 Hilbert–Schmidt 范数。因 $K$ 对 $j,k$ 对称，最终得到
$$
   \mathbb E\left\|
      \int_a^b\sum_i\lambda_i K_i^2\,ds
                  \right\|_{\rm op}
               \le C_\epsilon\tau n^{\zeta(e)-e+5\epsilon},
       \qquad K_i=(K_{i,j,k})_{j,k}.                                \tag{10}
$$

## 从平方和到协方差增量

协方差矩阵的连续鞅部分是从零开始的
$J_t=\int_a^t\sum_i\sqrt{\lambda_i} K_i\,dB_i$，其中 $B_i$ 为报告创新。余下漂移为 $-\sum_i\lambda_i (C_{ij})_j(C_{ik})_k^*$，半负定。记
$Q_t=\int_a^t\sum_i\lambda_i K_i^2\,ds$，矩阵维数为 $m$。对 $a_0,v>0$ 有
$$
     \Pr\{\sup_t\lambda_{\max}(J_t)>a_0\}
       \le m\,e^{-a_0^2/(2v)}+\Pr(\|Q_b\|_{\rm op}>v).
$$
为完整起见，对 $\alpha>0$，$\operatorname{tr}\exp(\alpha J_t-\alpha^2 Q_t/2)$ 是非负超鞅。事实上实对称矩阵上的 $\operatorname{tr}\exp L$ 沿 $A$ 的二阶导数等于
$\int_0^1\operatorname{tr}(e^{sL} A e^{(1-s)L} A)\,ds$，在 $L$ 的本征基中按加权算术几何平均逐项至多 $\operatorname{tr}(e^L A^2)$。代入 Itô 公式后漂移非正。故在首次达到 $a_0$ 处取 $\alpha=a_0/v$ 就得概率界。

置 $D^2=\mathbb E\|Q_b\|_{\rm op}$。当 $D>0$ 时，取 $a_0=D\sqrt{2\log(\mathrm e m)}\,x$，$v=D^2 x^{3/2}$，$x\ge1$。右边至多 $e^{-\sqrt x}+x^{-3/2}$，故期望至多 $C D\sqrt{\log(\mathrm e m)}$。$D=0$ 时鞅为零。由 (10) 取 $\epsilon$ 充分小即得 (2)。

在[格胞常数的辅助时钟](pilot.md#一份可预测的速率)中，为保持 (1) 可以再减速，但逆速率的代价须同时对**全部**格胞可控。这里只由 (3) 获得每个确定位置的逆速率期望。因此 (2) 尚不能代替该页的成功条件。
