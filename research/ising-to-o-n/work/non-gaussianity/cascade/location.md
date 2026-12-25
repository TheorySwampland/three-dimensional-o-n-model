# 只取位置，不报告总数或颜色

**研究推导，待复核。** 在[单枚二值签](binary.md)中可以连每枚签的符号也去掉，代价是位置从振幅比例抽取。在每座固定盒子里，独立抽取位置的次数甚至可以预先固定。这一观测在盒内对振幅作共同倍乘时逐样本不变。换用指数抽样还可使它对共同加法不变。以下说明次数的量级和适用的空间分割。

## 确定个数的独立位置

取[二值签的格点设定](binary.md#W-下允许的读签数)，$N=3,4$，两块各至多二维，三维最近邻零场铁磁单位球面，偶周期磁化率端点 $\beta_*$，W 和可积二荷的纯牛顿平台。先送偶周期体积，再送格距。写
$$
     x_i=|P_A s_i|^2,\qquad p=\dim A/N,\qquad
             n=R^3,\qquad b=b_R,\qquad Y=n b^2 .
$$
固定一个有界开盒，$I$ 是其中的格点。令 $\mathcal B$ 是 $I$ 的确定分割，允许随 $R$ 变动。可选 $\tau_R\downarrow0$ 充分慢。取下列任一 $\kappa$，
$$
                 x,\quad 1-x,\quad e^{u x}\qquad (u\ne0\text{ 固定}).
$$
对每个 $B\in\mathcal B$，令 $m_B=|B|$。给定原图后，只输出彼此独立的位置，第 $B$ 组的每个位置按
$$
               \Pr(J=i\mid x)=\frac{\kappa(x_i)}
                                {\sum_{j\in B}\kappa(x_j)}
                       \quad(i\in B) .                               \tag{1}
$$
不输出各处振幅，也不输出分母。取充分大的固定 $C_\kappa$，每组预设
$$
                        k_B=\lceil C_\kappa\tau_R m_B/Y\rceil
$$
个位置，有放回抽样。如果
$$
 \begin{aligned}
    &\frac{\tau_R}{Y}\sum_{B\in\mathcal B}
          \frac{\operatorname{Var}(\sum_{i\in B}x_i)}{m_B}\to0,\\
    &\frac{\tau_R\min_B m_B}
                     {Y(1+\log|\mathcal B|)}\to\infty ,
 \end{aligned}                                                       \tag{2}
$$
那么[确定小剂量的局部恢复](local.md#结论)中，从单块振幅报告恢复的全部磁平方测试仍可恢复。测试窗紧支于原开盒内部，可以跨越分割。总位置数为 $O_\kappa(\tau_R/b^2)$，因而是 $o(b^{-2})$。

例如只用一组就满足 (2)，亦可取任何固定有限批不退化小盒。在 $\kappa(x)=x$ 时，第 $B$ 组对任意共同乘法 $x_i\mapsto c_B x_i$ 不变。在 $\kappa(x)=e^{u x}$ 时，它对共同加法 $x_i\mapsto x_i+c_B$ 不变。这只是 (1) 的性质，不要求变换后的信号仍服从原图概率律。

## 先用每点独立计数

先固定其它报告，按[单点比较 (1)](binary.md#一个坐标的比较)，目标 $P$ 取定向以后的平滑磁平方。若给 $x=x_i$ 后出一枚参数为 $r\kappa(x)$ 的 Poisson 计数 $K$，$0<r\le1$，则
$$
 \begin{aligned}
   \operatorname{Var}\mathbb E[P\mid K]
     &\ge \frac{\operatorname{Cov}(P,K)^2}
                    {\operatorname{Var} K}\\
     &=\frac{r\,\operatorname{Cov}(P,\kappa(x))^2}
                       {\mathbb E\kappa(x)+r\operatorname{Var}\kappa(x)}
       \ \ge c_\kappa r\operatorname{Cov}(P,x)^2 .
 \end{aligned}
$$
确实 $\kappa$ 单调且导数绝对值有严格正下界。把导数下界乘 $x$，从适当定向的 $\kappa$ 中减去后仍递增。所用格条件与二值签相同。故取 $r=C'_\kappa\tau_R/Y$，逐个位置用独立计数替换同一高斯报告，解释方差不减。所有其余已给出的报告只乘逐点因子，因而可以重复。如此就得到独立计数的恢复。

## 去掉总数

令 $M_B=\sum_{i\in B}\kappa(x_i)$，$\bar\kappa=\mathbb E\kappa(x_i)>0$。给定 $x$，上述计数的等价取法是先抽各组独立总数 $\operatorname{Pois}(rM_B)$，再在每组按 (1) 独立抽相应多个位置。将总数改成与一切原图资料无关的独立 $\operatorname{Pois}(r m_B\bar\kappa)$，保留给定 $x$ 后的取点规则。原来联合律对改变后的联合律的相对熵至多
$$
      \sum_B \mathbb E\frac{r(M_B-m_B\bar\kappa)^2}{m_B\bar\kappa}
             \le C_\kappa r\sum_B\frac{\operatorname{Var}
                                      (\sum_{i\in B}x_i)}{m_B}.
$$
第一步用 $\log z\le z-1$ 计算两份 Poisson 律的相对熵。第二步用振幅的正关联，对两个不同位置将各自的递增函数以相同 Lipschitz 常数乘恒等函数作协方差上界，递减时同时变号即可。该估计对同一位置也成立。按 (2)，总变差趋零。

由 (2) 第二行和 Poisson 的指数矩，在改变后的取法下，若 $C_\kappa$ 足够大，则有某组总数超过预定 $k_B$ 的概率趋零。否则只取已给位置表的相应前缀即可模拟。联合律的总变差比较对有界测试和有界预测器给出均方误差的比较。要回到平滑磁平方，先截断目标并将预测器也截到相同区间，最后用磁窗固定高矩去掉截断。此处原图边缘没有改变。按[局部恢复](local.md#结论)的平滑极限次序，即得所称结论。

## 可以分成许多薄片

举例取单位方盒，把一条坐标轴分成宽度可比于 $hR$ 的各片，$1/R\le h\le1$。在[可积纪录](../polar/moment.md)的估计 $b_l\lesssim b(R/l)^\rho$ 下，$1<\rho<3/2$，一片内的最大二荷行和至多 $C Y h^{3-2\rho}$。确实在半径 $hR$ 内直接用球和，在更大的二进壳上用壳点数至多 $C hR\,l^2$，每项 $O(b^2(R/l)^{2\rho})$，求和即可。因此只需
$$
               \tau_R h^{2-2\rho}\to0,\qquad
               \frac{\tau_R h}{b^2(1+\log(1/h))}\to\infty .
$$
若只在先送格距、再选片数的意义下看 (2) 首行内部的和，在牛顿核下还可写成
$$
  \limsup_R \frac1Y\sum_{B\in\mathcal B}
               \frac{\operatorname{Var}(\sum_{i\in B}x_i)}{m_B}
                      \le C(1+\log(1/h)) .
$$
这里用二荷二点的 $G^2$ 极限以及可积纪录删除对角。每片中的牛顿平方核行积分，近处为 $O(h)$，远处按柱半径积分至多 $C h\log(1/h)$。这个末式不声称格点上的对数界对变化的 $h$ 一致。

## 下一枚位置的精确方差

固定此前的报告，记后验为 $\pi$，下一枚取点仍按 (1) 的某一组 $B$。假设 $\pi[1/M_B]<\infty$，在指数取点时自动成立。用
$$
       d\nu=\frac{M_B^{-1}}{\pi[1/M_B]}\,d\pi,\quad
       t_i=\nu[\kappa(x_i)],\quad T_B=\sum_{i\in B}t_i,\quad
       v_i=\operatorname{Cov}_\nu(P,\kappa(x_i)).
$$
$\pi,\nu$ 都保持格条件。每枚位置在似然中放入逐点因子再除以 $M_B$，而对不同点 $i,j\in B$，
$$
               \partial_i\partial_j(-\log M_B)
                    =\kappa'(x_i)\kappa'(x_j)/M_B^2\ge0 .
$$
所以递增目标下各 $v_i$ 同号。用 $\pi[J=i]=t_i/T_B$，读出位置 $i$ 以后 $P$ 的均值等于 $\nu[P]+v_i/t_i$，而之前为 $\nu[P]+(\sum v_j)/T_B$。故该步新解释方差为
$$
       \boxed{\qquad
          \sum_{i\in B}\frac{t_i}{T_B}
                \left(\frac{v_i}{t_i}-\frac{\sum_j v_j}{T_B}\right)^2 .
                \qquad}                                             \tag{3}
$$

例如取 $N=4$，只用一个固定盒，$\kappa=e^x$。非负非零紧支光滑窗 $w$ 给
$$
               P=(nb)^{-1}\sum_i w(i/R)(x_i-p).
$$
由[局部恢复的两块结论](local.md#分开两块)和[余核等式](../frequency/residual.md#等式)，可用位置表恢复这个 $P$，且 $\operatorname{Var}P$ 有正下界。因而把 (3) 取期望并对全部步求和，极限有正下界。相比之下，在初始先验，(3) 只有 $O(b^2)$。事实上 $\operatorname{Cov}_\pi(P,x_i)=O(b)$ 由二荷行和成立，换成 $e^{x_i}$ 仍是相同上界。初始 $\nu$ 相对于 $\pi$ 的密度减一在二阶范数是 $O(b)$，因为 $m_B/M_B$ 有界，且 $M_B/m_B$ 的标准差是 $O(b)$。用 $P$ 二阶有界及 $e^{x_i}$ 有界便能把协方差上界传给 $\nu$。初值乘总步数趋零，必须在读取过程中产生大的相对响应离差。
