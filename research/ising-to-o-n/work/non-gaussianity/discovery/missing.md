# 被短报告少读的点必须承担无界的补充精度

**研究推导，待复核。** 四分量，W 和[平衡场](../symmetric/fisher.md)的可积纪录。下文还给出一个一般的报告比较。先在格子取极限，再令纵场强度 $t\to\infty$。各时间和精度可以是任意预定的 $t$ 的严格正函数。

## 少读的总量

磁窗 $f$ 支在固定实心盒 $I$ 内部，$G(f,f)=1$。取一枚严格正于 $\overline I$ 的光滑窗 $h$，只在 $I$ 内取
$$
       w_i=\frac{h(i/R)}{t m_R},\qquad
       H=\sum_{i\in I}w_iq_i,\qquad r_i=|I_R|w_i^2
                                  \asymp\frac1{t^2Y_R}.
$$
$I_R$ 指盒内格点集，$q_i$ 为第一块平方振幅减去一半。$\limsup_R\mathbb E H^2$ 对 $t\ge1$ 一致有界。确实 $\mathbb E q_i=0$，有场二点逐项非负，可用非负光滑大窗包住指标，再由[场下协方差](../longitudinal/variance.md#只需单个颜色平面上的连通式)。这里的 $h$ 无须选择成平衡场磁化的特定预测窗。

给定 $T=T(t)$ 与 $\tau=\tau(t)$，$0<\tau<T$，$T\downarrow0,\ \tau/T\to0$。取任意 $b=b(t)\to\infty$，满足 $b=O(\log t)$ 且 $b=o(\log(1/T))$。用 $\delta=1$ 运行[方差控制 (1)](budget.md#一次分配)至 $T$，写
$$
          u_i=\int_0^T\lambda_i(s)\,ds,\qquad
          I_-=\{i:u_i<\tau r_i\},\qquad
           L=\sum_i(\tau r_i-u_i)_+ .
$$
则在两重极限下依概率
$$
       \boxed{\qquad
          |I_-|/|I_R|\to0,\qquad
            L/b\longrightarrow\infty,\qquad
          \frac{|I_-|}{t^2Y_R b/\tau}\longrightarrow\infty .
       \qquad}                                                       \tag{1}
$$
例如 $T=e^{-t}$ 时，$\tau$ 可为 $e^{-t^2}$，并可取 $b=\log t$。这三项对同一个实验成立。给定 $t$ 后先送格距是重要的，这里没有把 $\tau$ 换成依赖格距的任意小数。

首式直接由逆精度预算。对 $i\in I_-$，有
$$
       \frac{w_i^2}{r_i}\le\frac{\tau}{T^2}
                                   \int_0^T\frac{w_i^2}{\lambda_i(s)}ds .
$$
按所有位置求和再取均值，上界为 $(1+\operatorname{Var}H)\tau/T$。末式由中式和 $L\lesssim\tau |I_-|/(t^2 Y_R)$。下面证明中式。

## 把确定报告装入补齐的历史

可先取任意有界信号及任意可预测的逐点高斯观测速率，给定信号后由独立标准布朗运动驱动。令 $u_i$ 为终时的实际累计精度，$d_i$ 为要比较的确定精度。对每个点只使用累计精度在 $d_i$ 以内的真实报告增量。短缺 $b_i=(d_i-u_i)_+$ 的点，在终时再独立补读一项均值 $b_iq_i$、方差 $b_i$ 的增量。

由这些资料可以取得精度恰好为 $d_i$ 的确定性逐点报告。事实上把每点保留及补读的增量相加，信号部分恰为 $d_i q_i$，噪声部分给定信号后是连续鞅的终值，其最终协变差矩阵为确定的 $\operatorname{diag}(d_i)$。最后一次正态增量也可以用一个新的单位时间段积分。对每个固定线性组合用指数鞅，因协变差有确定上界，终值恰有指定高斯律。故不需要假设在依赖已读记录的随机终时还能抽取普通的条件布朗桥。

## 有界花费时只能恢复小球概率允许的信息

设给定原图和全部历史后要预测的实向量为 $V$，它是原图量。这里取任意固定维数 $l$。写 $\mathcal A$ 为补读前历史，$L=\sum b_i$。若原历史到原图的最大相关平方至多 $T$，$|q_i|\le1$，则对任何利用原历史和补读增量的估计 $\widetilde V$，任何 $a,K>0$，
$$
   \Pr\{L\le K,\ |\widetilde V-V|_\infty\le a\}
     \le e^{K/2}
            \left(\mathbb E\sup_x
                    \Pr\{|V-x|_\infty\le a\mid\mathcal A\}\right)^{1/2}.
                                                                    \tag{2}
$$
给定原图与历史，将新增的标准化增量先换成纯噪声，其似然平方积分至多 $e^L$。在纯噪声下，估计给定 $\mathcal A$ 后和 $V$ 独立，故 Cauchy 给 (2)。

对一般的最大相关上界，可以按边长 $a$ 的半开方格把 $V$ 全空间分割。若格胞概率为 $p_j$，其后验为 $\widehat p_j$，则
$$
               \mathbb E\sum_j|\widehat p_j-p_j|^2\le T .
$$
所以 (2) 括号内部至多 $4^l(\sup_j p_j+\sqrt T)$。这一估计也适用于额外加入与原图独立的随机种子。

## 固定数量的磁窗

取 $V$ 为 $l$ 枚固定的光滑磁窗在 $A$ 轴上的中心化读数，窗支在 $I$ 内，令极限磁协方差矩阵正定。例如取 $l$ 个线性无关的光滑窗，非零正质量的 Yukawa 混合严格正定。由 W 及固定纵场下的磁指数极限，$V$ 的格距极限对每个 $t$ 都为同一份非退化高斯。因此 $\limsup_R\sup_j p_j\le C_l a^l$，先固定 $a$ 和 $t$。由[四分量同时恢复 (6)](../symmetric/fisher.md#四分量时同时恢复多种磁窗)，在确定精度 $d_i=\tau r_i$ 下可以取 $\limsup_R\mathbb E|\widetilde V-V|^2\le C_l/t^2$。这里用 $r_i\gtrsim1/(t^2Y_R)$，该固定正剂量允许依赖于 $t$。取 $a=t^{-1/2}$，(2) 给
$$
        \limsup_R\Pr\{L\le K\}
                  \le C_l/t+C_l e^{K/2}
                                      (t^{-l/2}+\sqrt T)^{1/2}.       \tag{3}
$$
取任意固定 $M>0$，令 $K=M b$，然后选充分大的固定 $l$，则右边趋零，得到 (1)。若 $\log(1/T)=O(\log t)$，令 $K=c\log(1/T)$ 及 $0<c<1/2$，同样得到右边趋零。
