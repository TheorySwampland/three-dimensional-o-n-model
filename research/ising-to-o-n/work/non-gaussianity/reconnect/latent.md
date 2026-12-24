# 双样本的潜在标记在真实输入上必须相隔很远

**研究推导，待复核。** 沿用[两独立输入的和报告](twin.md)的有限维假设、$F,G,H,w_i,D$。令 $U=(q+q')/\sqrt2$ 只取 $I$ 上坐标，$\mu$ 表 $U$ 的原律。对 $B=F,G$，给每个位置一份非负测度
$$
           \nu_i^B(du)=a_i^{B,*}(u)\mu(du),\qquad
                 \|\nu_i^B\|=\operatorname{Cov}(B,q_i).
$$
这里 $a_i^{B,*}$ 是给定真实和的对差矩。所有测度在任何报告开始以前已经固定。

## 有间距的两套集合

设 $Y>0$ 满足 $Y\sum_i w_i^2\le1$，取 $0<T\le1$。存在两套 Borel 集合 $E_i^F,E_i^G$ 使
$$
 \boxed{\begin{aligned}
     &\operatorname{dist}_2(E_i^F,E_i^G)\ge\sqrt{Y/T},\\
     &\sum_{i,B}w_i \nu_i^B((E_i^B)^c)
                                  \le C\sqrt{D/T+T},\\
     &\min\{\mu(E_i^F),\mu(E_i^G)\}\le 4T .
 \end{aligned}}                                                       \tag{1}
$$
距离是所有被测格点坐标的欧氏距离。空集与任何集合距离取无穷。若先验在 $q\mapsto-q$ 下不变，且 $F,G$ 随之对换并反号，最后一行可将最小值换成最大值。允许两函数在变换中另加常数。

在[和报告 (1)](twin.md#先验与试验)中取 $\epsilon_i=Yw_i$，故每点速率至多 $1/Y$。以 $\sigma$ 时刻较大的对差梯度作为所选标号，平局独立公平选择。写
$$
             r_i(u)=\Pr\{\text{选 }F\text{ 于 }i\mid U=u\}
$$
为输入固定后重新抽报告噪声和时刻所得的概率。有限图上直接在原方程中使用确定漂移 $u$，可对所有 $u$ 定义。由[最大相关 (3)](twin.md#对差梯度的重合费用)的对偶，$\operatorname{Var}_\mu r_i\le T/4$。事实上与任一中心化方差一的双样本函数作内积，先投到整个报告上，再用 Cauchy 即得。额外独立随机数和独立时刻不改变这个界。

两确定输入 $u,u'$ 的完整报告律的相对熵至多
$$
       \frac12\mathbb E_u\int_0^T
                 \sum_i\lambda_i(s)(u_i-u'_i)^2\,ds
                      \le\frac{T}{2Y}\|u-u'\|_2^2 .
$$
确实同一条报告历史的速率相同，布朗漂移换元后随机积分期望为零。故由 Pinsker，
$$
                  |r_i(u)-r_i(u')|
                     \le \tfrac12\sqrt{T/Y}\ \|u-u'\|_2 .
$$
取 $E_i^F=\{r_i\ge3/4\}, E_i^G=\{r_i\le1/4\}$ 即有距离界。两份集合至少一份距均值 $1/4$ 以上，所需概率界由方差给出。在反号对称情形，速率对报告反号不变，两个标号对换，故均值恰为 $1/2$。

最后由[预标记 (5)](twin.md#给定真实的和)和该页 (4)，
$$
           \sum_i w_i\left[
                  \int(1-r_i)d\nu_i^F+\int r_i d\nu_i^G
                      \right]\le C\sqrt{D/T+T}.
$$
集合外的错选概率至少为 $1/4$，即得 (1)。

## 所需的运输检验

取任意一组非负耦合 $\pi_i$，其两个边缘分别受 $\nu_i^F,\nu_i^G$ 支配，不要求用完全部质量。由 (1)，
$$
   \sum_i w_i\|\pi_i\|
      \le C\sqrt{D/T+T}+\sqrt{T/Y}\sum_i w_i\int\|u-v\|_2\,d\pi_i(u,v).
                                                                    \tag{2}
$$
因为除了集合外的部分，所有配对都要跨过至少 $\sqrt{Y/T}$。在[零场设定](../discovery/gap.md#一张非负密度)中两边缘质量完全相同。若该设定的 $\sum w_i h_i$ 有正下界，取 $D\to0$ 的列和 $T=\sqrt D$，则任意保留固定正加权质量的耦合，第一距离矩除以 $\sqrt Y$ 至少为 $cD^{-1/4}$。反之，如能给出保留固定正质量而费用至多 $C\sqrt Y$ 的耦合，即得 $D$ 的正下界。

在该零场设定的可积尺度，$n=R^3,\ m_R=n b_R$，光滑非负非零权 $w_i=h(i/R)/m_R$ 可取 $Y\asymp n b_R^2$。实际信号 $q$ 有界，因此对每对输入可用 $\|u-v\|_2^2\le C\|u-v\|_1$。但若只按完整普通桥的一次时间得到 $O(m_R)$ 的一次距离费用，仍多一份 $m_R/Y\asymp b_R^{-1}$，尚不足以执行以上检验。

## 反号对称时的稀疏表示

在[平衡场](../discovery/split.md#平衡场与三个方向)的四分量对称情形，或满足相同反号对称性和 $\operatorname{Var}(F+G-H)\le e^2$ 的一般输入，置
$$
            S_F(U)=\{i:U\in E_i^F\},\qquad
            S_G(U)=\{i:U\in E_i^G\}.
$$
这两个集合互不相交，确定地只需真实的和。对 $B=F,G$ 均有
$$
 \boxed{\begin{aligned}
       &\sup_i\Pr\{i\in S_F(U)\cup S_G(U)\}\le8T ,\\
       &\mathbb E\left(B^--\sum_{i\in S_B(U)} w_i q_i^-\right)^2
                                      \le C(e+\sqrt{D/T+T}).
 \end{aligned}}                                                       \tag{3}
$$
第一行是 (1)。为证第二行，令 $B_*$ 在此段专指另一种标号。取 $S=S_B(U)$。由于 $R^*$ 逐项非负，$\mathbb E(H^-_S)^2\le\mathbb E H^- H^-_S$。与[对差分割 (6)](twin.md#一份线性量分成两色)相同的展开给出误差上界
$$
     C e + \sum_i w_i
           \left[\nu_i^B((E_i^B)^c)+\nu_i^{B_*}(E_i^B)\right] .
$$
两集合不交，故由 (1) 即得。其余所有点上的 $H^-$ 合计也趋于零，只须将两行近似相加再用 $F+G-H$ 的方差界。稀疏性是原律下每点的概率；在两种潜在标记律下，它们分别承载几乎全部对应质量。
