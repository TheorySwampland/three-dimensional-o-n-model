# 只报告两个独立输入的逐点和

**研究推导，待复核。** 用[两块振幅](../symmetric/projection.md)或[平衡场](../discovery/split.md)的先验。与[一份输入的多次报告](../discovery/parallel.md)不同，本页抽两份独立样本，只观察它们每点的和。两份样本的差不作报告。其对差的协方差逐项为非负鞅，因此可以在试验之前选出一对潜在位置。本页先给有限图的估计。

## 先验与试验

令 $q$ 为有限个有界实信号，密度满足 FKG 格条件。$F,G$ 为两个实读数，给定信号后条件均值逐坐标不减，条件协方差非负。磁窗分块时两条件角图独立。可把未报告的其它振幅也收入信号向量，下面 $i,j$ 只取报告集 $I$ 中的点。置
$$
      w_i>0,\qquad H=\sum_{i\in I} w_i q_i,\qquad
      D=\operatorname{Cov}(F,G).
$$
假定 $F,G,H$ 的方差有共同上界，常数可依赖此界。各读数先取有界，所用有限图均可如此。

取两份独立的完整样本。对任一原样本读数 $B$ 写
$$
           B^+=(B+B')/\sqrt2,\qquad B^-=(B-B')/\sqrt2.
$$
报告只用 $q^+$。给定历史的矩记下标 $t$，历史以外的平均无下标。后验始终交换两份样本不变。令
$$
   R_{ij}=\mathbb E_t q_i^-q_j^- ,\qquad
   a_i^B=\mathbb E_t B^-q_i^-,\qquad
   v_i^B=\operatorname{Cov}_t(B^+,q_i^+) .
$$
取任意确定 $\epsilon_i>0$ 使 $\sum_i w_i\epsilon_i\le1$。报告为
$$
   dO_i=\lambda_i q_i^+\,dt+\sqrt{\lambda_i}\,dW_i^0,\qquad
   \lambda_i=\frac{w_i}{(Rw)_i+a_i^F+a_i^G+\epsilon_i}              \tag{1}
$$
其中 $W_i^0$ 为独立标准布朗运动，与样本独立。速率均按当前已给出的报告计算。

任一历史下，后验相对原乘积律多出的权为
$$
          \exp\left\{\sum_i O_i q_i^+
                   -\frac12\sum_i(q_i^+)^2\int_0^t\lambda_i\,ds\right\}.
