# 带同轴正源的双色普通估计

**研究推导，待复核。** 在[带正源的报告表](compare.md#带若干正源的单色测量)中，将 $H_0$ 改成任意模至多一的双色报告函数经标准高斯卷积后的值。要求两次内部坐标反射各自为偶，报告的信号为 $X(f)+Y(f')$，$|f|,|f'|\le b w_0$，向量取欧氏范数。仍只在第一色用辅助源 $A_I$。则对相同的大端余弦，
$$
 \boxed{\quad
      |\operatorname{Cov}(H_0 A_I,\cos\Phi(u))|
                \lesssim_{n,C} b^2(1+g)^2(1+|\log s|)s^q.
 \quad}                                                            \tag{1}
$$
对大端的两枚测试之差如[原式 (7)](compare.md#带若干正源的单色测量)，右侧还可乘 $C_{n,C}\delta(1+|\log s|)$。两个结论都允许将正源窗和报告窗换为相同单位下的球窗。以下先在原格有限图中证明比较，按窗传极限。

## 第二色的条件平方

沿用[两色 FK 条件表](../concentration/hessian.md#给定振幅及簇)及[带权簇差分](compare.md#按最早的两簇分组)。暂不除以辅助源配分积，令
$$
 \begin{aligned}
   D&=H_0\prod_{j\in I}\cosh(g X(w_j)),&
   p&=w_0+g\sum_{j\in I} w_j,& P&=\cosh X(p),\\
   Q&=Y(w_0)^2/2,&
   R&=(X(w)^2-Y(w)^2)/2,& F&=\cos\Phi(u)
 \end{aligned}
$$
其中 $w$ 为大端非负上盖，$\bar D$ 等表示条件均值。$\bar P$ 递增、$\bar Q$ 递减，序取第一色振幅及开边增加、第二色开边减少。$\bar R\pm\bar F$ 均递增。取 $K\ge1$，置
$$
         D_*=\bar D\,\min(1,(2-\bar Q/K)_+),\qquad
         R_*=\bar P(4K-\min(\bar Q,2K)).
$$
则 $\lvert\bar D\rvert\le\bar P$，$C b^2 R_*\pm D_*$ 递增。事实上对第一色各簇的振幅微分和两簇合并，在固定第二色数据时，$D$ 的变化按[带权比较 (4)](compare.md#有权比较)至多为 $C b^2$ 乘 $\bar P$ 的变化。同一簇的微分用两符号取差，这一步不要求固定第二色后的额外对称性。对第二色的变化，固定第一色符号，按[普通二阶差分](../concentration/hessian.md)至多付 $C b^2$ 乘 $\bar Q$ 的变化，再乘正源积。平均第一色后正源积至多为 $\bar P$。若合并令 $\bar Q$ 越过 $2K$，直接用 $|\bar D|\le\bar P$ 及截断因子的变化。振幅变化时可依次改变两个坐标的模。由此得递增性。

记 $Z=\prod_{j\in I}E\cosh(g X(w_j))$。下文误差在格距极限上界中计。所有用一次 $\bar P$ 乘 $\bar Q$ 的固定次幂及 $\bar R$ 或 $\bar F$ 的固定次幂的尾 $\{\bar Q>K\}$，均至多 $C Z e^{-cK}$。这里及以下常数可依赖 $n,C$。说明这一点。

* 按条件 Jensen，$\bar Q^m\le \overline{Q^m}$。给定振幅和两图，第一、第二色符号独立，各色正偶次词的条件均值非负且满足 Griffiths 正关联。故 $\bar P\bar Q^m$ 的均值至多 $E[P Q^m]$。按[正交负关联](../../os/cluster.md#分量不等式)及普通 Wick，至多 $C Z C_0^m m!$，其中 $E P\lesssim Z$ 来自[指数相乘 (8)](compare.md#带若干正源的单色测量)。这给出所需指数尾。
* 另乘固定次大窗时对 $\bar P$ 权下的期望用 Cauchy。相同的条件符号正关联把正窗的固定次幂移回实际自旋，第一色用 (8)，第二色用正交负关联。实际需要时也可在乘积中以 $\overline{P X(w)^2}$ 代替 $\bar P\overline{X(w)^2}$，同样成立。原格的矩界对所有阶数使用同一二点上盖，故可在固定几何的格距极限上取指数尾。

因此由正关联及 $|\bar F|\le1$，
$$
      |\operatorname{Cov}(\bar D,\bar F)|
          \le C b^2\operatorname{Cov}(\bar P(4K-\bar Q),\bar R)
                    + C b^2 Ze^{-cK}.                                     \tag{2}
$$

## 收回两簇

给定条件表，按[最早两簇](compare.md#按最早的两簇分组)计数，先列所有第一色簇，再列第二色。因为 $D$ 对每色分别偶，公共非空系数的最早两簇必同色。第一色的费用由带权二次差分至多为 $C b^2\operatorname{Cov}(P,X(w)^2/2\mid\mathcal C)$。若前两簇属第二色，就已平均第一色符号，此时用第二色二次差分，至多为 $C b^2\bar P\operatorname{Cov}(Q,Y(w)^2/2\mid\mathcal C)$。二项均非负。另一方面
$$
 \begin{aligned}
   &\operatorname{Cov}(P(4K-Q),R\mid\mathcal C)\\
   &\quad=(4K-\bar Q)\operatorname{Cov}(P,X(w)^2/2\mid\mathcal C)
                 +\bar P\operatorname{Cov}(Q,Y(w)^2/2\mid\mathcal C).
 \end{aligned}
$$
第一项的系数在 $\bar Q\le 2K$ 时至少一，其余部分用上节尾界。与 (2) 合并，取同一充分大的常数，得
$$
   |\operatorname{Cov}(D,F)|\le C b^2\left(
                \operatorname{Cov}(P(4K-Q),R)+C Z e^{-cK}\right).
                                                                    \tag{3}
$$
这里回到 $P Q$ 使用了给定条件表的两色符号独立。

最后对 (3) 右边的磁协方差按[实分量比较](../../os/cluster.md#正交方向与跨组配对)上盖成全第一色。大窗两条腿都必须跨端，按[只抽两条开链](positive.md#只标记两条跨端链)后保留原矩。每条链费用至多 $C(1+g)s^\Delta$，因为小端只有 $p,w_0$ 两类权。剩余同色窗是指数及至多两枚 $w_0$ 腿，其费用至多 $C Z$。确实可在 $p$ 上再加 $w_0$ 取上盖，(8) 中该窗与各远处正源的配对均有界。故
$$
        |\operatorname{Cov}(D,F)|
            \lesssim b^2 Z\big(K(1+g)^2s^q+e^{-cK}\big).
$$
取 $K=C'(1+|\log s|)$ 并除以 $Z$，得 (1)。平移差依[复盘先验界与插值](compare.md#带若干正源的单色测量)原样成立，因为 $|H_0|\le1$。
