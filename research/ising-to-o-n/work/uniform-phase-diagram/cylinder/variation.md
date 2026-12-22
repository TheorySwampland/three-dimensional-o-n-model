# 整层方向的二次变差与单条开路的瞬时速度

取[短时弦长](chord.md)的三维有序长柱，$2\le N<\infty$。先在偶周期截面上取无限时间，再沿面积 $A=L^2\to\infty$ 的子列取整层均值除以 $m$、时间除以 $A$ 的过程极限 $n$。写
$$
       H(t)=\mathbb E[n(0)\cdot n(t)],\qquad
       b=-H'(0+)/(N-1),\qquad B(v)=2b(I-vv^{\mathsf T}).
$$
$H$ 在正半轴是非负能量的指数混合，$b$ 有[上下界 (1)](chord.md#结论)。以下为研究推导，待复核。

## 结论

在任意有限时间段、任意网宽趋零的确定分割上，
$$
 \boxed{\qquad
      \sum \Delta n\,\Delta n^{\mathsf T}
                     \longrightarrow\int B(n(u))\,du
                       \quad\text{于 }L^2 .
       \qquad}                                                       \tag{1}
$$
同样的式子对按[指定接法](bridge.md)删去任意固定条开路径后剩下的层均值过程 $Z$ 成立，改用 $B(Z(u))$。这里可以混入按[指定层长度](deletion.md)选择的有限条闭环。令 $x=1-|Z|^2$，则
$$
       \sum (\Delta x)^2\longrightarrow 8b\int x(1-x)\,du
                       \quad\text{于 }L^1 .                         \tag{2}
$$
对一条开路径，$x$ 是该路径每层的归一化占用。推导包括圆周，没有预设方向过程已是 Markov 过程。圆周还可由[占用的零点](interval.md)检验方向过程是否有记忆。

## 一　完整中层给出的短时预测

先在格点上用 $U=M_0/m$，$M_0$ 是第零层平均。令 $U_\pm$ 表示相隔 $\lfloor A h\rfloor$ 步的两侧平均除以 $m$，$h>0$。记 $\mathcal F$ 为零层全部自旋，$D_\pm=U_\pm-U$。给定 $\mathcal F$ 后 $D_\pm$ 独立同分布。则
$$
 \boxed{\begin{aligned}
 \lim_{h\downarrow0}\limsup_L
             \mathbb E|\mathbb E[D_+\mid\mathcal F]|^2/h&=0,\\
 \lim_{h\downarrow0}\limsup_L\
   \mathbb E\left\|h^{-1}\mathbb E[D_+D_+^{\mathsf T}\mid\mathcal F]
                                   -B(U)\right\|_{\rm HS}^2&=0 .
 \end{aligned}}                                                       \tag{3}
$$
第一式在固定 $h$ 时的内层极限是 $(1-2H(h)+H(2h))/h$，故趋零。第二式只需有限个固定方向的平方读数。对实向量 $a$ 置 $d_\pm=a\cdot D_\pm$，$v=a^{\mathsf T} B(U)a$，$c_j=\mathbb E[d_+^j\mid\mathcal F]$。有
$$
       \mathbb E(d_+-d_-)^4
        = 2\mathbb E d_+^4+6\mathbb E c_2^2-8\mathbb E c_1 c_3 .
$$
以下依次送 $L\to\infty,h\downarrow0$。由第一式、增量的六次矩界和 Cauchy，末项为 $o(h^2)$。由[短时切向高斯律](chord.md#结论)，$\mathbb E d_+^4/h^2$ 的极限为 $3\int(a^{\mathsf T} B(n)a)^2d\omega(n)$，$\omega$ 是球面概率。左侧除以 $h^2$ 的极限是该数的四倍，因总间隔为 $2h$。由此 $\mathbb E c_2^2/h^2$ 与 $\mathbb E v^2$ 有同一极限。再用同一短时律，$\mathbb E[v c_2]/h=\mathbb E[v d_+^2]/h$ 也有这个极限，得 (3)。任一侧改差一步时由层差矩界仍成立。

一个用途是给定过去时的二次读数。固定极限时刻 $u$，记 $\mathcal P_u=\sigma(n(w):w\le u)$，$\Delta_h n=n(u+h)-n(u)$。则
$$
    \left\|\mathbb E[h^{-1}\Delta_h n\,\Delta_h n^{\mathsf T}\mid\mathcal P_u]
                -B(n(u))\right\|_2=o(1)\qquad(h\downarrow0).          \tag{4}
$$
事实上先用任意有限过去时刻的有界连续函数测试，格点上向完整中层投影再用 (3) 第二式和 Cauchy。固定 $h$ 传到极限后对测试的 $L^2$ 单位球取上确界，用稠密性即得。误差由平稳性与 $u$ 无关。反向同理。

## 二　变差

将每段增量平方阵列减去给定过去后的条件均值，得到鞅差，其和的二阶矩至多为常数乘各段长度平方和，用增量四次矩界即可。条件均值的和按 (4) 与 $B(n)$ 的 Riemann 和相差 $o(1)$ 于 $L^2$，因为各段误差可按一阶长度相加。连续性给 (1)。

对删路后的过程，只要一条实轴的投影就能作相同方向的平方变差检验。[投影支配 (3)](deletion.md#一投影的支配与递推)和[开路投影 (2)](bridge.md#二投影递推)的支配部分都只要求有一根正交轴。具体地，所有开路径用同一根正交轴作端腿，再取其中指定接法的非负部分。已删闭环的读数可逐个用单轴键公式控制。因此在任何共同极限中，对于每根固定单位轴 $a$，$a\cdot Z$ 的过程测度受 $a\cdot n$ 的过程律乘一个常数支配。这里不使用开路公式中要求 $N\ge3$ 的纬球恢复。特别 $|Z|\le1$，由可数稠密轴及连续性得到。

(1) 在 $a$ 上的测试只需该轴投影，右端为 $2b\int(1-(a\cdot n)^2)\,du$。传到 $Z$ 并极化即可。按[剩余平方 (3)](bridge.md#二投影递推)，在每个确定时刻 $x$ 给出所选路径和环的总份额，这一代数结论也只用单轴投影。展开
$$
       \Delta x=-2Z^{\mathsf T}\Delta Z-|\Delta Z|^2 .
$$
由增量三、四次矩界，只保留首项的平方即可。用左端值 $ZZ^{\mathsf T}$ 乘到 (1) 的矩阵求和中，可先用较粗分割上的阶梯函数作权，再让粗分割网宽趋零。误差由连续路径的模和 $\sum|\Delta Z|^2$ 的一致二阶矩界控制。代入 $4Z^{\mathsf T}B(Z)Z$ 得 (2)。

## 三　两端在中层的同侧与异侧

令
$$
       p_{s,t}(u)=\frac1{N-1}\mathbb E\big[
          n(s)\cdot n(t)-(n(s)\cdot n(u))(n(t)\cdot n(u))\big].
$$
固定 $r>0$。取 $s=u-r$，则
$$
 \boxed{\quad
   \lim_{h\downarrow0} h^{-1}p_{s,u\pm h}(u)
                       =bH(r)\ \pm\ H'(r)/(N-1).
       \quad}                                                        \tag{5}
$$
这里加号指两端分列两侧。将分子写成
$$
     H(r\pm h)-H(r)
            +\tfrac12\mathbb E[(n(s)\cdot n(u))|n(u\pm h)-n(u)|^2].
$$
对于正向增量用 (4)。负向增量在 $h<r$ 时先把第二项的 $n(u)$ 换成 $n(u-h)$，误差为 $O(h^{3/2})$，再对以 $u-h$ 为起点的正向增量用 (4)。于是得到 (5)。不必固定 $r$ 的一个上界是 $|p_{s,v}(u)|\le2b|v-u|$，由 $H$ 的 Lipschitz 界和同一分解直接得到。