$$
将第二份的振幅次序全部反转，第一份和第二份间的混合二阶偏导在对数中即非负，其余新增项逐点分离。故后验对 $(q,-q')$ 满足格条件。于是 $R$ 和 $a^F,a^G$ 逐项都是非负鞅，且
$$
   \begin{aligned}
        |\operatorname{Cov}_t(q_i^+,q_j^+)|&\le R_{ij},\\
        |v_i^B|&\le a_i^B,\qquad
            a_i^B-v_i^B=-2\operatorname{Cov}_t(B,q_i')\ge0
                                                   \quad(B=F,G).
   \end{aligned}                                                     \tag{2}
$$
确实，同份协方差非负，跨份协方差非正，而每份单独的协方差由交换对称而相等。对任意给定的实报告和非负累计剂量都成立，因此 (1) 的分母有正下界，速率局部 Lipschitz 且有界。可先在纯噪声律上解方程，再按有界信号似然换律，如[自适应报告](../symmetric/adaptive.md#振幅和旋转)。

## 对差梯度的重合费用

记 $\mathcal Y_t$ 为截至 $t$ 的历史，$\sigma$ 为独立的 $[0,T]$ 均匀时刻，$0<T\le1$。对任意预先固定的完整双样本读数 $B$，有
$$
       \operatorname{Var}\mathbb E[B\mid\mathcal Y_t]
                         \le (1-e^{-t})\operatorname{Var}B .         \tag{3}
$$
而两个对差梯度满足
$$
    \boxed{\begin{aligned}
       &\int_0^T\mathbb E\sum_i\lambda_i a_i^F a_i^G\,dt
                                      \le 2D+C T^2,\\
       &\mathbb E\sum_i w_i\min(a_i^F(\sigma),a_i^G(\sigma))
                                      \le C\sqrt{D/T+T}.
    \end{aligned}}                                                   \tag{4}
$$
特别在 $D\ll T\ll1$ 时，报告前重合的两份非负鞅已经分开。

对 (3)，由 (2) 和 $\lambda_i (Rw)_i\le w_i$，$\sqrt\lambda\,\operatorname{Cov}_t(q^+)\sqrt\lambda$ 为正压缩，$\lambda$ 在这里表示对角阵。确实先将矩阵逐项取绝对值，再用正向量 $(w_i/\sqrt{\lambda_i})_i$ 作 Schur 估计。故 $\mathbb E_t B$ 的创新平方变差率至多 $\operatorname{Var}_t B$，如[全函数方差界](../discovery/budget.md#全部函数的小时间上界)。取期望并积分即得 (3)。

对 (4)，由交换及后验关联，
$$
          \operatorname{Cov}_t(F^+,G^+)\ge-\mathbb E_t F^-G^- .
$$
两边之差恰为 $2\operatorname{Cov}_t(F,G)\ge0$。故按创新等距，
$$
        \int_0^T\mathbb E\sum_i\lambda_i v_i^F v_i^G\,dt
             =\operatorname{Cov}(\mathbb E_T F^+,\mathbb E_T G^+)
             \le 2D .
$$
还需要将这份有号梯度换为非负的对差梯度。由 (2)、原两份样本独立及 (3)，
$$
         \mathbb E\sum_i w_i(a_i^B-v_i^B)
              =2\operatorname{Cov}(\mathbb E_t B,\mathbb E_t H')
              \le Ct .
$$
因 $\lambda_i a_i^B\le w_i$，逐项替换两次总共只付 $C T^2$，得首式。最后
$$
        \mathbb E\sum_i\frac{w_i^2}{\lambda_i}
            \le \operatorname{Var} H+\operatorname{Cov}(F+G,H)+1
$$
由各项的鞅性立即得到。用 $\min(x,y)\le\sqrt{xy}$ 及 Cauchy 即证次式。

## 给定真实的和

令 $U=(q_i^+)_{i\in I}$。下列量在开始以前就可由 $U$ 定义，
$$
       R^*_{ij}=\mathbb E[q_i^-q_j^-\mid U],\qquad
       a_i^{B,*}=\mathbb E[B^- q_i^-\mid U],\quad B=F,G .
$$
它们逐项非负。确实还可给出每个坐标的两份无序值，包括未报告的位置。这时交换次序的符号在整体反号下对称，且仍有格条件。$B^-$ 的条件均值及 $q_i^-$ 都是关于次序符号的奇递增函数。按[无序对](../discovery/gap.md#一张非负密度)的证明先在这里取期望，再条件到 $U$ 即可。也可用相同理由处理 $B=H$，这时 $a_i^{H,*}=(R^*w)_i$。

因为报告只用 $U$，有
$$
                R_{ij}(t)=\mathbb E_t R^*_{ij},\qquad
                   a_i^B(t)=\mathbb E_t a_i^{B,*}.                 \tag{5}
$$
例如 $\operatorname{Var}H=1$ 时，可在报告前以 $w_i w_j R^*_{ij}$ 对原双样本和位置对 $i,j$ 的乘积测度取权，位置使用计数测度。总质量恰为一。在这份概率律下，报告与两点联合律为原报告律乘 $w_iw_j R_{ij}(t)$。此处用的是预先给出的两个潜在位置，区别于[在单份后验以后选点](../discovery/entropy.md)。

## 一份线性量分成两色

若 $J=F+G$ 满足 $\operatorname{Var}(J-H)\le e^2$，在时刻 $\sigma$ 选择 $a_i^F(\sigma)\ge a_i^G(\sigma)$ 的点组成 $S$，平局允许独立公平选择。则
$$
 \boxed{\begin{aligned}
      &\mathbb E\left[
              (F^--\sum_{i\in S}w_i q_i^-)^2+
              (G^--\sum_{i\notin S}w_i q_i^-)^2\right]
                     \le C\big(e+\sqrt{D/T+T}\big),\\
      &\mathbb E\sum_{i\in S,j\notin S}w_iw_j R^*_{ij}
                     \le C\big(e+\sqrt{D/T+T}\big).
 \end{aligned}}                                                      \tag{6}
$$
第一式对原始差本身成立，不须减去随报告选点产生的偏置。

例如记 $H_S^-=\sum_{i\in S}w_i q_i^-$，$H^-_{S^c}$ 类同。由 $R\ge0$ 逐项成立，有 $\mathbb E(H_S^-)^2\le \mathbb E H_S^- H^-$。因此
$$
 \begin{aligned}
    \mathbb E(F^--H_S^-)^2
       &\le \mathbb E (F^-)^2-\mathbb E F^-H^-_S
                                   +\mathbb E H_S^-(H^--F^-)\\
       &\le -D+\mathbb E[F^- H^-_{S^c}+G^-H^-_S]+C e .
 \end{aligned}
$$
两项之和正是 (4) 次式左边。交换两色即得首行。另有
$$
 \begin{aligned}
  2\mathbb E H_S^- H^-_{S^c}
    &=\mathbb E(H^-)^2-\mathbb E(H_S^-)^2-\mathbb E(H_{S^c}^-)^2\\
    &\le \mathbb E(H^-)^2-2\mathbb E(F^- H^-_S+G^- H^-_{S^c})
                           +\operatorname{Var} F+\operatorname{Var}G .
 \end{aligned}
$$
展开 $H^-=J^-+(H^--J^-)$ 并用 (4) 即得第二行，取 $e$ 为实际均方根误差时它也有固定上界。因 $S$ 只由报告及独立随机数决定，左边用 (5) 即可换成 $R^*$。

在[平衡场](../discovery/split.md#平衡场与三个方向)中取 $G=G_1$，先送格距极限再送场强到无穷，即有 $e,D\to0$，且两个标记的总质量 $\mathbb E\sum_i w_i a_i^{B,*}$ 分别趋于 $p',p$。对感兴趣的固定 $T$ 或 $D/T\to0$ 的对角序列都可使用 (4)、(6)。
