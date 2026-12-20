# 用随机复系数定量分离荷二矩中的对角项

采用[界面条件偶矩](polemoment.md)的三维临界零场最近邻 XY 模型与记号。取自由边界，固定窗后先取热力学极限。设轴向磁谱在全部二进尺度上平坦，取[界面预测](interfaceprediction.md#尺度与半空间)选出的半径 $R=2^j$。记
$$
 z_u=e^{i\theta_u},\qquad K(u)=\langle z_u^2\bar z_0^2\rangle,
 \quad k(r)=K(re_1),\quad Y_R=\sum_{|u|_\infty\le R}K(u),
 \quad w_j=R^3 k(R),\quad \alpha=w_j/Y_R,\quad b^2=k(2R).
$$
[慢变化](whitenoise.md)给 $\alpha\to0$，且 $\alpha^{-1}=R^{o(1)}$。对[界面条件偶矩 (2)](polemoment.md)中任一固定非零、非负平面光滑磁窗 $M$，设
$$
 \mu_R=b^{-1}\langle z_{Re_1}^2\bar M^2\rangle,\qquad
 \mathcal L=\log(1/\alpha).
$$
沿此列充分大的半径有
$$
 \boxed{\qquad
 \frac{\mu_R^2}{\alpha}\ge c\frac{\mathcal L}{\log(e+\mathcal L)},
 \qquad
 \frac{P_{32R}Y_R}{w_j^2}\ge c'\frac{\mathcal L}{\log(e+\mathcal L)} .
 \qquad}                                                             \tag{1}
$$
其中 $P_{32R}$ 是[同窗相遇量](shellcost.md)。第二式由第一式及[分离协方差判据 (13)](contactfree.md#从条件上界到相遇下界)立即得到。常数允许依赖固定磁窗和模型。证明把[定性发散](polemoment.md)中高斯混沌的稠密性替换成显式的有限阶逼近。重点是逼近时不按小块数的次数幂累积误差。

## 两种带权矩

令 $B$ 为以 $e_1$ 为中心、最大范数半径 $1/128$ 的开立方体。在两独立副本上置
$$
 Q_u^*=\cos(2\theta_u)+\cos(2\theta'_u),\qquad
 A(g)=(R^3Y_R)^{-1/2}\sum_u g(u/R)Q_u^*,\qquad g\in C_c^\infty(B).
$$
沿用[两个界面权](polemoment.md#两个界面权)。对右侧的实测试 $D$ 只读这些 $Q_u^*$，定义
$$
 \mathsf P_R[D]=\mu_R^{-1}\lim_N\int H_*\mathbb E_\xi D\,d\nu_N,
 \qquad
 \mathsf D_R[D]=\mu_R^{-1}\lim_N\int H\mathbb E_\xi D\,d\nu_N.
$$
$N$ 为对称自由盒半径。极限由该文 (11) 存在。$\mathsf P_R$ 是关于整体反号对称的概率，$|\mathsf D_R|\le\mathsf P_R$。由同文 (3)、(12) 及权的二范数界，
$$
 \begin{aligned}
 |\mathsf D_R[D]|+|\mathsf P_R[D]|&\le C\mu_R^{-1}\|D\|_{\rm refl},\\
 \|D\|_{\rm refl}^2&=\mathbb E^{\otimes2} D\,\vartheta D,\\
 \mu_R&\ge c\sqrt\alpha,\qquad
 \mathsf D_R[A(h)]\ge c\sqrt\alpha/\mu_R .                           \tag{2}
 \end{aligned}
$$
这里 $\vartheta$ 对第一坐标零面反射，$h$ 是一个固定非负测试，选取该文 (12) 的小窗并乘常数使 $\int h^2=1$。上述各界无需对 $\mu_R/\sqrt\alpha$ 作上界假设。

## 一致到增长次数的偶矩

置 $L=\lfloor\alpha^{-1/32}\rfloor$。以下实测试支撑在 $B$ 内同一固定紧集，满足
$$
 \|g\|_\infty\le C_0,\qquad \|\nabla g\|_\infty\le C_0 L^2 .            \tag{3}
$$
常数 $C_0$ 固定，取到足以包括下文的截断测试。可逐行改变 $C$。设 $\mathcal W(g)$ 为实单位白噪声读数。对偶数 $n\ge2$，有
$$
 \left|\mathsf P_R\left[\prod_{i=1}^n A(g_i)\right]-
 \mathbb E\prod_{i=1}^n\mathcal W(g_i)\right|
 \le (Cn)^{Cn}\alpha^{1/16}.                                         \tag{4}
$$
常数不依赖 $n,L,R$。实部和虚部分别满足 (3) 的复测试同样成立，用复线性延拓并展开即可。

说明次数依赖。对同一实 $g$，在[界面条件偶矩 (4) 的证明](polemoment.md#只保留紧对)中取 $r=\lfloor R\alpha^{7/4}\rfloor$、$s=\lfloor R\alpha^{7/12}\rfloor$。该文 (8)、(9) 的多点常数由[辅助偶极界 (1)](hardycharge.md)至多为 $(Cn)^{Cn}$，因为反射后也只用至多 $2n$ 个标签，展开分副本与分符号至多乘 $4^{2n}$。其余计数及误差如下。

* 最近标签图至多 $n^n$ 张。逐叶和二环求和各用一次固定常数。带树枝、过长二环或锚点过近的项，其总反射范数至多为
$$
 (Cn)^{Cn}(\alpha+\alpha^{9/16}+\alpha^{7/12}).
$$
* 对保留项，替换伴点和最后的 Riemann 求和只需一次差分。按乘积望远镜恒等式，误差至多为
$(Cn)^{Cn} L^2(r/R+1/R)$，另有锚点分离限制的误差 $(Cn)^{Cn}s/R$。把 $(Y_r/Y_R)^{n/2}$ 换成一只多付 $n/2$ 乘 $1-Y_r/Y_R\le C\alpha^{9/16}$。
* 配对数至多 $n^n$。各对是否居中、立方群平均及反射后最左对的选择一共至多再付 $C^n n$。对固定选择只作一次额外的反射分割，余下标签只用一次多点估计。按[居中紧对的误差](polemoment.md#居中紧对的误差)，取平方根后贡献至多为
$$
 (Cn)^{Cn}\alpha^{1/2+7/96}(\log(e/\alpha))^{1/4}.
$$

因此总反射误差至多为 $(Cn)^{Cn}\alpha^{9/16}$，其中 $L^2\le\alpha^{-1/16}$，$R^{-1}$ 比任一固定正次幂的 $\alpha$ 小。用 (2) 作用于减去白噪声常数的测试即得同窗 (4)。对不同实测试按对称多线性式极化，使用 $n^{-1}\sum_i\epsilon_i g_i$，$\epsilon_i=\pm1$，仍满足 (3)，总费用 $n^n/n!$ 可吸收。这给出 (4)。

## 一次随机化取出互异小块

用边长 $1/L$ 的立方块分割空间。在每块内部用光滑因子截断 $h$，在距边界至多 $L^{-2}$ 时取零，距边界至少 $2L^{-2}$ 时取一，导数界为 $CL^2$。所得非零测试记为 $h_1,\ldots,h_J$。它们支撑两两间距至少 $L^{-2}$，又有
$$
 0\le h_i\le h,\qquad
 \int_{\{h\ne\sum_i h_i\}} h^2\le C/L,
 \qquad \max_i\int h_i^2\le C L^{-3}.                               \tag{5}
$$
对 $n\ge2$ 写出有序互异块的乘积和
$$
 S_n(A)=\sum_{i_1,\ldots,i_n\ {\rm distinct}}
       A(h_{i_1})\cdots A(h_{i_n}) .
$$
在每块独立取 $\zeta_i=2e^{i\theta_i}$，角度概率密度为 $(1+\cos\theta)/(2\pi)$。直接 Fourier 积分得
$$
 \mathbb E\zeta_i=1,\qquad \mathbb E\zeta_i^k=0\quad(k\ge2).
$$
因而有多项式恒等式
$$
 S_n(A)=\mathbb E_\zeta A(g_\zeta)^n,qquad
 g_\zeta=\sum_i\zeta_i h_i .                                         \tag{6}
$$
每个点至多一个非零块，故所有 $g_\zeta$ 一致满足复版 (3)。计算 $S_n(A)^2$ 时取两套独立的 $\zeta$，这样可以一次用 (4) 控制整个平方，费用不含 $J^n$。

另一方面，由 (2) 和[多点权 (7)–(8)](polemoment.md#多点求和需要的两种代价)，
$$
 |\mathsf D_R[S_n(A)]|\le
 (Cn)^{Cn}\alpha^{-1/2}
          (\sqrt\alpha L^{13/4})^n .                                  \tag{7}
$$
具体地，在物理格点展开时，取互异块迫使任意两腿相距至少 $R/L^2$，两侧反射距离也有此下界。对每个位置列表，反射范数按每腿 $C b L^{13/4}$ 估计，另乘总体系数 $(Cn)^{Cn}$。每腿的绝对权求和至多 $C R^3/\sqrt{R^3Y_R}$，其中已将所有块加在一起，因为 $\sum_i h_i\le h$。合并 $R^3 b^2\asymp w_j$ 与 (2) 即可。

## 有限阶的 Hermite 逼近

用概率论约定 $\sum_{n\ge0}\operatorname{He}_n(x)t^n/n!=\exp(tx-t^2/2)$。写 $X=A(h)$。在白噪声模型，$\operatorname{He}_n(\mathcal W(h))$ 是 $h^{\otimes n}$ 对应的第 $n$ 阶多重 Wiener 积分，互异块的每一个乘积因正交而已经是 Wick 乘积。故
$$
 \begin{aligned}
 &\mathbb E\left|\operatorname{He}_n(\mathcal W(h))-S_n(\mathcal W)\right|^2\\
 &=n!\left\|h^{\otimes n}-
       \sum_{i_1,\ldots,i_n\ {\rm distinct}}h_{i_1}\otimes\cdots\otimes h_{i_n}
       \right\|_{L^2(B^n)}^2
 \le C n!(n/L+n^2/L^3).                                              \tag{8}
 \end{aligned}
$$
等式也直接由高斯 Wick 配对得到。两个核均对称，第二个核非负且不超过第一个。在乘积概率 $\prod_j h(u_j)^2du_j$ 下，两核不等的区域至多包含在某一坐标落入 (5) 的截断带或某两个坐标落入同块的事件并集中。用 (5) 即得末式。

将 (8) 换到 $\mathsf P_R$ 下，按 (6) 展开，所有非常数矩都是偶阶且至多 $2n$。$\operatorname{He}_n$ 的系数绝对值和至多 $(Cn)^{Cn}$，因此由 (4)，
$$
 \mathsf P_R\left[(\operatorname{He}_n(X)-S_n(A))^2\right]
 \le (Cn)^{Cn}(L^{-1}+\alpha^{1/16}).
$$
由 $|\mathsf D_R|\le\mathsf P_R$、Cauchy–Schwarz 和 (7)，对每个 $n\ge2$，
$$
 \boxed{\quad |\mathsf D_R[\operatorname{He}_n(X)]|
             \le (Cn)^{Cn}\alpha^{1/64}.\quad}                       \tag{9}
$$
确实 $L^{-1/2}\le C\alpha^{1/64}$ 且 $n(1/2-13/128)-1/2\ge19/64$。

## 选取测试次数

由 Hermite 生成式的逆变换，
$$
 X^{2m+1}=(2m+1)!!\,X+
 \sum_{j=1}^m
 \frac{(2m+1)!}{2^{m-j}(m-j)!(2j+1)!}\operatorname{He}_{2j+1}(X).
$$
后一项作用 $\mathsf D_R$ 后由 (9) 绝对值至多为 $(Cm)^{Cm}\alpha^{1/64}$。取
$$
 m=\left\lfloor c_0\,\frac{\mathcal L}{\log(e+\mathcal L)}\right\rfloor
$$
且 $c_0>0$ 固定充分小。于是上式误差与 (4) 对 $2m,2m+2$ 次矩的误差都至多一。利用支配关系和 Cauchy–Schwarz，
$$
 \begin{aligned}
 (2m+1)!!\,|\mathsf D_R[X]|
 &\le 1+|\mathsf D_R[X^{2m+1}]|\\
 &\le1+\sqrt{\mathsf P_R[X^{2m}]\mathsf P_R[X^{2m+2}]}\\
 &\le1+2\sqrt{(2m-1)!!(2m+1)!!}.
 \end{aligned}
$$
所以 $|\mathsf D_R[X]|\le C/\sqrt m$。与 (2) 比较即得 (1)。

本估计仍不能排除 $P_{32R}/w_j\to0$，因为 $\alpha\mathcal L/\log(e+\mathcal L)\to0$。全列磁谱平坦及临界性在二点尺度选择、$\alpha$ 的控制和界面响应下界 (2) 中使用。
