# 任意非负窗的正预测与分隔信号

**研究推导，待复核。** 沿用[小算子范数割](weak.md)的有限铁磁 XY 以及 $D,S,A,C,B,G,p,d,\rho$。这里不按 $w$ 的支撑基数估计。记
$$
      Q=G_{DD}-M_S,\qquad H=G_{SS},\qquad
      \mathcal P(w)=\sup_{h\ge0,\ \operatorname{supp}h\subseteq S,\ h\ne0}
                                   \frac{G(w,h)}{\sqrt{G(h,h)}}.
$$
$Q$ 的矩阵元是整条普通桥触及 $S$ 的质量。$S$ 为空时 $\mathcal P=0$。当 $d>0$ 时置
$$
   r_w=\frac{p^{\mathsf T}Hp}{p^{\mathsf T}Cp},\qquad
   b_\rho =
   \begin{cases}
   1-\rho^2/(1-\rho^2)^2,&0\le\rho\le1/2,\\
   5/(18\rho),&\rho>1/2 .
   \end{cases}
$$
$r_w$ 是在给定非负表 $p$ 上从自由删除侧到全图的方差放大比。$\rho<1$ 时有 $1\le r_w\le(1-\rho^2)^{-1}$。对 $d=0$ 的源取 $r_w=1$。

## 无支撑限制的结论

对任意两个 $D$ 上非负实表 $w,v$，有
$$
 \boxed{\quad
     Q(w,v)\le\frac{r_w r_v}{b_\rho^2}\,\mathcal P(w)\mathcal P(v).
     \quad}                                                        \tag{1}
$$
实际上只须在 $\mathcal P$ 上使用各自的 $p=B^{\mathsf T}Aw$ 或 $B^{\mathsf T}Av$。尤其当 $S$ 分隔两窗时，$Q(w,v)=G(w,v)$。若 $\rho\le1/2$，(1) 的常数至多 $144/25$，也可在 $\rho\downarrow0$ 时取 $1+O(\rho^2)$。这些结论允许任意秩与任意体积。当 $\rho$ 一致有界时，若一对非负窗的分隔信号与两边正预测乘积之比无界，则两个指定表上至少有一个 $r_w,r_v$ 无界。

写 $p_w,p_v$ 表对应的 $p$。按[首次与末次跨割](weak.md#首次与末次跨割)，从两端各读到第一条割边。保留两个割边标签 $s,t$，中间得到 $H_{st}$ 的上界，两端段共用 $D$ 的真实时间。对不同 $w,v$，指定配对未必为两种配对质量的一半，但在 $s,t$ 上对称求和后恰好为一半。因此
$$
  Q(w,v)\le
       \tfrac12\sum_{s,t}H_{st}\langle W V\bar X_s\bar X_t\rangle_D
          \le p_w^{\mathsf T}H p_v
          \le \sqrt{r_w d_w\,r_v d_v}.
$$
其中 $V=\sum_i v_i z_i$，中间用复 Wick。若某个 $d$ 为零，结论已得。

由[同向量的接合下界](weak.md#使用同一向量的接合下界)，$G(w,p_w)\ge b_\rho d_w$。事实上当 $\rho>1/2$ 时先把割边乘 $1/(2\rho)$，所得 $p,d$ 分别乘这个倍数和其平方，最后由 Ginibre 恢复原边。于是
$$
                  \mathcal P(w)\ge b_\rho\sqrt{d_w/r_w}
$$
并对 $v$ 同理，结论随即成立。
