# 微弱振幅观测后的单分量二点平方和

本页取零场铁磁 XY，先在任意有限自由图上证明，再传到自由无限体积的有限窗。目标是只用两点函数检验同窗四阶亏损。在荷二投影有正下界时，给出一个随机单点权下的二点充分条件。随机权只需一个轴上的平方自旋，任意固定的观测强度都可以，甚至允许强度随四阶亏损一起趋零。

## 记号与结论

写 $X_i=\cos\theta_i,\ Y_i=\sin\theta_i$，取非负有限权 $f$，使 $\mathbb E X_f^2=1$，并记

$$
 F=X_f^2,\quad U=\frac{X_f^2-Y_f^2}{2},\quad U_\perp=X_fY_f,\qquad
 D=3-\mathbb E X_f^4,\quad G_{ij}=\mathbb E X_iX_j.
$$

$G$ 为单分量二点，点积二点为 $2G$。在有限非空集合 $I$ 上取 $w_i>0$，记

$$
 q_i=\cos 2\theta_i,\qquad H=\sum_{i\in I}w_iq_i,\qquad
 \mathbb E H^2=1,\qquad L=\mathbb E FH=\mathbb E UH .
$$

在实轴振幅上观察
$$
 O_i(t,d)=\sqrt{t d_i}\, q_i+Z_i,\qquad \sum_{i\in I}w_i^2/d_i=1,\quad d_i>0,
$$
其中 $Z_i$ 为独立于自旋的独立标准实高斯。给定报告 $O$ 后，记
$$
 S_{ij}=\mathbb E[X_iX_j\mid O],\qquad
 P_i(t,d)=\mathbb E[S_{if}^2],\qquad
 W=\operatorname{diag}(w_i)_{i\in I}.
$$
矩阵 $S$ 可以取在全部点上，夹 $W$ 时只用 $I$ 上的主子矩阵。给定 $O=o$ 后，条件律相对原律正比于
$$
 \prod_{i\in I}\exp\big(\sqrt{td_i}\,o_i q_i-td_i q_i^2/2\big).
$$
它仍保留两个坐标轴的分别反号，故 $S$ 也是条件协方差。本文所有平均都采用上述真实报告律。

