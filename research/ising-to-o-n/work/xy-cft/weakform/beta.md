# 余项所占质量的 Beta 律与原点标签的正自伴作用

**条件定理，研究推导待复核。** 在[分裂平移的正振子](active.md)的条件下，仍用
$$
       d=\Delta-\tfrac12\in(0,\tfrac14),\qquad
       H=H_a+H_b=\mathsf M^2/4,\quad Q=R^2,\qquad K=H+Q .
$$
这里 $H_b=p H_{\rm r}$ 是余项对应的质量平方除以四，$H_a$ 为另一份。$Z_t$ 是一次项的楔自同构群。$\gamma$ 为[第一实磁分量的点标签](../copy/oscillator.md)，$c=\langle\gamma,e^{-H}\gamma\rangle$。不假定 $Z_t$ 把磁点乘常数，也不要求同维数的点场只有有限个。

## 结论

在 $E=\operatorname{Dom}\sqrt{1+H}$ 的反对偶中，取 $\{Z_t\gamma:t\in\mathbb R\}$ 的复闭线性包 $\mathcal G$。以下列等价内积读它，
$$
                [v,w]=c^{-1}\langle v,e^{-H}w\rangle .
$$
则在这个 Hilbert 空间上有
$$
  \boxed{\qquad V_t=Z_t|_{\mathcal G}=e^{-tG},\qquad
                  G=G^*,\quad 0\le G\le d,\quad
                  \ker(d-G)=0 .
        \qquad}                                                       \tag{1}
$$
原空间的 $Z_t$ 是酉，反对偶中这个限制是正自伴。对 $v\in\mathcal G$ 的谱测度写作 $\omega_v(dg)=[v,\mathbf1_{dg}(G)v]$，总质量为 $[v,v]$。下面给出两份谱测度和共形推论。

* 按 $c^{-1}\langle v,e^{-H}(\cdot)v\rangle$ 读 $H_b/H$ 的谱测度，有
$$
       \boxed{\qquad
                  \int_{[0,d)} {\rm Beta}(g,d-g)\,d\omega_v(g).
             \qquad}                                                 \tag{2}
$$
这里 $g=0$ 时用 $\delta_0$。总能量 $H$ 的谱变量 $x$ 另按 $x^{d-1}e^{-x}dx/\Gamma(d)$ 独立分布。亦即先取 $g$，再取形状参数 $d-g,g$ 的两个独立 Gamma 变量作为 $H_a,H_b$，率均为一。零形状参数表示恒为零。
* 正振子在 $v$ 上的热迹为
$$
       \boxed{\qquad
       \frac{(\sinh s)^d}{c}\,\langle v,e^{-sK}v\rangle
                 =\int_{[0,d)}
                       \left(\frac{\sinh s}{s}\right)^g d\omega_v(g)
                  \qquad(s>0).
             \qquad}                                                \tag{3}
$$
* 若 $\omega_\gamma((0,d))=0$，则全阶磁矩共形。若不共形，$\omega_\gamma((0,d))>0$，$H_b/H$ 在 $(0,1)$ 有一份处处严格正的密度，且磁点看到的 $K$ 的谱底为
$$
                  d-\sup\operatorname{supp}\omega_\gamma<d .
$$
特别若另有 $V_t\gamma=e^{a t}\gamma$，就有 $-d<a\le0$。尚未排除 $-d<a<0$，也未排除 (2) 中的一般非零混合。

## 标签的两个范数

