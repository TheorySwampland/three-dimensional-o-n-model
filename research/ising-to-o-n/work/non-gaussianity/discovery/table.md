# 零场短报告同时分开两块的全部磁矩

**研究推导，待复核。** 取 $N=3,4$、W 和[可积纪录](../polar/moment.md)，$1<\rho<3/2$。沿[磁链子列](../polar/all.md#恢复全部含磁腿的词)取限。本页回到零场，得到同一组报告选点作用下的全磁矩公式。大纵场的[方差取等](split.md)只用于另一项检验，此处不加纵场。

## 设置与结论

令 $A,B$ 是两块色空间，各维数为 $d,e\le2$，$p=d/N,\ p'=1-p$，$q_i=|P_A s_i|^2-p$。固定光滑非负紧支测试 $h$，$w_i=h(i/R)/m_R$，$H=\sum w_i q_i$。先取 $w_i>0$ 的点集 $I$。取[线性方差控制的报告](budget.md#一次分配)，$\delta=1$，$r_i=|I|w_i^2$。也可对 $\delta\le1$ 及该页允许的任何 $r_i$ 使用。$T=T_R\to0$，速率在下文指定。$\sigma$ 为独立均匀的 $[0,T]$ 中时刻，横线表减去给定 $\sigma$ 及所见报告后的均值。

存在一份只读这些报告的点集 $S\subseteq I$，对所有固定的 $0\le k\le h$ 光滑测试和所有固定的实磁窗多项式 $P$ 有
$$
 \boxed{\begin{aligned}
      \mathbb E_\sigma[\overline{H_S(k)}\,P]
         &\longrightarrow
                \frac{\alpha p'}2\,\mathbb E_G[Q_A(k)P],\\
      \mathbb E_\sigma[\overline{H_{S^c}(k)}\,P]
         &\longrightarrow
               -\frac{\alpha p}2\,\mathbb E_G[Q_B(k)P],\\
        H_E(k)&=\frac1{m_R}\sum_{i\in E}k(i/R)q_i,\qquad
             Q_A(k)=\sum_{j\in A}\int k(x){:X_j(x)^2:}\,dx .
 \end{aligned}}                                                       \tag{1}
$$
右侧的 $P$ 用相应高斯磁场，$X_j$ 按每个实色带 $\sqrt2$ 的规范。$j$ 遍历该块正交基，$Q_B$ 同理。收敛在每个固定有限阶范数下。可允许 $|k|\le C h$，用 $C h\pm k$ 即可。要求同一个 $S$ 处理所有固定测试，不在误差中对任意格距依赖的测试取上确界。

因此一枚标量读数的磁投影满足
$$
 \boxed{\quad
     \overline{H_S(k)}-p'\overline{H_I(k)}
          \quad\text{在普通磁多项式上的投影趋向}\quad
                  \frac{\alpha p p'}2\big(Q_A(k)+Q_B(k)\big).
       \quad}                                                        \tag{2}
$$
右侧是完整的旋转标量 Wick 平方。任何预先给定的同种点集在这个标量方向上的投影都为零，因为每点 $q_i$ 是无迹张量。这里的选集只看一个按[全函数上界](budget.md#全部函数的小时间上界)最大相关平方至多 $T$ 的通道。这个通道不能直接预测右侧本身。

## 同一个选集

写 $\mathcal A$ 为以下非负递增的振幅函数。若 $A$ 只含一轴，取非负磁窗的任意偶数个磁腿乘积的条件角均值。若含两轴，写 $\zeta=X_1+\mathrm i X_2$，取任意平衡的 $\zeta,\bar\zeta$ 非负磁窗乘积的条件角均值。按 Ising 的 Griffiths 或 XY 的 Fourier 展开和 Ginibre，这些函数实、非负、按 $a_i=|P_A s_i|^2$ 递增，包括显式半径因素。$B$ 块相应函数族 $\mathcal B$ 都递减。它们有一致固定高矩，由 Jensen 及普通实 Wick 上界。两块给定振幅后独立。由 W，每对 $\varphi\in\mathcal A,\psi\in\mathcal B$ 都满足
$$
          0\le D(\varphi,\psi)=-\operatorname{Cov}(\varphi,\psi)
                             \longrightarrow0 .
$$
先用非负光滑磁窗的一份可数稠密表，支撑限于递增的有界盒。可选两组严格正的可和权 $b_j,d_j$ 使
$$
        F_*=\sum b_j\varphi_j,\qquad G_*=-\sum d_j\psi_j
$$
的各固定阶范数一致有界，且 $D_*=\operatorname{Cov}(F_*,G_*)\to0$。例如在所取有限图列上给第 $j$ 项的系数再除以一加该项至第 $j$ 阶范数的全列上界即可。也可逐层只取有限多个函数后作对角选择。取任意 $D_*/T\to0$ 的 $T\downarrow0$。

令 $S=\{i:c_i^{F_*}(\sigma)\ge c_i^{G_*}(\sigma)\}$，$c_i^L=\operatorname{Cov}_\sigma(L,q_i)$。两后验均值的创新协变差积分至多 $D_*$，故
$$
 \begin{aligned}
  \mathbb E\sum_i w_i\min(c_i^{F_*},c_i^{G_*})
     &\le \left(\mathbb E\sum_i w_i^2/\lambda_i\right)^{1/2}
                    (D_*/T)^{1/2}\to0 .
 \end{aligned}                                                       \tag{3}
$$
第一因子由 $\mathbb E\operatorname{Var}_\sigma H+\delta\le\mathbb E H^2+1$ 控制。每一项后验协方差都保留指定的符号，因此对各固定 $\varphi,\psi$，
$$
   \mathbb E\operatorname{Cov}_\sigma(H_{S^c}(k),\varphi)\to0,\qquad
   \mathbb E\operatorname{Cov}_\sigma(H_S(k),-\psi)\to0 .            \tag{4}
$$
在两式中加入绝对值也成立。另一方面，$H_I(k)$ 与 $\varphi,\psi$ 的后验协方差均趋于各自原图极限，用[后验收缩 (3)](budget.md#全部函数的小时间上界)于相应固定函数及其乘积即可。故得到 (1) 在单块磁词上的结论。

## 可在另一块乘任意磁词

首先 $\overline{H_S(k)}$ 在联合律中有全部固定高矩。事实上条件于报告，若 $V,W$ 是两个递增函数，有
$$
    \mathbb E_\sigma|\overline V|^l
                         \le\mathbb E_\sigma|\overline{V+W}|^l
                                      \qquad(l\ge2).
$$
用凸函数在 $\overline V$ 处取切线，余项的一次期望非负，由 FKG 即得。取 $V=H_S(k), W=H-H_S(k)$，再用[二荷矩上界](../../large-charge/tensorhardy.md#结论)即可。各个 (4) 也就可以插值到任意固定有限阶范数。

给定报告后，把 $V=\overline{H_S(k)},\varphi$ 都单调截在 $[-K,K]$ 内，记为 $V_K,\varphi_K$。两个函数 $K(V_K+\varphi_K)\pm V_K\varphi_K$ 递增。故
$$
 |\operatorname{Cov}_\sigma(V_K\varphi_K,-\psi)|
 \le K\big(\operatorname{Cov}_\sigma(V,-\psi)
                         +\operatorname{Cov}_\sigma(\varphi,-\psi)\big).
$$
这里也用了截断后的协方差不增，因为所去掉的部分仍递增。右侧在固定 $K$ 时趋零于一次范数，由 (4) 及两块平均后验协方差不超过 $D(\varphi,\psi)$。用高矩去尾即可得到
$$
       \mathbb E_\sigma[V\varphi\psi]
              -\mathbb E_\sigma[V\varphi]\mathbb E_\sigma\psi\to0.
$$
$S^c$ 交换两块使用，注意两组的单调方向。给定振幅后两块独立，报告不再读角度，故这些乘积可还原成原始的磁腿。实磁词由复线性组合得到，不平衡的项因角对称为零。任意其它固定光滑磁窗在共同紧盒内作一致逼近，用非负窗拆分和原磁高矩传递。最后单块的零场极限由[含磁腿的全色公式](../polar/all.md#恢复全部含磁腿的词)给出，$P_A-pI$ 的两块特征值为 $p',-p$。这就证明了 (1) 和 (2)。$Q_A,Q_B$ 的平方场用[有限磁二次型逼近](../insert/polynomial.md#只减一个实轴的平方)的同一 $L^2_{\rm loc}$ 论证。
