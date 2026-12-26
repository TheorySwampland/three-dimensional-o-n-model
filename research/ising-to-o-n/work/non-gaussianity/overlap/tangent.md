# 从一根空轴的取等处变分，得到真路上的二次型

**研究推导，待复核。** 将[标记路的转向损失](turn.md)用于全程留有一根空轴的报告，在这份报告上允许各位置的已读子空间作可预测的小转动。预测均值的一次变化给出真路上的一个二次型。反过来可以先给任意一个中心化的原图量，再逐时选择转动，准确得到它的预测过程。这样，真路二次型的上界就只用该量的预测方差。

## 基点与转动

有限连通图，固定 $N\ge2$，单位球面先验，零场，普通点积耦合非负，连通只计正耦合边。取 $q_i=\sqrt2 s_i$、单位轴 $e$，记 $Z_i=e^\top q_i$，$X_i\in\mathbb R^{N-1}$ 是其余坐标。令 $U=\sum f_i Z_i$，$f$ 非负非零，$\mu$ 为零场 $f$ 到自身的普通桥，按[实际时间 (1)](turn.md#路上的轴)取值，$\|\mu\|=\mathbb E U^2$。给有限位置集 $S$、固定时段 $[0,t]$ 和有界非负可预测速率 $\lambda_i$。在 $S$ 以外令速率为零。基点是
$$
            dY_i=\sqrt{\lambda_i} X_i\,ds+dW_i ,
$$
$W_i$ 为相互独立、独立于全部自旋的标准向量布朗运动。$\mathbb E_s$ 为这份报告下的条件均值，$\mathbb E_s U=0$。给出每处与 $X_i$ 同维的有界可预测实列 $a_i$，将报告的信号改为
$$
                         X_i+\epsilon a_i(s) Z_i .
$$
各可预测量在给定报告路径上用同一规则。定义
$$
   \chi_s=\sum_i Z_i\left[
       \int_0^s\sqrt{\lambda_i}\,a_i^\top dY_i-
                          X_i^\top\int_0^s\lambda_i a_i\,du\right],
       \qquad R_s(a)=\mathbb E_s[U\chi_s].
$$
$R_s(a)$ 正是给定该报告时，$U$ 的预测关于 $\epsilon$ 的零点导数。

对每条桥 $\gamma$，在它的末图取自旋，仍只读基点报告，即信号为含余半径的 $X_i$。以 $\mathbb E^\gamma$ 记这份报告的期望。报告上的 $a,\lambda$ 仍按原规则计算。记
$$
   \mathcal E_\gamma(a)=\min_{z_i\in\mathbb R^{N-1}}
       \left[
         \sum_i T_i^\gamma\int_0^t
                           \lambda_i(s)|a_i(s)+z_i|^2ds+
                  \tfrac14\sum_{ij\in\gamma}|z_i-z_j|^2
        \right],
$$
$T_i^\gamma$ 是实际时间，最后一和按实际步数含重复。则
$$
   \boxed{\qquad
       \int d\mu(\gamma)\,\mathbb E^\gamma\mathcal E_\gamma(a)
                                   \le \mathbb E R_t(a)^2 .
             \qquad}                                               \tag{1}
$$
特别若逐点时均为零，即 $\int_0^t\lambda_i a_i\,ds=0$，左边的最优选择是 $z_i=0$。一般情形，左边至少保留
$$
           \int d\mu(\gamma)\,\mathbb E^\gamma
               \sum_i T_i^\gamma\int_0^t
                            \lambda_i|a_i-\bar a_i|^2ds
$$
其中 $\bar a_i$ 是按 $\lambda_i$ 的时间平均，零权点忽略。

### 从取等处求极限

给定任一实现的报告，转动后的后验有实场及逐点非负二次惩罚。其矩阵为
$$
         u^\top B_i^\epsilon u
                =\int_0^t\lambda_i
                           |u^\perp+\epsilon a_i u^e|^2ds,
$$
$u^e=e^\top u$，$u^\perp$ 为垂直分量。用[转向权 (2)](turn.md#路上的轴)对 $U$ 的后验方差逐对比较。按[自适应报告](axis.md#有全色部分的自适应报告)先乘真实密度，分母消去。每份余图上的报告密度对独立布朗运动参考律仍有均值一，因信号有界。由全方差公式得
$$
      \mathbb E^\epsilon |\mathbb E^\epsilon_t U|^2
             \ge\int d\mu(\gamma)\,\mathbb E^{\gamma,\epsilon}
                           [1-\mathcal W_{B^\epsilon}(\gamma)] .
$$
右边的 $\epsilon$ 也表示用改动后的报告信号。

在原图上，给定自旋的报告似然相对基点乘以
$$
             \exp\left(\epsilon\chi_t-\tfrac{\epsilon^2}2
                            \sum_i Z_i^2\int_0^t\lambda_i|a_i|^2ds\right).
$$
基点的 $\chi_t$ 是有界积分核的布朗积分，具有全部固定指数矩。由条件 Jensen、Cauchy 及 $\mathbb E_t U=0$，上式在条件均值的分子分母可按任意固定次矩展开，分母的固定负矩同样有界。因此左边除以 $\epsilon^2$ 后趋于 $\mathbb E R_t(a)^2$。余图在共同参考律下的似然连续，右边只须用 Fatou。

固定步列、时间及报告，有
$$
              \lim_{\epsilon\to0}
            \frac{1-\mathcal W_{B^\epsilon}(\gamma)}{\epsilon^2}
                                            =\mathcal E_\gamma(a).
$$
若所访点都没有累计报告，等式两边为零。否则在最大权中先用恒定轴 $e$，可知最小对数损失为 $O(\epsilon^2)$。有正累计报告的访问点处，因 $T_i^\gamma>0$，最优轴到 $e$ 所张直线的距离是 $O(|\epsilon|)$。沿实际步列，由转向损失，每个访问位置都有这个性质，常数可依赖当前步列和报告。改变符号后写最优轴为
$$
         u_i=\sqrt{1-\epsilon^2 |z_i|^2}\,e+\epsilon z_i ,
$$
其中 $z_i\perp e$ 有界。每个点的二次势项除以 $\epsilon^2$ 趋于上面第一项的相应表达，格步上的负对数
$$
         -\tfrac12\log\big[(1+(u_i\cdot u_j)^2)/2\big]
                      =\tfrac{\epsilon^2}4 |z_i-z_j|^2+O(\epsilon^4)
$$
在有界集一致。取收敛子列并与任意固定的 $z$ 比较即得极限及 (1)。

## 让转动追随任意一份预测

给任一有界中心化原图变量 $V$，不必线性或只读 $X$。在原图的基点报告上记
$$
      K_i=\mathbb E_s[U Z_i],\quad
      d_i=\operatorname{Cov}_s(V,X_i),\quad
      D_i(a)=\operatorname{Cov}_s(U\chi_s,X_i).
$$
这里 $K_i>0$，因 $e$ 是空轴，$K_i$ 恰为正的标记核在 $f$ 与 $i$ 上的值。可预测地解
$$
                   a_i(s)=\frac{d_i-D_i(a)}{K_i}.                 \tag{2}
$$
在余图的报告值上也按**原图**公式代入。则
$$
     \boxed{\qquad
        \int d\mu(\gamma)\,\mathbb E^\gamma
                     \mathcal E_\gamma(a)
                      \le \mathbb E|\mathbb E_t V|^2 .
          \qquad}                                                  \tag{3}
$$

确实 $D_i(a)$ 对各 $\int\sqrt{\lambda_j}a_j^\top dY_j$ 和 $\int\lambda_j a_j\,ds$ 线性，系数为已知的连续后验矩。将 (2) 代入这些积分的微分，得到有限维仿射线性随机方程。在独立布朗运动参考律下先按 $\max_i K_i^{-1}$ 局部化，每个有限时段它几乎处处有限，因而方程有唯一连续解，可转到报告律及各余图报告律。无需对全部报告值预设 $a$ 的确定上界。

用 $\widetilde W_i$ 表基点报告的创新。对有界 $a$，有
$$
         d R_s(a)=\sum_i\sqrt{\lambda_i}
                         (D_i(a)+K_i a_i)^\top d\widetilde W_i .
$$
事实上变动信号的一次导数给 $K_i a_i$，条件协方差的后验变动给 $D_i(a)$。基点处 $\operatorname{Cov}_s(U,X_i)=0$，故创新本身的变动没有贡献。也可直接用 $\mathbb E_s[U\chi_s]$ 的商法则，基点的 $e$ 轴反号给 $\mathbb E_s\chi_s=0$。

按 (2) 代入，$R_s(a)$ 与 $\mathbb E_s V$ 的创新及初值相同。先在 $K_i^{-1}$ 或 $|a_i|$ 达到大门槛时停下全部报告，(1) 给出右边为停时预测平方均值的结论，该均值不超过终时预测平方均值。每份余图的报告律都与参考律等价，停时趋于 $t$，故再用 Fatou 即得 (3)。

### 同时转动窗

还可以在 (3) 右端扣掉对 $\mathbb E_t\sum_i f_i X_i$ 的最佳线性回归。事实上对任意固定 $z\in\mathbb R^{N-1}$，将 $U$ 的输出方向改为
$$
                         (e+\epsilon z)/\sqrt{1+\epsilon^2|z|^2}.
$$
初始二点不变，协方差的标记核上界不变，给定报告的均值导数则多出 $z^\top\mathbb E_t\sum_i f_i X_i$。直接用 (1) 的证明和上述停止，得到
$$
      \int d\mu(\gamma)\,\mathbb E^\gamma\mathcal E_\gamma(a)
            \le\inf_z\ \mathbb E\left|
                       \mathbb E_t\left(V+z^\top\sum_i f_i X_i\right)
                                           \right|^2 .
$$
若 $V$ 正是一根同窗横色，取空间时间均常值的转动就能达到零费用。这也表明不能把 (3) 中的变分去掉，直接以未扣常数的方向平方代替。

本页是有限图结论，右边的 $V$ 可另选弱端。使用时仍须控制在给出余图报告以后，(2) 对原图的方向响应究竟有多大。