[质量分裂](active.md#质量空间的两份伸缩)给
$$
    Z_{-t} H Z_t=H_a+e^{2t}H_b,\qquad
          S_t^*H S_t=e^{-2t}H .
$$
故两组酉都双向保持 $E$，在紧时间段有一致图界，在对偶上也有强连续延拓。后者可先用原空间向量逼近对偶向量。$\gamma$ 满足
$$
         S_t\gamma=e^{dt}\gamma,\qquad e^{-qQ}\gamma=\gamma
                                             \quad(q\ge0).
$$
第一式在一次质量表示直接计算，第二式见[在热步上读取磁点](../copy/drift.md#在整步上读取磁点)。$Z_t$ 与 $S_s,Q$ 交换，故这两式也对 $\mathcal G$ 中的每个向量成立。由物理伸缩，
$$
             c^{-1}\langle v,e^{-sH}w\rangle=s^{-d}[v,w].
$$
乘 $e^{-s}$ 在正轴积分，得 $\|v\|_{E^*}^2=c\,\Gamma(1-d)[v,v]$。所以所列内积确实给同一个完备空间。又
$$
          [V_t v,V_t w]=
                c^{-1}\langle v,e^{-H_a-e^{2t}H_b}w\rangle .        \tag{4}
$$
用共同谱及上一行，正时间 $V_t$ 为收缩，且 $\|V_{-t}\|\le e^{dt}$。

## 热迹迫使群作用自伴

对 $s>0$，置
$$
           q=\tanh s,\qquad r=-\log\cosh s,\qquad
                    a=\tfrac12\log(s/q).
$$
由[高斯分解 (1)](active.md#结论)，
$$
  \begin{aligned}
       c^{-1}\langle v,e^{-sK}w\rangle
          &=c^{-1}\langle v,e^{-q H_a-s H_b}S_r Z_r w\rangle\\
          &=e^{dr}q^{-d}[V_a v,V_{a+r} w].
  \end{aligned}                                                       \tag{5}
$$
配对合法，因为 $K\ge H$，左边的热算子由对偶有界到 $E$。右边在去掉 $e^{-qQ}$ 之前也有同样的有界性，该高斯在 $E^*$ 固定 $w$，而 $qH_a+sH_b\ge qH$。最后一步用 $qH_a+sH_b=q Z_{-a} H Z_a$。

这里 $e^{dr}q^{-d}=(\sinh s)^{-d}$。左侧是正形式，所以右侧的 $[V_a v,V_r V_a w]$ 也是正形式。$V_a$ 满射，得 $V_r$ 正自伴。$r$ 遍历全部负半轴，取逆即可得所有 $V_t$ 正自伴。由群律、正根的唯一性及强连续性，$V_t=e^{-tG}$，$G=-\log V_1$。由前节的范数界有 $0\le G\le d$。在 (5) 中用 $2a+r=\log(s/\sinh s)$，得 (3)，此时还允许 $g=d$。

## 余项比例的矩

在 $H>0$ 用 $X=H_b/H$，在 $H=0$ 取零。对任意 Borel 集 $B\subset[0,1]$，$\mathbf1_B(X)$ 与 $H,S_t$ 都交换，故
$$
      c^{-1}\langle v,e^{-sH}\mathbf1_B(X)v\rangle
                   =s^{-d}c^{-1}\langle v,e^{-H}\mathbf1_B(X)v\rangle.
$$
由 Laplace 唯一性得到 $H$ 变量的独立 Gamma 分布，无零能原子。以 $\pi_v$ 记同一加权下 $X$ 的测度。代入 (4)，对 $z=e^{2t}-1>-1$ 有
$$
         \int_{[0,1]} (1+zx)^{-d}\,d\pi_v(x)
                =\int_{[0,d]}(1+z)^{-g}\,d\omega_v(g).
$$
在原点逐阶求导，得 $n$ 阶矩为 $(g)_n/(d)_n$ 按 $\omega_v$ 的混合，$(b)_n=b(b+1)\cdots(b+n-1)$。这正是 (2) 所述矩，在 $g=d$ 处暂用 $\delta_1$。紧区间上的多项式稠密给出测度等式。按[没有纯余项的正质量](active.md#结论)，$\pi_v(\{1\})=0$，故 $\omega_v(\{d\})=0$。这就给出 (1)–(3) 的端点断言。独立 Gamma 表达由总量与比例的普通换元得到。

## 在磁点上

取 $v=\gamma$，由 (3) 和[磁迹的原点曲率](strip.md#原点二阶系数)，
$$
       [\gamma,G\gamma]=
           \frac{6}{c\,\Gamma(3-d)}
                \int_\mathbb R b_o(t)
                     \left|\widehat{e^x g_1}(t)\right|^2
                     \left|\Gamma\left(\frac{3-d+it}2\right)\right|^2dt .
$$
确实 $(\sinh s/s)^g=1+g s^2/6+O(s^4)$，在 $0\le g\le d$ 一致。故 $\omega_\gamma((0,d))=0$ 给全阶共形。若非共形则该开区间上有正质量，(2) 的密度在任一固定 $0<x<1$ 都有限且严格为正。对 (3) 取对数除以 $s$ 令 $s\to\infty$，或将谱限到支撑上端的任一小邻域，得所称的谱底。
