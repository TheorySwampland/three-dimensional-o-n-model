# 从带荷热场读取质量轴上的总下降量

**研究推导，待复核。** 写 $\mu_b=-d m_b$ 为[点单极质量的正测度](escape.md#作为正测度的热响应)，$b\ne0$。本页给全部实轴上通过有限域局部热场取出这份测度的公式，并记录深窗和校准端点附近的量纲与两面界。

## 两次极限保留折点

固定任意质量 $a$ 的一侧。取 $Q_L$ 为含原点的递增立方耗尽，$p_R$ 是时间间距 $R$ 的点对。先在 $a$ 基线上增加 $(r-a)\mathbf1_{Q_L}$，改权后的对数响应为
$$
 B_{a,L,R}(r)=\frac1{2e}\left(
      \mathbb E_{0}^{(r,L)}T(\mathbf1_{Q_L})
       -\mathbb E_{p_R}^{(r,L)}T(\mathbf1_{Q_L})\right)\ge0 .
$$
正性由[热场随机序](dose.md#热场的随机序)在同一改权后取得。$B_{a,L,R}$ 是按各自改后真空作分母的点对对数关于 $r$ 的真导数。则对全轴上任意紧支连续测试，
$$
 \boxed{\qquad
            \mu_b=\lim_{R\to\infty}\lim_{L\to\infty}
                       R^{-1}B_{a,L,R}(r)\,dr .
 \qquad}                                                            \tag{1}
$$
确实原函数 $\log S_{a+(r-a)\mathbf1_{Q_L}}(p_R)$ 在每个固定 $R$ 的质量紧段上一致有界且不减。按[中性点组的极限 (1)](fill.md#中性点组)，在 $r<a$ 时趋于 $r+$，在 $r>a$ 时趋于 $r-$。其与固定的右连续版本只在至多可数处不同。分部积分和有界变差给第一次极限，第二次用[谱底热测度 (2)](escape.md#作为正测度的热响应)。这也包括 $a$ 自身处可能的跳点。若 $a<r_1<r_2$，还可直接对区间积分，得到
$$
       \lim_{R\to\infty}\lim_{L\to\infty}\frac1R
             \int_{r_1}^{r_2} B_{a,L,R}(r)\,dr
                 =m_b(r_1-)-m_b(r_2-)=\mu_b([r_1,r_2)).
$$
因两端先趋于左侧的固定距离读数，而取长传播后给左连续的谱底。另一种按时间先取谱底的表示见[静态横截面的剂量](static.md#一个固定空间表的质量剂量)。在[有隙段](sensitivity.md#全空间导数)不必先改有限域，(1) 内层可换成齐次的全空间热响应积分。

## 校准变换

对[两份相容参数](../diagonal/calibration.md#结论) $A,B$，记
$$
         e'=e/\sqrt\lambda,\qquad
          \iota(u)=a_{AB}+\lambda^2 u,\qquad t=\iota(u).
$$
由[点乘子重标 (4)](../mass/corridor.md#定标点单极的高度变换)，$m_b^A(t)=\lambda m_b^B(u)$。对固定点表 $p$，以 $\lambda_*p$ 表把各位置乘 $\lambda$。则
$$
 \boxed{\begin{aligned}
   \mu_b^A&=\lambda\,\iota_*\mu_b^B,\qquad
   D^A_{t,p}(f)=\lambda^{-2} D^B_{u,\lambda_*p}(f(\cdot/\lambda)),\\
   D^A_{t,p}(x)&=\lambda D^B_{u,\lambda_*p}(\lambda x),\qquad
   a_b^A(t)=\lambda^{\Delta_b}a_b^B(u).
 \end{aligned}}                                                     \tag{2}
$$
第一项取分布导数。第二项因为附加逐点增量 $h f$ 在 $B$ 中为 $h\lambda^{-2} f(\cdot/\lambda)$，固定在同一最细格上就有闭性及全配分恒等式。点乘子之比不读 $h$，求导得式。第三项按密度几乎处处理解，最后一项取二点平台平方根。于是 $m_b/e^2$、$\mu_b/e^2$ 都可在共同坐标 $(t-t_e^\diamond)/e^4$ 中读取，改变相容的停止高度不改变这两份无量纲数据。若有[孤立壳的严格斜率](tube.md#孤立壳的严格斜率)，其系数按 $\Gamma_b^A(t)=\lambda^{-1}\Gamma_b^B(u)$ 变换。

## 总量的两面界

取[质量窗口](../mass/corridor.md#结论)的 $A_\pm$，必要时将常数增大。在固定 $\kappa,d$、共同参考、$e$ 充分小下，存在固定 $K>1$ 使对每个 $z\ge A_-e^4$、每个非零整数 $b$ 都有
$$
 \boxed{\begin{aligned}
   \mu_b([t_e^\diamond-Kz,t_e^\diamond-z))
                 &\asymp |b|\,z/e^2,\\
   \mu_b([t_e^\diamond-A_-e^4,t_e^\diamond+A_+ e^4))
                 &\asymp |b|\,e^2 .
 \end{aligned}}                                                     \tag{3}
$$
第一式由[深窗的全荷两面界 (2)](../mass/trial.md#结论)，取 $K$ 至少为上界和下界常数比的两倍。第二式仍用左端两面界，右端质量在两侧均为零。各式都在同一电荷下先取连续极限。由 (1)，这也给出每单位轴长的实际热场均值差，需按整个质量区间积分。第一式还允许直接取齐次响应，第二式用有限域公式不预设可能的临界区有隙。

若第一式的一段有共同孤立壳间距且无跳点，则由[光滑斜率](slope.md#在质量区间上)可把 $\mu_b$ 换成 $\Gamma_b(t)\,dt$，平均斜率与 $|b|/e^2$ 同阶。无此额外条件，(3) 控制的是总量，未得到各点导数的同阶估计。这里 $t_e^\diamond$ 的角色是校准原点，尚未由此识别零隙或有序平台的真实门槛。
