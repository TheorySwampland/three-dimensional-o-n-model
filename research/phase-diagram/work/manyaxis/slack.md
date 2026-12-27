# 给定互补普通到访数，互补长度的对数也可由两平面差控制

**研究推导，待复核。** 接[到访数及换元后的格条件](counts.md)和[由正关联得到凸序](balance.md#由正关联得到凸序)。固定有限铁磁图，$\sup_i\sum_jJ_{ij}\le B$。写 $M=m$，$b_i=(N-4)/2+m_i\ge1/2$，所有期望先给定 $M$。允许直接在两块密度中取任意 $b_i\ge1/2$。下面不对这些幂次设置上界。

写 $x=X,\ y=Y,\ z_i=1-y_i/(1-x_i)$，并记
$$
   r_i=1-x_i-y_i=(1-x_i)z_i,\qquad d_i=x_i-y_i .
$$
互补平方长度 $r_i$ 可能任意小。比较 $\partial_{x_i}\log r_i$ 与 $\partial_{x_i}d_i$ 不会有一致界。本页改为比较与任意递增测试的协方差。

## 任意递增读数的单点比较

设 $u>0$，取
$$
   A_i=\min(-\log(1-x_i),u/b_i),\qquad
   B_i=\max(\log z_i,-u/b_i).
$$
二者在 $x,z$ 同向序下均递增，$B_i-A_i$ 为截断后的 $\log r_i$。对任意有界递增函数 $g$，有
$$
 \boxed{\qquad
     0\le \operatorname{Cov}(A_i+B_i,g)
                       \le C_B u\,\operatorname{Cov}(d_i,g).
       \qquad}                                                      \tag{1}
$$

确实，不论给出其余位置的 $x,z$ 与否，$(x_i,z_i)$ 的密度都与独立的
$\operatorname{Beta}(1,b_i+1),\operatorname{Beta}(b_i,1)$ 密度一致可比。删去与该点相接的边只改变有界倍数。由[全表格条件](counts.md#格条件所用的变量)，$g$ 给定 $x_i$ 或给定 $z_i$ 的条件均值都递增。

若一维变量 $V$ 的密度与 $\operatorname{Beta}(1,b+1)$ 或 $\operatorname{Beta}(b,1)$ 一致可比，$b\ge1/2$，则任意非降 $v$ 与非降有界 $a$ 满足
$$
       \operatorname{Cov}(a(V),v(V))\le
            C_B b\,\operatorname{osc}(a)\,\operatorname{Cov}(V,v(V)).
$$
只须检验 $v=\mathbf1_{\{V>c\}}$。门槛两边的 $V$ 条件均值相距至少 $c_B/b$，因两个条件均值之差至少是 $E|V-c|$，后者的一致下界由 Beta 密度直接得到。具体地，在从质量较大端起距 $1/(10(b+1))$ 至 $2/(10(b+1))$ 以及距 $4/(10(b+1))$ 至 $5/(10(b+1))$ 的两段均有统一的正常数质量。

对 $x_i$ 用此式，再用 $d_i-x_i=-y_i$ 递增即得 $A_i$ 的部分。对 $z_i$，有
$$
       E[d_i\mid z_i]=z_i-1+(2-z_i)E[x_i\mid z_i].
$$
右端的增量至少为 $c_B$ 倍 $z_i$ 的增量，因为 $E[x_i\mid z_i]$ 递增且 $E[1-x_i\mid z_i]\ge c_B$。给定 $z_i$ 后，$d_i,g$ 仍同向递增而正关联。故
$\operatorname{Cov}(d_i,g)\ge c_B\operatorname{Cov}(z_i,g)$，得 $B_i$ 的部分。

## 指数矩和幂次的响应

令 $w_i\ge0$，$D=\sum w_i d_i$，$H=\sum w_i(A_i+B_i)$。对任意实数 $s$，有
$$
             E e^{s(H-EH)}\le E e^{s C_B u D}.
                                                                    \tag{2}
$$
确实在指数中用 $(1-v)(H-EH)+v C_B u D$，从 $v=0$ 积到 $1$。由于 $ED=0$，指数矩导数是 $s$ 倍 $C_BuD-H$ 与该指数的协方差。$s>0$ 时指数递增，按 (1) 导数非负，$s<0$ 用负指数函数值作递增测试，导数同样非负。

令 $h$ 是各个 $B_i-A_i$ 的函数，在第 $i$ 处的 Lipschitz 常数至多 $w_i$，不要求单调。则 $H+h,H-h$ 均递增，故由[凸序](balance.md#由正关联得到凸序)及独立副本，
$$
    \boxed{\quad
       E e^{s(h-Eh)}\le
         E e^{s C_B u D}\, E e^{-s C_B u D},\qquad
       \operatorname{Var}(h)\le C_B^2 u^2 E D^2.
       \quad}                                                       \tag{3}
$$
第二式直接用 $\operatorname{Var}h\le\operatorname{Var}H$ 和 (2) 在零点的二阶比较。

特别令 $\mathcal Z(b)$ 为[两块密度 (2)](counts.md#格条件所用的变量)的归一化积分，不乘依赖 $b$ 的额外常数。对任意实列 $v$ 和 $u\ge1$，有
$$
    v^{\mathsf T}\nabla_b^2\log\mathcal Z(b)\,v
      \le C_B u^2 E\left[\left(\sum_i |v_i|d_i\right)^2\right]
                  +C_B e^{-u}\left(\sum_i |v_i|/b_i\right)^2 .       \tag{4}
$$
左边就是 $\sum_i v_i\log r_i$ 的方差，微分只产生可积的对数。对截断后的线性读数用 (3)，对差用 $L^2$ 三角式即可，因为 $b_i|\log z_i|$ 和 $b_i|\log(1-x_i)|$ 的尾均至多 $C_B e^{-s}$。在 (4) 取 $u=C\log(en)$ 时，后一项可降到任意指定负幂。第一项只须计算[两块二点的乘积](balance.md#线性包络与径向读数)。这里是固定分母的离散薄化在剩余强度二处的幂次响应，不是已给定全部普通圈后仅对单点 Dirichlet 变量求方差。

## 原周期上的指数尾

取[原周期的稀例外条件](counts.md#在原周期上的稀例外)，$w$ 只读 $M$，支在 $S$，$\max w_i\le1/R,\ \sum_iw_i\le1/\delta$。对任意 $0\le h_0\le1$，在互补平方长度的**原始对数** $\log r_i$ 上各有单坐标 Lipschitz 常数至多 $w_i$。若
$$
                 (\log R)^2\ge C L(1+\log(1/\delta)),
$$
则除概率至多 $e^{-R^c}$ 的 $M$ 外，同时对所有这类读数有
$$
                  \Pr\{|h_0-E[h_0\mid M]|>\epsilon\mid M\}
                                                      \le e^{-R^c}. \tag{5}
$$
$\epsilon>0$ 任意固定，$C$ 取大、$c>0$ 取小。特别 $N=5$ 时可用它读一根保留实轴的绝对值对数。这里没有再把这根轴的长度当作给定资料。

为证 (5)，取 $u=C_\epsilon(1+\log(1/\delta))$。将 $h_0$ 换成前一节截断后的 $h$，误差至多
$$
        \sum_i (w_i/b_i) T_i,\qquad
        T_i=(b_i|\log(1-x_i)|-u)_+ +(b_i|\log z_i|-u)_+ .
$$
即使给定其它位置的全部 $x,z$，每个 $T_i$ 仍满足
$E e^{v T_i}\le\exp(C_B v e^{-u})$ 于 $0\le v\le1/4$，由上述 Beta 尾和 Cauchy 即得。逐点积分，以 $v_i=c_0 Rw_i/b_i$，可使误差在均值上小于 $\epsilon/16$，超过 $\epsilon/8$ 的概率至多 $e^{-c_\epsilon R}$。

对 $h$ 用 (3)。只须在同一好 $M$ 上对 $C_B u D$ 有固定幅度的指数尾。按[线性包络的截断](balance.md#稀例外)处理 $\sum w_i x_i$，现在所需截断宽度为 $c_\epsilon/u$，即把原 $R,\delta$ 同时除以 $C'_\epsilon u$。因 $\log u\le C_\epsilon+\log(1/\delta)$，放大条件中的 $C$ 后仍可用[四轴翻面](hinge.md#共同角速度的指数矩)。坏表及条件尾仍至多 $e^{-R^{c_1}}$。再用 $|C_B uD|\le C_Bu/\delta$，取 $s=R^{c_1/2}$，取 $C$ 充分大使 $C_B u/\delta\le R^{c_1/4}$。于是右边的两个矩各至多 $e^{s\epsilon/16}$，尾门槛起初取 $\epsilon/32$ 即可。由指数 Markov 和截断误差得 (5)。

尚未将确定于 $M$ 的包络 $w$ 放松为只控制每个输入处梯度的总量和最大项。也未比较不同 $M$ 上的条件均值。
