# 出向尾穿过每一个大壳的超线性代价

采用[混合双向轨道](inward.md)的三维最近邻 XY、剩余流和记号。特别是 $h(x)>0$，$A(x)$ 是普通一访，$A_R=Q_R\setminus Q_{\lfloor R/2\rfloor}$。下文假设仍是有非零的剩余部分。研究推导待复核。

## 结果

对每个固定的根 $i$，有
$$
               \boxed{\qquad
                 \lim_{R\to\infty}
                  \frac{\sum_{x\in i+A_R} A(x-i)h(x)}{R}=\infty .
               \qquad}                                                \tag{1}
$$
这里是每个大壳，非仅从内到外的累计和。证明用到在整个格子上把剩余与普通之差在一段的两个端点同时切开，移动的观察点必须按 $A(x-i)h(x)$ 两个因子一起加权。这个估计仍不足以推出剩余部分为零。

## 一次带方向的切口

按[出向尾实验](inward.md#从根到壳点切开一段)取两份独立流 $\mathcal L_i$ 与 $\mathcal Q_i$，即第一份的质量为 $h(i)$。在合并差方向上作入出均匀配对。记由此得到的测度为 $\mathbb P$，$i$ 处在双向无穷线上的具体配对之集为 $\mathcal A$。对每个 $p\in\mathcal A$ 沿正方向从这次通过开走，记位置 $x_0^p=i,x_1^p,\ldots$。由[混合命中 (3)](inward.md#结论)，
$$
                       0<H(i,i)\le\mathbb P|\mathcal A|<\infty .
$$
给固定 $x\ne i$，另外取概率 $\mathbb P_x^*$。第一份是 $\mathcal L_x/h(x)$，第二份是 $\mathcal Q_{2i-x}/A(i-x)$。仍对差方向配对，给 $x$ 两枚正外腿、$i$ 两枚负外腿，分别编号。令 $2m_v$ 为点 $v$ 的合计入射度数，不计外腿。

对任意只读开头固定步数的非负路径测试 $T$，在读足步数之前若已终止，则测试置零。以第一根正腿为起点，有
$$
 \begin{aligned}
   &\mathbb P \sum_{p\in\mathcal A}
        \sum_{\ell\ge1:\ x_\ell^p=x}
                 T((x_{\ell+j}^p)_{j\ge0})\\
   &\qquad\le h(x)A(i-x)\,
        \mathbb E_{\mathbb P_x^*}
             [(m_i+1)(m_x+1)T(\text{第一根线})].
 \end{aligned}                                                       \tag{2}
$$
实际只用平移不变的 $T$。证明如[入向尾的每一枚切口](../../embedding/association/inward.md#每一枚切口)。这次反转的是差方向上 $i\to x$ 的一段，和方向不动。在 $i$ 把锚 $p$ 剪开，分别给原入边和反转段的终边加负端；在 $x$ 把所标的经过剪开，第一枚正端接原来的未来，第二枚接反转段。由第二枚正端追到对应的负端即可恢复，故对固定 $x$ 不同 $p,\ell$ 无额外计数。两处的局部配对阶乘分母各增加一阶。两份散度变成 $x$ 与 $2i-x$，有限次改动保持第一份的剩余尾事件。先限制 $\ell$，开迹双射在每个固定窗口成立。对没有截断的无穷线条件，先只要求所需的后续有限步均未终止，再放开这一限制；或直接对有限段变换用单调类。最后按 $\ell$ 放开即得 (2)。

右侧两个度数都有一致四阶矩。第二份由[有界源重数](../../switch/visit/mark.md#余荷固定时的边占用矩)得到。第一份在 $x$ 附近用降阶乘和[剩余换腿 (4)](balance.md#剩余流的换腿界)，所有移动到 $x$ 固定邻域的 $h(v)$ 都至多 $C h(x)$，由 $G(v-x)h(v)\le h(x)$。在 $i$ 附近作降阶乘，所得表为 $x+U$，$U$ 中性且支撑在 $i$ 的固定邻域。对应[中性团估计 (5)](balance.md#剩余流的换腿界)给 $L(x+U)\le C[h(x)+G(x-i)h(i)]\le C' h(x)$。这里常数只须对固定阶及有限个方向表一致。

## 按壳移动观察点

若 (1) 不成立，取半径趋于无穷并有
$$
              \sum_{x\in i+A_R} A(x-i)h(x)\le C R .
$$
取 Lipschitz 函数 $0\le\phi\le1$，支撑在 $1/2<|u|<1$，在 $3/5\le |u|\le 4/5$ 取一。记
$$
    Z_R=\sum_x \phi((x-i)/R)A(x-i)h(x),\qquad
    b_R(x)=\phi((x-i)/R)A(x-i)/Z_R .
$$
$Z_R\asymp R$。下界由[线性下界 (4)](inward.md#结论)的同一证明在 $3R/5$ 到 $4R/5$ 间计不同点，格点取整至多损失两层。

由[一访的固定平移比](cone.md)有 $A(x-i-v)/A(x-i)\to1$ 于每个固定 $v$。在 $\sum_x b_R(x)h(x+v)$ 中把 $v$ 移至权上。支撑和固定平移后的支撑都在 $i+A_R$，改变 $\phi$ 只付 $O_v(1/R)$，故
$$
                       \sum_x b_R(x)h(x+v)\longrightarrow1 .
$$
于是按概率 $b_R(x)h(x)$ 选 $x$ 后，在 $\mathbb P_x^*$ 中平移 $x$ 到原点，第一份有向流局部趋于普通 $\mathcal Q_0$，由[平移平均 (3)](balance.md#结论)得到。第二份反向后也趋于 $\mathcal Q_0$，由[反向普通端](../../embedding/association/backward.md#结论)得到。第二份的收敛在所有离 $i$ 足够远的 $x$ 上一致，故两份极限独立。原差方向此时是两份单源的和方向，固定窗口的均匀配对随之收敛。

## 截取一段净位移

取 $T_n((z_j))=|z_n-z_0|/n$，$n$ 固定。上述平均实验中，其平方均值趋于 $\eta_n^2$，即两份独立普通单源在和方向中第一根线的同一平方均值。由[和方向的零速度](../../embedding/association/sum-line.md#两个方向的平均)，$\eta_n\to0$。将 (2) 乘 $\phi$ 并对 $x$ 求和，用 $\mathbb P_x^*$ 平均后的 Cauchy–Schwarz 和一致四阶矩，得到
$$
  \limsup_R\frac1R\,\mathbb P
      \sum_{p\in\mathcal A}\sum_{\ell\ge1}
        \phi((x_\ell^p-i)/R)
                  \frac{|x_{\ell+n}^p-x_\ell^p|}{n}
                 \le C\eta_n .                                      \tag{3}
$$
上极限只沿所取半径。

对每个出向尾，取第一次到达半径 $\lfloor4R/5\rfloor$ 的时间 $b$，以及此前最后一次到达 $\lceil3R/5\rceil$ 的时间 $a$。每点度数有限，出向尾不可能留在有限盒中，故这两时刻存在。$a\le\ell<b$ 的各点都有 $\phi=1$。因每步长度一，
$$
   \sum_{\ell=a}^{b-1}
           \frac{|x_{\ell+n}^p-x_\ell^p|}{n}
      \ \ge\
       \left|\sum_{\ell=a}^{b-1}
                     \frac{x_{\ell+n}^p-x_\ell^p}{n}\right|
      \ge |x_b^p-x_a^p|-2n\ge R/5-2-2n .
$$
这里不要求轨道进入内球的总时间有任何上界。代入 (3)，先送 $R$ 再送 $n$，与 $\mathbb P|\mathcal A|>0$ 矛盾，证明 (1)。
