# 整个磁隙管域的复展开与局部概率

**条件定理，研究推导待复核。** 用[共同复圆盘](disk.md)的三维零场自由真空净流极限 $X$、$Z_L=(X(F_j(\cdot/L)))_{1\le j\le k}$、$V_L$ 和 $M_L(z)$。假设 $\beta_\chi$ 的标准柱曲率一致有界，$\beta_\chi/2\le b_R\le\beta_\chi$，同列物理磁质量趋于 $0<\mu<\infty$。对 $s\in\mathbb R^k$ 记
$$
       F_s=\sum_j s_j F_j,\qquad
       d(F_s)=\inf_{\phi\in C_c^\infty}\|F_s+\nabla\phi\|_\infty ,
       \qquad
       \mathcal U=\{s:d(F_s)<\mu\}.
$$
这是包含原点的凸开集。则对每一紧集 $K\subset\mathcal U+\mathrm i\mathbb R^k$，有
$$
 \boxed{\quad
      \log M_L(z)=\sum_{j=1}^m
                  \frac{\kappa_{2j}(z\cdot Z_L)}{(2j)!}
                        +O_{K,m}(L^{1-2m}),\qquad z\in K .
         \quad}                                                       \tag{1}
$$
对每个固定 $m\ge1$ 成立，允许任意固定次复偏导。充分大 $L$ 时该紧集的一个邻域中没有零点，取由实轴延来的对数。这里只说每个紧集，不主张在同一个 $L$ 下整个无界管域都没有零点。

令 $B_j=\operatorname{curl}F_j$，$\Sigma_{ij}=a_2\int B_i\cdot B_j$。若 $\Sigma$ 正定，则[高斯密度比值展开 (1)](saddle.md)在 **$\mathcal U$ 的每个实紧子集** 一致成立，仍有任意固定阶的相对误差。单窗时，令 $\sigma^2=\Sigma_{11}>0$，则
$$
 \boxed{\quad
   \frac{\Pr(Z_L>vL)}{\overline\Phi(v\sqrt L/\sigma)}
    =1+\frac1L\left[
       -\frac{b_2 v^2}{2\sigma^4}\int|\nabla B_1|^2
        +\frac{a_4 v^4}{24\sigma^8}\int|B_1|^4
                  \right]+O(L^{-2})
           \quad}                                                     \tag{2}
$$
一致于任意 $0\le v\le v_*<\mu\sigma^2/d(F_1)$。$\overline\Phi$ 为标准高斯上尾。更高阶仍由[单窗尾公式](saddle.md#单窗的尾比值)给出。对圆环测试，该开剂量域不能扩过 $\mu/d(F_1)$ 而仍让 (1) 的二次主项有效，见[精确长波压强 (1)](vortex.md)。

## 不放大实剂量的复比较

有限图上给任意两张实边表 $A,B$。$M(A)=\mathbb E e^{(I,A)}$ 以复线性延拓。则
$$
                 \boxed{\qquad
                      |M(A+\mathrm i B)|\le M(A)\,M(\mathrm i B).
                        \qquad}                                      \tag{3}
$$
取[双角和差恒等式 (2)](../../../ising-to-o-n/work/walsh/finite/opposite.md#任意相位)的纯虚相位记号。记
$$
      H_n(z)=\int\prod_e
                   \cos(D_e\theta-\mathrm i z_e)^{n_e}\,d\theta.
$$
有限图对任意复表 $z,w$ 有
$$
       M(z+w) M(z-w)
           =Z(0)^{-2}\sum_n
                      \left(\prod_e (2J_e)^{n_e}/n_e!\right)
                                            H_n(z) H_n(w).
$$
共同角反号给 $\overline{H_n(z)}=H_n(\bar z)$。令 $z=w=(A+\mathrm i B)/2$，对每个平方逐项取模，恰把第二份换成 $\bar z$。再合并就得 (3)。相比只用[单虚偏移比较](../shell/gram.md#虚偏移的平方比较)，这里的实指数剂量没有变成两倍。全部有限实指数矩使 (3) 可对任意给定 $L$ 传到 $X$。

## 在整个管域传播精度

令
$$
                 W_L(z)=M_L(z)e^{-z^{\mathsf T}V_Lz/2}.
$$
由 (3)，$|W_L(s+\mathrm i u)|\le W_L(s)W_L(\mathrm i u)$。对 $s$ 在 $\mathcal U$ 内的紧集，第一因子由[扣除方差后的常数界](bounded.md)一致有界。对 $u$ 在任一实紧集，第二因子由[实相位的切胞界 (2)](real-angle.md)一致有界。故整个管域有局部一致界。又 $W_L(0)=1$。

以 $\mathcal K$ 为从原点到 $K$ 的全部闭线段之并。因管域开且凸，$\mathcal K$ 有紧含于其中的固定正厚度邻域。按[竖条扩展](disk.md#固定宽度的竖条)，比较 $W_L$ 与
$$
             \exp\left\{\sum_{j=2}^n
                     \frac{\kappa_{2j}(z\cdot Z_L)}{(2j)!}\right\}.
$$
二者在上述邻域一致有界，差在一个固定原点球上是 $O_n(L^{1-2n})$。沿 $\mathcal K$ 内各线段的有限串重叠球使用三圆不等式，差在一个略小邻域上为 $O_{K,n}(L^{(1-2n)c_K})$，$c_K>0$ 只依赖紧集与传播几何。给 $m$ 取足够大的 $n$，再用[动量次数](coefficient.md#动量次数)舍去 $j>m$，即得 (1)。因为 $W_L$ 在该邻域趋于一，所取对数及所有微分都有明确定义。

## 反演不再需要小实偏置

对所有实 $s,u$，由 (3) 和[全频特征函数上界](density-law.md)，
$$
         |M_L(s+\mathrm i u)|/M_L(s)
                \le M_L(\mathrm i u)
                \le \exp\{-c\min(L|u|^2,(L|u|)^{3/2})\}.
$$
最后一步用模梯度线性无关性。左边第一个上界甚至不需要 $s\in\mathcal U$。因此在 [Fourier 反演](saddle.md#密度反演)中，对任一 $s\in\mathcal U$ 的紧集，先用 (1) 处理 $|u|\le1$，其余直接按此式积分。得到同样的高斯密度比值和全部修正多项式。单窗尾比值只需把该文的上截断点换成任一 $v_{**}\in(v_*,\mu\sigma^2/d(F_1))$，其外真尾以 $s=v_{**}/\sigma^2$ 取实指数上界，故相对 $v\le v_*$ 的高斯尾为指数小量，得 (2)。
