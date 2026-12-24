# 把每枚颜色位分给一份样本

**研究推导，待复核。** 用[一位报告](bit.md#固定的删失试验)的输入和 $p=T/Y$，$\delta$ 固定，$|q_i|\le1$。在任意已经给定的保留点集 $S$ 上，把颜色位的生成再分成两步。先独立等概抽 $\tau_i\in\{1,-1\}$，以 $\tau_i=1$ 表示使用第一份，$-1$ 表示第二份。给定样本及归属，$\xi_i$ 的均值为 $\sqrt2\,\delta$ 乘相应的 $q_i$ 或 $q'_i$，各点条件独立。定义
$$
                     \varepsilon_i=\xi_i\tau_i .
$$
忘记归属后恰是原试验。观察资料 $\mathcal O$ 只含 $S$ 和 $(\xi_i)_{i\in S}$。

## 给定报告的偏序

给定 $\mathcal O$ 后，$(q,-q',\varepsilon)$ 的联合律有格条件，且关于 $(q,q',\varepsilon)\mapsto(q',q,-\varepsilon)$ 对称。确实对固定的 $\xi_i$，单点因子在 $\varepsilon_i$ 由负转正时的比值为
$$
       \frac{1+\sqrt2\,\delta q_i}{1+\sqrt2\,\delta q'_i}
           \quad(\xi_i=1),\qquad
       \frac{1-\sqrt2\,\delta q'_i}{1-\sqrt2\,\delta q_i}
           \quad(\xi_i=-1).
$$
两者都随 $q_i,-q'_i$ 不减。每个固定归属时新增因子只依赖一个坐标，故保留所有格条件。特别 $\varepsilon$ 的条件律满足 FKG，各符号在该律下均值为零。

任取单份读数 $B$，给定 $q$ 的均值逐坐标不减。对 $i\in S$，$\mathcal O_{\setminus i}$ 仅去掉第 $i$ 位，仍给出 $S$。有
$$
  \boxed{\qquad
       \mathbb E[B^- \varepsilon_i\mid\mathcal O]
              = \frac{\delta\,\mathbb E[B^- q_i^-\mid\mathcal O_{\setminus i}]}
                        {1+\delta\xi_i\,\mathbb E[U_i\mid\mathcal O_{\setminus i}]} .
         \qquad}                                                      \tag{1}
$$
这里 $U=q^+$。给定输入后，第 $i$ 位的似然为 $(1+\delta\xi_iU_i)/2$，带 $\varepsilon_i$ 的似然为 $\delta q_i^-/2$，由此直接得到。类似地对不同的 $i,j\in S$，
$$
     \mathbb E[\varepsilon_i\varepsilon_j\mid\mathcal O]
        =\frac{\delta^2\mathbb E[q_i^-q_j^-\mid\mathcal O_{\setminus i,j}]}
             {\mathbb E[(1+\delta\xi_i U_i)(1+\delta\xi_j U_j)
                                          \mid\mathcal O_{\setminus i,j}]} .
$$
因此 $C$ 为原信号协方差矩阵时，
$$
      \mathbb E[\varepsilon_i\varepsilon_j\mid S]=\delta^2 C_{ij}
                                  \quad(i\ne j).
$$
当 $\sup_i\sum_j C_{ij}\lesssim Y$ 时，在一个给定位置 $i$ 被保留的条件下，给定报告的第 $i$ 行全部非对角相关之和的期望至多 $C T$。这里利用了每项在给定报告以后仍非负。

## 逐枚揭开归属

现在允许同一个点有多枚带编号的位，生成规则不变。上面的格条件证明按每枚位逐项使用。固定任意已知的数量表和观测位，按一个确定次序只逐枚揭开 $\varepsilon$。记在揭开编号 $e$ 以前的资料为 $\mathcal H_e$，给出除该枚以外全部归属时的资料为 $\mathcal G_e$。两者均包括 $\mathcal O$。

对 $B=F,G$ 及 $i=i(e)$，有
$$
 \begin{aligned}
    b_e^B&=\operatorname{Cov}(B^-,\varepsilon_e\mid\mathcal H_e)\\
         &\ge\mathbb E[
                 \operatorname{Cov}(B^-,\varepsilon_e\mid\mathcal G_e)
                                                   \mid\mathcal H_e]\\
         &\ge c_\delta\mathbb E[x_{e,1}^B+x_{e,2}^B\mid\mathcal H_e].
 \end{aligned}                                                       \tag{2}
$$
其中 $x_{e,1}^B$ 是**删去该枚位本身**以后，第一份样本只使用已经归给它的其余全部位时，$B,q_i$ 的后验协方差；$x_{e,2}^B$ 类同。这两个量给定 $\mathcal G_e$ 即知。

第一步，$B^-$ 的条件均值及 $\varepsilon_e$ 都按 $(q,-q',\varepsilon)$ 递增。在格条件下给定任意额外的归属，两个条件均值都是这些归属的递增函数。故总协方差公式中多出的协方差非负。第二步，在 $\mathcal G_e$ 下先暂时去掉这枚位的似然，余下是两份独立的单样本后验，记它们在 $q_i$ 处的均值为 $m_1,m_2$。放回这枚位，两个归属的相对权是 $1+\sqrt2\delta\xi_e m_1$ 与 $1+\sqrt2\delta\xi_e m_2$。设归一概率为 $p_1,p_2$，则
$$
    \operatorname{Cov}(B^-,\varepsilon_e\mid\mathcal G_e)
         =2 p_1 p_2\,\delta
               \left(\frac{x_{e,1}^B}{1+\sqrt2\delta\xi_e m_1}
                       +\frac{x_{e,2}^B}{1+\sqrt2\delta\xi_e m_2}\right).
$$
这由两个条件均值相减得到。概率有正下界，两份 $x$ 非负，给出 (2)。

给定 $\mathcal O$ 时，$F^-,G^-$ 的条件均值为零。揭开一枚二值归属的两个后验均值鞅的条件交叉变差是 $b_e^F b_e^G/\operatorname{Var}(\varepsilon_e\mid\mathcal H_e)$。终局给出全部归属以后，两份单样本后验仍各有非负协方差。因此
$$
             \mathbb E\sum_e b_e^F b_e^G\le
                   \mathbb E F^-G^-=D .
$$
此处的平均包括数量表、观测位及已揭开的归属。特别由 (2) 及条件 Cauchy，
$$
      D\gtrsim_\delta\mathbb E\sum_e
          \left(\mathbb E[\sqrt{x_{e,1}^F x_{e,2}^G}
                                               \mid\mathcal H_e]\right)^2 .
                                                                    \tag{3}
$$

## 两份独立的单样本试验

在单份样本上，逐点独立取 $\operatorname{Pois}(t_i)$ 枚位，给定 $q$ 后各位独立，均值为 $\sqrt2\,\delta q_i$。单样本后验协方差记作
$$
                    x_i^B=\operatorname{Cov}(B,q_i\mid\text{单份报告}).
$$
对任意确定的 $t_i\ge0$，有
$$
       \boxed{\qquad
         \sum_i t_i \left(\mathbb E\sqrt{x_i^F}\right)^2
                    \left(\mathbb E\sqrt{x_i^G}\right)^2
                                \lesssim_\delta D .
             \qquad}                                                 \tag{4}
$$
没有随总剂量相加的误差。取双样本试验每处位数为相互独立的 $\operatorname{Pois}(2t_i)$。在 (3) 中对每个点的全部编号及其概率共同用 Jensen。对 $t_i>0$，所得下界的相应项为
$$
      2t_i\left(\frac1{2t_i}
            \mathbb E\sum_{e:\,i(e)=i}\sqrt{x_{e,1}^F x_{e,2}^G}\right)^2 .
$$
去掉所选那枚位以后的其余位，仍有原 Poisson 数量律。确实 $\operatorname{Pois}(2t_i)$ 的第 $k$ 项乘 $k/(2t_i)$ 即为第 $k-1$ 项。实际抽样在揭开归属前是两个独立输入，每枚位等概归给其中一份再生成；所选一枚的值不进入两个 $x$。因此在括号内按 Poisson 独立分配得到两份独立单样本报告，括号正是 $\mathbb E\sqrt{x_i^F}\,\mathbb E\sqrt{x_i^G}$，证得 (4)。

## 与单样本的能量合用

令 $t_i=u/Y$，$Y\sum_i w_i^2\le1$。用 $m_i^B(u)=\mathbb E x_i^B$，则
$$
     \boxed{\qquad
          \sum_i w_i\min(m_i^F(T),m_i^G(T))
                            \lesssim_\delta D^{1/6}T^{-1/2}.
          \qquad}                                                    \tag{5}
$$
这项只用了 (4)，未用[高斯通道的一次投影](../symmetric/projection.md)。对每个位置按强度 $1/Y$ 的 Poisson 时钟顺次读位。给定位置及当前历史，类似[单个位的创新](bit.md#逐点过滤)，后验均值的条件交叉变差为
$$
           \frac{2\delta^2 x_i^B x_i^C}
                       {1-2\delta^2\widehat q_i^2}
$$
其中 $B,C$ 为两份单样本读数。取 $C=q_j$ 得 $m_j^B$ 非增。取 $C=B$ 给出
$$
             \int_0^T \sum_i\mathbb E(x_i^B)^2\,du
                                      \lesssim_\delta Y .
$$
这里和下文 $\mathbb E(x_i^B)^2$ 表示二次矩。取 $T/2\le u\le T$ 使两份二次矩之和至多 $C_\delta Y/T$。在此时刻写
$$
       a_i=\mathbb E\sqrt{x_i^F}\,\mathbb E\sqrt{x_i^G},\qquad
       d_i=\sqrt{\mathbb E(x_i^F)^2\,\mathbb E(x_i^G)^2}.
$$
由插值 $m_i^B\le(\mathbb E\sqrt{x_i^B})^{2/3}(\mathbb E(x_i^B)^2)^{1/3}$，故 $\min(m_i^F,m_i^G)\le\sqrt{m_i^F m_i^G}\le a_i^{1/3}d_i^{1/3}$。又由 (4)，$\sum_i a_i^2\lesssim_\delta Y D/T$。所以
$$
      \sum_i w_i a_i^{1/3}d_i^{1/3}
          \le \Big(\sum_i w_i^2\Big)^{1/2}
                \Big(\sum_i a_i^2\Big)^{1/6}
                \Big(\sum_i d_i\Big)^{1/3}
          \lesssim_\delta D^{1/6}T^{-1/2}.
$$
使用 $m_i^B$ 的单调性即得 (5)。在四分量、反号对称且 $F,G$ 互换并反号的情形，两个 $m_i$ 相等。因此当 $D/T^3\to0$，两种后验响应的加权和同时趋零。
