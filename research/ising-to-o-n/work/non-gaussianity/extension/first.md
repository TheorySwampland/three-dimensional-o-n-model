# 一条割边后的单点避让与同图横向响应

**研究推导，待复核。** 仍在[分块精度](block.md)的有限零场铁磁 XY 图上，写割边 $T_{ia}=J_{ia}/2$。对 $i\in D$，定义
$$
   U^{(i)}_{ay}
     =G_{ay}-\mathbb E[z_a z_y\bar z_i^2],
                   \qquad a\in S,\quad y\in D\sqcup S .
$$
它在 $y=i$ 时为零，在其余位置是固定 $z_i=1$ 后的两倍横向核，也等于[全图普通开迹避开单点的质量](../../embedding/association/port-sine.md#删去其余出口的充分条件)。在全图上定义
$$
         W_{iy}=\sum_{a\in S}T_{ia}U^{(i)}_{ay},\qquad
         E_D=B+B W_D-F,\qquad E_S=B W_S-C ,
$$
下标表示 $W$ 的列集。则
$$
 \boxed{\quad
            0\le E_D\le B W_D,\qquad
            0\le E_S\le E_D V' A,\qquad
            E_S(I+S_0 A)\le E_D K A .
       \quad}                                                       \tag{1}
$$
各式均逐项。$V'$ 为[删除侧归一的 Bethe 系数](feedback.md#结论)，$K,S_0$ 为[分块比较](block.md)中的未归一割边系数和对角修正。内部的传播用完整自由 $B$，过边之后仍在同一全图，只在出发点避让一次。它与[首达割面后的整条前缀削弱](../../large-charge/firstsurface.md)可分别使用。

## 证明

在[割上净流的两次配对](block.md#保留侧)中直接取带符号重数 $p_i$，不用 $\lambda_i$。具体地固定 $x\in D$，在 $\sigma(n)=0,1$ 两层分别取
$$
 \begin{aligned}
    L_y(n)&=B_{xy}M_D^0(-p)
        +\sum_i B_{xi}p_i M_D^0(i-y-p)-M_D^0(x-y-p),\\
    U(n)&=\sum_i B_{xi}p_i M_D^0(i-p)-M_D^0(x-p).
 \end{aligned}
$$
两者仍由[带符号配对](signed.md)逐项非负。用
$$
       n_e I_{n_e}(2T_e)=
                 T_e\big(I_{n_e-1}(2T_e)-I_{n_e+1}(2T_e)\big)
$$
处理 $p_i$ 中每条边 $e=ia$ 的项。两次移动分别在全图留下 $G_{ay}$ 和 $\mathbb E z_i^2\bar z_a\bar z_y$，后一项由共轭对称等于所写形式。于是
$$
 \begin{aligned}
 Z E_D(x,y)&=\sum_{\sigma(n)=0} b(n)L_y(n)M_S^0(q),\\
 Z E_S(x,s)&=\sum_{\sigma(n)=1} b(n)U(n)M_S^0(q-s).
 \end{aligned}                                                       \tag{2}
$$
尤其 $E_D,E_S$ 逐项非负，$F\ge B$ 给出 $E_D$ 上界。

再从删除侧使用[按位置的首达界](feedback.md#一个位点只付一次)，取 $V'$ 对每个终点求和，或者使用[带符号配对与删除侧校正](block.md#删除侧)。这一次对任意割边 $e=ia$ 和 $\sigma(m)=0$ 的表都有精确等式
$$
                         L_i(m)=U(m+\mathbf1_e),
$$
因为 $p_i$ 只增加一，正好留下 $B_{xi}M_D^0(-p(m))$。所以 (2) 第二式给出 (1) 中两个上界，没有同边校正的遗留项。

## 对正源的一条明确余项

取 $w\ge0$ 支在 $D$。对任意 $h\ge0$ 支在 $S$，记
$$
 c=C^{\mathsf T}w,\qquad
 P_h=w^{\mathsf T}z_D-h^{\mathsf T}z_S,\qquad
 v=T^{\mathsf T}B w .
$$
则有
$$
 \begin{aligned}
 \mathbb E |P_h|^2-w^{\mathsf T}B w
   \le{}& w^{\mathsf T} E_D(V'A h-w)
       +(v-h)^{\mathsf T}(c-Hh) \\
    &-\sum_{i\in D,a\in S}(Bw)_i T_{ia}
                      \mathbb E[z_a\bar z_i^2 P_h] .
 \end{aligned}                                                       \tag{3}
$$
事实上在右端把 $w^{\mathsf T}E_D V' A h$ 换成 $w^{\mathsf T}E_S h$ 后就是恒等式，按 $W$ 的定义展开即可。$h$ 选为非负象限的最优线性预测时，中间内积非正。末项是实际的两点旁边再放一个二荷标签的响应，不能因为普通预测正交而令它为零。

对实正势的对偶测试也有直接读数。若 $f=G^{-1}u$ 且 $u=0$ 于 $S$，令 $Z_f=f^{\mathsf T} z$，则
$$
      (W f)_i=-\sum_{a\in S}T_{ia}
                              \mathbb E[z_a\bar z_i^2 Z_f].
$$
特别地，若 $u_i=0$，按[四点 Gram 核](../../embedding/gram.md#一条跨色开迹给出的-gram-表示)记号，
$$
      (W f)_i=2\sum_{a\in S}T_{ia} L_{ii;af},\qquad
      |(W f)_i|\le 2\sqrt{L_{ii;ff}}\sum_{a\in S} T_{ia}G_{ia}.
$$
这是对固定 $i$ 的 Cauchy–Schwarz 以及 $L_{ii;aa}\le G_{ia}^2$。上述式子未给出 (3) 中各项之和在[宏观正源所需尺度](../../large-charge/positiveobstacle.md#与随机删点的关系)上的符号。
