# 用实测二次系数定标后的全动量首项

**研究推导，待复核。** 取同一固定 $\kappa,d$、[同一族反项](restriction.md)及每个充分弱耦合的任意连续聚点。取 $e=\exp(-\ell)/\sqrt d$，$Y=J/c_e$，$c_e=e/(2\pi)$。在[单流谱表示](../diagonal/spectrum.md#谱测度)中记
$$
\Sigma_Y(p)=\Pi_T(p)F_e(r),\qquad
r=|p|^2,\qquad
F_e(r)=\int\frac r{r+M^2}\,d\rho_\ell(M),\qquad
a_e=F_e'(0)=\chi/c_e^2 .
$$
$F_e(0)=0$，$\rho_\ell$ 为非负测度，总质量至多一，质量有一致正下界 $m_0$。也可用[紫外 Maxwell 归一化](../diagonal/maxwell.md#结论)取得精确总量一，以下不依赖这一步。

## 定理

写 $\mu=\sqrt{8\kappa}$，$\tau=1+\mu$，$E(M)=(M^2+1-\mu^2)/(2M)$。则
$$
\boxed{\quad
F_e(r)=\frac{r a_e}{1+r a_e}
-\frac{e^2 r^2}{(1+r a_e)^2}
\left[
\int_\tau^\infty
\frac{1+E(M)^2}{2\pi M^2(r+M^2)}\,dM
+o(1)\right].
\quad} \tag{1}
$$
括号内的余项在 $0\le r<\infty$ 上一致趋零，对各聚点一致。$a_e=1+O(e^2)$，见[单流集中](vector.md#命题)。所以只需读一个真实低频系数即可定出全动量二次响应到电荷二次阶。采用[末层提取为零的中心选择](shift.md#结论)时还可算出 $a_e$ 自身的 $e^2$ 阶位移。这一归一不改变单位电荷，换回 $J$ 时全式乘 $c_e^2$。

选第一项的质量为 $a_e^{-1/2}$。式 (1) 表明在每个固定 $r>0$，与同低频系数的质量单峰相比，真实响应在此阶严格减小。还可在 $r=0$ 逐阶读出逆质量矩，见下文。

## 排除二次阶质量逃逸

对每个固定 $b=d5^{-i}$ 取[差分面](cartesian.md#细化末层时一致的二次修正) $f_b(x)=b^{-3/2} f_1(x/b)$。读数的单质量协方差为
$$
Q_b(M)=\int_{\mathbb R^3}
|\Pi_T(k)\widehat f_1(k)|^2\frac{|k|^2}{|k|^2+b^2 M^2}
\,\frac{d^3 k}{(2\pi)^3}.
$$
它关于 $M$ 递减。横向分量非零，故当 $b$ 足够小时 $Q_b(1)\ge c$ 且 $Q_b(1)-Q_b(b^{-1})\ge c$。在 $[m_0,2]$ 上，$Q_b$ 的一、二阶导数均为 $O(b^2)$。确实可由 $C b^2|\widehat f_1(k)|^2/|k|^2$ 支配，因 $f_1$ 有界紧支，此函数可积。

令 $s=M^{-2}$。由[式 (1)–(2)](vector.md#命题)可用质量平方 $x=M^2$ 作低阶 Taylor 比较。在 $M\le 2$ 的部分，
$$
\left|\int_{M\le2}(Q_b(1)-Q_b(M))\,d\rho_\ell(M)\right|
\le C_d b^2 e^2 .
$$
具体地，在 $|x-1|\le1$ 用关于 $x$ 同样的导数界及已知一、二阶矩，剩下区段的质量 $O_d(e^2)$ 且被积函数 $O(b^2)$。这里 $C_d$ 是原固定粗格距下的常数，与 $i$ 无关。

把 $Q_b(1)-\mathbb E Y(f_b)^2$ 分成总量亏损项、$M\le2$ 的读数差及其余非负部分。由[笛卡尔标签估计 (1)](cartesian.md)即得
$$
\boxed{\quad
\limsup_{\ell\to\infty}
\frac{1-\|\rho_\ell\|+\rho_\ell([1/b,\infty))}{e^2}
\le C_d b\log(2/b).
\quad}\tag{2}
$$
因此在先取 $\ell\to\infty$ 后，以固定高度序列 $i\to\infty$ 就能排除二次阶的总量亏损及高质量逃逸。这里不能只用一个与电荷无关的正阶质量矩上界来除以 $e^2$。

## 紧区间上的正测度

令 $\lambda_e$ 为 $\rho_\ell$ 按 $s=M^{-2}$ 推前后再补 $(1-\|\rho_\ell\|)\delta_0$ 的概率测度，支在 $[0,m_0^{-2}]$，其均值为 $a_e$。由[固定反项下的局部弱收敛](restriction.md#全部有限质量区间)和 (2)，
$$
\frac{(s-1)^2}{e^2}\,d\lambda_e(s)
\ \Longrightarrow\
d\gamma(s)=
\left(M\mapsto M^{-2}\right)_*
\left[\mathbf1_{M>\tau}\frac{1+E(M)^2}{2\pi M^4}\,dM\right].
\tag{3}
$$
在 $M=1$ 处直接用 $(M^{-2}-1)^2/(M-1)^2=(M+1)^2/M^4$。$\gamma$ 是有限正测度，且 $\gamma(\{0\})=0$。由 (3) 有 $\int|s-1|\,d\lambda_e=O(e)$，而 $a_e-1=O(e^2)$，所以 (3) 左端还可改用 $(s-a_e)^2$，两者在总变差上相差 $O(e)$。

最后对每个 $r\ge0$ 有精确余项
$$
\frac{rs}{1+rs}-\frac{ra_e}{1+ra_e}
-\frac{r(s-a_e)}{(1+ra_e)^2}
=-\frac{r^2(s-a_e)^2}{(1+rs)(1+ra_e)^2}.
$$
对 $\lambda_e$ 积分，一次项消失。以 $(1+rs)^{-1}$ 测 (3)，得到 (1) 的积分系数。对 $r$ 在任一紧区间上，由等度连续性收敛一致。对大 $r$，该测试非负且递减，$\gamma$ 在零无原子，故可先取固定大 $r_0$ 控制 $r\ge r_0$ 的全部尾项。这给全动量一致性。在 $|r|<m_0^2$ 的任意复紧子盘，测试函数一致有界且全纯，故同样有局部一致收敛并可逐阶求导。

特别地有无未知质量位移的严格量
$$
\lim_{\ell\to\infty}
\frac{\int M^{-4}d\rho_\ell(M)-a_e^2}{e^2}
=\int_\tau^\infty\frac{1+E(M)^2}{2\pi M^4}\,dM>0.
$$
更一般地，若 $h$ 在 $[0,m_0^{-2}]$ 上二次连续可微，则
$$
\lim_{\ell\to\infty}
\frac{\int h(s)\,d\lambda_e(s)-h(a_e)}{e^2}
=\int\frac{h(s)-h(1)-h'(1)(s-1)}{(s-1)^2}\,d\gamma(s),
$$
商在 $s=1$ 处连续延拓。这由以 $a_e$ 作基点的二阶差商一致收敛得出。