**定理。** 若 $L\ge\ell>0$，则有仅依赖 $\ell$ 的 $c_\ell,C_\ell>0$。记 $\Delta=D(1+\log(2/D))$。对任意事先指定的轮廓 $d^0$ 和任意 $T\ge C_\ell\Delta$，
$$
\boxed{
 \frac{c_\ell}{\Delta}
 \ \le\ \left(\sum_{i\in I}w_i P_i(T,d^0)\right)^2
 \ \le\ 3\,\mathbb E\|\sqrt W S\sqrt W\|_{\rm op}^2
 \ \le\ 3\sum_{i,j\in I} w_iw_j\,\mathbb E S_{ij}^2 .
}                                                           \tag{1}
$$
中间与右端的 $S$ 均取 $(T,d^0)$。这里 $0<D\le2$，上界是 Jensen，下界可用[同窗三腿下界](../dimer-hit/rigidity.md#三条同窗腿的增强)。式 (1) 第一项还可把 $P_i(T,d^0)$ 换成
$$
 \frac12\|\mathbb E[\sin(2\theta_i) U_\perp\mid O(T,d^0)]\|_2 .
 \tag{2}
$$

## 证明

以下先固定任一 $d$。写帽号表示给定 $O(t,d)$ 的均值，设
$$
 b_i(t,d)=\widehat{\sin(2\theta_i)U_\perp},\qquad
 c_i(t,d)=\widehat{q_i U}-\widehat{q_i}\widehat U,\qquad V(t)=\mathbb E\widehat U^2 .
$$
整体旋转给 $\mathbb E U^2=1-D/3\le1$。由[交叉响应式 (1)](../switch/visit/transverse.md#交叉响应)，
$$
 \mathbb E[\widehat U\widehat H]\ge L-C\sqrt{\Delta/t}.
$$
这里用 $\operatorname{Var}(\mathbb E[F\mid q_I])\le2$。因 $\mathbb E\widehat H^2\le1$，取 $t_0=C_*\Delta/\ell^2$，$C_*$ 足够大且绝对，即有 $V(t)\ge \ell^2/4$ 对每个 $t\ge t_0$ 成立。

把交叉响应的两槽都取为 $U$，得
$$
 V'(t)=\sum_i d_i\mathbb E c_i^2,\qquad
 V(t)=t\sum_i d_i \mathbb E[b_i c_i].
 \tag{3}
$$
第一式是观测鞅的二次变差，用 $t\sqrt{d_i}q_i+B_i(t)$ 作连续时间报告，后验只依赖终点。第二式在固定噪声下对 $U_\perp\widehat U(O)$ 作整体角微分 $\tfrac12\sum_j\partial_{\theta_j}$，用 $\partial_{o_i}\widehat U=\sqrt{td_i}\,c_i$。于是
$$
 V(t)^2\le t^2 V'(t)\sum_i d_i\mathbb E b_i(t,d)^2.
$$
每项 $\mathbb E b_i(t,d)^2$ 随各坐标剂量 $td_j$ 不减，因为较弱报告可由较强报告加独立高斯噪声模拟。对 $t\in[t_0,2t_0]$ 积分，
$$
 \frac1{2t_0}\le \left(\sum_i d_i\mathbb E b_i(2t_0,d)^2\right)
 \big(V(t_0)^{-1}-V(2t_0)^{-1}\big)
 \le \frac4{\ell^2}\sum_i d_i\mathbb E b_i(2t_0,d)^2 .
 \tag{4}
$$

**从平方和到一次和。** 固定原定轮廓 $d^0$，取 $T\ge4t_0$。令 $a_i=\|b_i(T,d^0)\|_2+\epsilon$，$\epsilon>0$，$A=\sum_i w_i a_i$，$d_i^*=Aw_i/a_i$。这使 $\sum_i w_i^2/d_i^*=1$，并使 $\sum_i d_i^*a_i^2=A^2$。为避免选出的轮廓在某些坐标过强，再置
$$
 e_i=\min(d_i^*,d_i^0),\qquad d_i=e_i\sum_j w_j^2/e_j .
$$
因 $1\le\sum_j w_j^2/e_j\le2$，得到合格的 $d$，逐项有 $2t_0 d_i\le T d_i^0$ 且 $d_i\le2d_i^*$。对这个 $d$ 应用 (4)，利用信息单调性，
$$
 \frac{\ell^2}{8t_0}
 \le\sum_i d_i\mathbb E b_i(2t_0,d)^2\le2 A^2 .
$$
令 $\epsilon\downarrow0$ 即得 (2) 替换下的下界，常数可取 $c_\ell=\ell^4/(64C_*)$。这里改变轮廓的是证明中的一次辅助试验。结论仍对原来预先指定的轮廓成立。

**单分量二点控制。** 给定整幅 $q$ 后两组符号条件独立。写 $R_i=\mathbb E[X_iX_f\mid q]$、$R'_i=\mathbb E[Y_iY_f\mid q]$。两者均非负，前者递增，后者递减。由[振幅的 FKG 格条件与后验](../switch/observation.md#振幅的偏序)，
$$
 0\le b_i=2\,\widehat{R_i R'_i}\le2\,\widehat R_i\widehat R'_i .
$$
$\widehat R_i$ 对报告逐坐标不减，$\widehat R'_i$ 不增，因为对报告求导为与该坐标振幅的条件协方差乘非负系数。报告本身也正关联，因为它是正关联的振幅与独立噪声的逐坐标递增函数。再用一次反向相关及交换 $X,Y$ 的对称性，
$$
 \mathbb E b_i^2\le4\,\mathbb E\widehat R_i^2\,\mathbb E(\widehat R'_i)^2
   =4 P_i^2 .
$$
最后 $S$ 半正定，对任意实向量 $v$ 都有 $(v^{\mathsf T}\sqrt W S_{\bullet f})^2\le S_{ff}\,v^{\mathsf T}\sqrt W S\sqrt W v$，故
$$
 \sum_i w_i P_i\le \mathbb E\left[S_{ff}\|\sqrt W S\sqrt W\|_{\rm op}\right]
 \le \sqrt{3\,\mathbb E\|\sqrt W S\sqrt W\|_{\rm op}^2},
$$
其中 $\mathbb E S_{ff}^2\le\mathbb E X_f^4\le3$。再用算子范数至多为 Hilbert–Schmidt 范数，完成 (1)。

## 临界立方体

令 $I$ 为含 $n$ 点的立方体，取 $\chi_2=n^{-1}\mathbb E(\sum_{i\in I}q_i)^2$，$w_i=(n\chi_2)^{-1/2}$，$d_i^0=1/\chi_2$。在 $\beta_\chi$ 的自由态上先固定有限窗再取热力学极限。后验分母对固定报告严格正，观测的高斯平移在固定窗内一致有界，(1) 可由有限自由盒传递。若沿一列 $L\ge\ell>0$ 且 $D\to0$，则任意固定 $T>0$ 以及 $T=C_\ell\Delta$ 均有
$$
 \frac{1}{n\chi_2}\sum_{i,j\in I}\mathbb E[S_{ij}(T)^2]
 \ge \frac{c_\ell}{3\Delta}\longrightarrow\infty .                 \tag{5}
$$
若 $\sum_{i,j\in I}G_{ij}^2\lesssim n\chi_2$，则左边零剂量时一致有界。由此检验非高斯性只需在一个固定的任意小正剂量，证明后验二点平方和仍然同阶。更弱地，仅控制 (1) 中的算子范数二次矩即可。荷二相关与普通二点平方可比且平方尾紧的尺度上，$L$ 的下界可由[荷二投影比较](../switch/junction.md#一个有限窗的二择判据)得到。

该证明没有给出正剂量的统一上界。它使用任意温度下成立的振幅和角度恒等式，临界性只在应用时进入尺度选择、泡图和极限传递。对于荷二投影趋零的序列，还须另找检测量。
