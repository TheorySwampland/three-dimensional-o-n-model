# 中间重叠区的穿越要求更大的协方差特征值

**研究推导，待复核。** 用[随机排序后的内积界](sorting.md#直到近乎全部位置都重叠)同时排除许多重叠档，可以把[首次穿越](annulus.md)的矩阵障碍改成一个大特征值。仍只在两份原本独立的平面窗上验证重叠输入。

## 从均值到算子范数

沿用[首次穿越的设定](annulus.md#设定)，对任一 $0<B<D$ 令
$$
 \begin{aligned}
     R(x,y)&=A(x)\cdot A(y),\qquad |A|\le L_0 n,\\
     J(B,D,t)&=\int_{\{B/2\le R(x,y)\le D\}}
                         e^{tR(x,y)}\,d\mu(x)\,d\mu(y).
 \end{aligned}
$$
取 $B\le D/16$，$|m_0^F|^2\le B$。对任何 $\ell>0$，
$$
 \boxed{\quad
  \Pr\left(\tau_F\le t,\ p_{\tau_F}(F)\ge e^{-\ell},
                \ \|C_{\tau_F}^F\|_{\rm op}\le
                            \frac{DB}{16L_0^2n^2}\right)
       \le e^{-\ell}+\frac{4D}B e^{3\ell} J(B,D,t).
       \quad}                                                       \tag{1}
$$
首项和前页一样只需在整族检测中付一次。

事实上在穿越时对两份条件独立样本，重叠的条件均值是 $B$。记 $U=C+mm^{\mathsf T}$ 为同一条件下单份信号的原点二阶矩。则
$$
    \mathbb E[R^2\mid V]=\operatorname{tr} U^2
          =\operatorname{tr}(UC)+m^{\mathsf T} C m+B^2
          \le 2L_0^2 n^2\|C\|_{\rm op}+B^2 .
$$
这里用 $|m|^2=B\le L_0^2 n^2$，条件期望由 $\pi_{\tau_F}^F$ 的两份样本计算。若 $\|C\|_{\rm op}\le DB/(16 L_0^2 n^2)$，则 $R>D$ 对均值的贡献至多 $B/8+B/16$。$R<B/2$ 的贡献至多 $B/2$，无需负重叠的绝对值界。故中间区的条件概率至少为 $B/(4D)$。对这个区间应用[停时变密度](annulus.md#在停止时间作密度变换)，保留每对各自的指数因子即得 (1)。

## 对一批稀有事件

令 $\mu$ 为[平面窗口](overlap.md#设定和结论)的零场律或开关先验，$A=X$ 仍按零场中心化。取固定
$$
       0<2\beta<\alpha<1/4,\qquad 0<\epsilon<\beta/500,\qquad
       t\le n^{-1+\epsilon},\qquad L\le n^\epsilon ,
$$
$L$ 为截幅高度。用以下参数
$$
       B=n^{1+\alpha},\qquad D=n^{2-\beta},\qquad
                    K=n^{\alpha+4\epsilon}.
$$
则 $\mu^{\otimes2}$ 在每个 $u\in[B/2,D]$ 的重叠上尾至多 $\exp(-u n^{8\epsilon}/n)$，由[独立大偏差 (3)](sorting.md#直到近乎全部位置都重叠)取参数 $4\epsilon$。因此按 $u$ 加倍分档有
$$
                J(B,D,t)\le C\exp(-c n^{\alpha+8\epsilon}).
$$
在下文将 $n$ 取足够大。给定至多 $\exp(C K\log n)$ 个事件 $E$，每个的先验概率至多 $e^{-K}$，取
$$
          \mathcal F=\{1\}\cup\left\{
                  F_E=(\mathbf1_E+e^{-K})/(1+e^{-K})\right\}.
$$
因 $K^2=o(B)$ 和[确定方向界](overlap.md#确定方向)，与[初始均值的证明](annulus.md#独立窗口给出先验输入)相同，有 $|m_0^F|^2\le B$。定义一次总例外
$$
        \mathcal C=\left\{
         \exists F\in\mathcal F:\quad
          \tau_F\le t,\quad p_{\tau_F}(F)\ge e^{-2K},\quad
            \|C_{\tau_F}^F\|_{\rm op}> n^{1+\alpha-\beta-3\epsilon}
                              \right\}.
$$
则
$$
 \boxed{\qquad
      \Pr\left(\sup_{s\le t}\max_E\pi_s(E)\ge e^{-K/2}\right)
                       \le\Pr(\mathcal C)+C e^{-cK}.
           \qquad}                                                 \tag{2}
$$
确实 $L_0=2L$，故 (1) 的算子范数门槛至少为 $n^{1+\alpha-\beta-3\epsilon}$。取 $\ell=2K$，将第二项对全表求和，仍是 $O(\exp(-c n^{\alpha+8\epsilon}))$，第一项只付一次。在首次均值穿越或任一对数增量达到 $K/3$ 以前，按[对数增量停时](annulus.md#报告中临时选择事件)，每个 $\log(p_s(F)/p_0(F))$ 的鞅部分二次变差至多 $4tB\le4 n^{\alpha+\epsilon}$。达到对数门槛的概率总和至多
$$
        2|\mathcal F|\exp\big(-c n^{\alpha+7\epsilon}\big).
$$
在此以前 $p_s(F)\ge e^{-2K}$。于是排除 $\mathcal C$ 和上述坏事件后，不会先有均值穿越，也不会有后验概率达到 $e^{-K/2}$。

这里的异常特征值比 $n=\sqrt M$ 高出一个严格正幂。它属于**乘入 $F$ 后**的后验。在普通未加权报告上只控制 $C_s^1$，再除以 $p_s(F)$，不能直接排除 $\mathcal C$。本页亦未把同一份先前历史下的两份条件样本替换成原图的独立样本。
