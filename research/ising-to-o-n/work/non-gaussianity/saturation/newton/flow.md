# 横坐标报告下的磁四阶亏损恒等式

**研究推导，待复核。** 沿用[仿射磁源](affine.md)的零场记号。先只考虑连通有限图。所有 $R_i$ 几乎处处为正，因为给定 $Y$ 以后，圆周图的实际半径仍为正，沿任意正耦合路径的展开给严格正的二点。非连通时可以略去不通到 $f$ 的分量。

从零时开始只读横轴
$$
       dO_i=A_iY_i\,dt+dW_i .
$$
$W_i$ 是彼此独立并独立于自旋的标准布朗运动。$A_i$ 可为矩形矩阵，可按报告历史作可预测选择，先取有界及固定有限时长。记 $\mathcal F_t$ 为报告资料，帽子和 $\operatorname{Cov}_t$ 为给定该资料后所取。给定同一报告路径，似然中的参数为
$$
           o_i=\int_0^t A_i^\top dO_i,\qquad
             S_i=\int_0^t A_i^\top A_i\,ds .
$$
可先在纯噪声报告上给定规则，按每份 $Y$ 的指数似然改变测度。以下也允许有界报告停止时刻。

## 一个平方分解

对任意有界可预测向量 $k_i$，置
$$
    b_i=\int_0^t A_i^\top k_i\,ds,\quad
    h_i=f_i-\int_0^t k_i^\top dW_i
        =f_i-\int_0^t k_i^\top dO_i+b_i\cdot Y_i,\qquad L=R^\top h.
$$
$h$ 自身不要求由报告可测，右端的仿射系数由报告可测。$\operatorname{ran}S_i$ 包含 $b_i$，因为 $\ker S_i$ 中的向量几乎处处被 $A_i$ 消去。按[后验约束 (1)](affine.md#后验的约束)定义 $\mathcal D_t(h)$。有恒等式
$$
 \boxed{\quad
  \delta+\operatorname{Var}(\widehat L)=
    \mathbb E\mathcal D_t(h)
     +\mathbb E\sum_i I_i
          \min_{v\in\mathbb R^{N-2}}\int_0^t |k_i-A_i v|^2 ds .
               \quad}                                               \tag{1}
$$
在停止时刻也用相同的式子。最小化在每条样本路径的整个已读区间上取一个常数 $v$，无须可预测。积分外的 $I_i$ 可换为 $\widehat I_i$。

确实给定全部 $Y$，$Q,R,I$ 都固定，各随机积分的均值为零，两两正交，故
$$
          \mathbb E L=V_0,\qquad
          \mathbb E h^\top Qh
           = V_0^2-\delta+\mathbb E\sum_i I_i\int_0^t|k_i|^2 ds .
$$
最小二乘的值为 $\int |k_i|^2-b_i^\top S_i^+ b_i$。代入即得 (1)。报告布朗运动取向量不改变此计算。

## 使左边只有原图亏损

选取同一组适应系数
$$
              k_i=\frac{A_i\operatorname{Cov}_t(Y_i,L)}
                                  {\widehat R_i}.                   \tag{2}
$$
这是线性随机方程，因为 $L$ 只依赖 $f_i-\int k_i^\top dO_i,b_i$ 及未见的原图变量。后验矩是 $o_i,S_i$ 的连续函数，分母在每份有限图的每个紧参数集有正下界。以报告的连续半鞅为驱动，先按这些参数局部化，系数有界且为线性，故存在唯一连续的仿射系数过程，全程无爆炸。约定 (2) 取可预测版本。

以 $B_i=O_i-\int A_i\widehat Y_i ds$ 记创新布朗运动，则
$$
       d\widehat L=\sum_i
          \big[A_i\operatorname{Cov}_t(Y_i,L)-\widehat R_i k_i\big]^\top
                                  dB_i .
$$
可先对固定函数用指数似然的商法则得到创新公式，再代入 $L$ 的仿射系数。漂移中 $b_i$ 的微分留下
$k_i^\top A_i\operatorname{Cov}_t(Y_i,R_i)$，恰被
$-\int k_i^\top dO_i$ 与 $\widehat R_i$ 的二次协变差消去。于是 (2) 使
$\widehat L=V_0$ 在全程成立。这里是把每时刻的后验按当时仿射系数代入。不需要全过程的随机积分预先有无条件二阶矩。

令 $t$ 为任意有界报告停止时刻。在 (1) 先按报告参数和仿射系数的有界集停止，使 $k_i$ 有界，随后放开时用两项的非负性及 Fatou。由[逐点式 (3)](affine.md#两种直接形式)，得
$$
  \boxed{\quad
      \mathbb E\sup_i
            \left|V_0-\frac{\widehat{(Q h)_i}}{\widehat R_i}\right|^2
       +\mathbb E\sum_i I_i\min_v
                  \int_0^t|k_i-A_i v|^2 ds\ \le\ \delta .
           \quad}                                                   \tag{3}
$$
事实上第一项可换成 $\mathbb E\mathcal D_t(h)$。例如 $A_i$ 取单位阵时，第一项在时间上的上确界超过 $\epsilon$ 的概率至多 $\delta/\epsilon$，它指平方的上确界。用首次达到阈值的停止时刻即可。

## 在某段时间上加速或停读

取 $A_i=\sqrt{\lambda_i}\,\mathbf 1$，这里 $\mathbf 1$ 为单位阵。记
$$
       \tau_i(t)=\int_0^t\lambda_i\,ds,\qquad
       p_i=\operatorname{Cov}_t(Y_i,L)/\widehat R_i,\qquad
       v_i(t)=\tau_i(t)^{-1}\int_0^t p_i\,d\tau_i .
$$
$\tau_i=0$ 时 $v_i$ 记为零。逐路径配方或对平均的平方求导给
$$
   \min_v \int_0^t |k_i-A_iv|^2 ds
         =\int_0^t |p_i-v_i|^2\,d\tau_i .
$$
因此
$$
      \mathbb E\int_0^t
                 \sum_i\widehat I_i |p_i-v_i|^2\,d\tau_i\le\delta .   \tag{4}
$$
任意长的确定时长也可用单调极限。若每点总剂量无穷，$v_i$ 在每条 $I_i>0$ 的典型路径上都有有限极限 $v_i^\infty$。事实上 $dv_i=(p_i-v_i)d\tau_i/\tau_i$，用 Cauchy 即可。对任意有界报告停止时刻 $s$ 同时有
$$
       \mathbb E\sum_{i:\tau_i(s)>0}
              I_i \tau_i(s)|v_i^\infty-v_i(s)|^2\le\delta .
                                                                    \tag{5}
$$
对剩余时段用 $\int_{\tau_i(s)}^\infty r^{-2}dr=1/\tau_i(s)$ 即得。这一页用原图四阶矩和正的普通桥时间，均不需要牛顿核、二荷上界或剩余张量为零。能否从 (4) 推出矛盾，关键之一是 $\widehat I_i$ 在自适应选出的点会不会太小。
