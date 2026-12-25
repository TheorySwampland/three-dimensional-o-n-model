# 条件磁化率四分之一次矩的精确起点

后续的[逐根起点](root.md)已用任意高矩包络解决逐图磁化率起点及全部正阶矩起点。

研究推导，待复核。三维最近邻零场 XY，在普通自由真空中抽取各条电缆的角时间 $\tau$，给定后取[实际的条件图](logline.md)。写 $P_\beta$ 为时间律，$G^\tau(x,y)$ 为各边角时间固定后圆周热核图的自由点积，$\chi^\tau=\sum_y G^\tau(o,y)$。

## 结论

对每个固定 $a\ge1/4$，
$$
   \boxed{\qquad
       \beta>\beta_\chi\quad\Longrightarrow\quad
                         \mathbb E_{P_\beta}(\chi^\tau)^a=\infty ,
       \qquad
       \beta<\beta_\chi\quad\Longrightarrow\quad
                         \mathbb E_{P_\beta}(\chi^\tau)^a<\infty .
           \qquad}                                                  \tag{1}
$$
这个起点与[轴向指数质量](quenched.md#结论)消失及原普通自由磁化率发散的起点相同。$0<a<1/4$ 的问题尚存，尤其没有仅从无穷期望推出逐图几乎必然发散。

在环面或自由盒条件图上还有以下不取任何无限体积的估计。记 $B$ 为非空有限点集，$N=|B|$，$G$ 为普通 XY 点积，$K(x,y)$ 为普通 $\langle z_x^2\bar z_y^2\rangle$，置
$$
       L=N^{-1}\sum_{x,y\in B} G(x,y),\qquad
       Y=N^{-1}\sum_{x,y\in B} K(x,y).
$$
则
$$
        \boxed{\quad
        \frac1N\sum_{x\in B}
            \mathbb E\left(\sum_{y\in B}G^\tau(x,y)\right)^{1/4}
                  \ge c\left(\frac{L^6}{N^3Y}\right)^{1/8}.
                \quad}                                              \tag{2}
$$
常数绝对。对固定有限 $B$ 的全格自由核同样成立。

## 一张时间表中的四次方

在任意有限图固定 $u_e=e^{-\tau_e/2}$，记 $Z_p(u)$ 为[整数高斯流配分](cable.md#结论)。对逐边奇偶表 $s$，写
$$
       A_d(s)=\sum_{\partial n=d,\ n\equiv s\bmod 2}
                              \prod_e u_e^{n_e^2/2}.
$$
给定两个整数表的和差，二者能复原当且仅当和差逐边同奇偶，故
$$
 \begin{aligned}
       Z_p^2&=\sum_s A_{2p}(s) A_0(s),\\
       Z_0^2&=\sum_s A_0(s)^2,\qquad
                  Z_{2p}Z_0=\sum_s A_{2p}(s)^2 .
 \end{aligned}
$$
用 Cauchy 得
$$
                  G_u(p)^4\le G_u(2p).
$$
先固定时间取自由极限，再用[全格辨认 (1)](logline.md#全格上的条件角律)，特别有
$$
        \mathbb E_{P_\beta} G^\tau(x,y)^4\le K(x,y).
                                                                    \tag{3}
$$
这是先对每一张条件图作四次方比较。若先用 $G^4\le K$，无法直接控制左侧的随机四阶矩。

## 将四阶的费用分给两端

任一对称非负矩阵 $A$，行和为 $S_i$，记
$$
             U=\sum_i S_i,\qquad W=\sum_{i,j} A_{ij}^4,\qquad
                              Z=\sum_i S_i^{1/4}.
$$
在非零情形取 $l=(U/(4Z))^{4/3}$，所有 $S_i\le l$ 的行总和不超过 $l^{3/4}Z=U/4$。列亦然。于是
$$
      U/2\le\sum_{i,j:\ S_i,S_j>l} A_{ij}
             \le (Z/l^{1/4})^{3/2}W^{1/4},
          \qquad Z\ge c U^{3/4}W^{-1/8}.
$$
这一步要求在两端同时限制行和。

取 $A_{ij}=G^\tau(i,j)$，由[磁窗的二阶矩](windowpower.md#从正阶到负阶)，有 $\mathbb E U=NL,\ \mathbb E U^2\le2(NL)^2$。另一方面 (3) 给 $\mathbb E W\le NY$。因此以至少固定正的概率同时有 $U\ge NL/2,\ W\le16 NY$，这里只须 Paley–Zygmund 和 Markov。代入最后一个确定性下界，对 $Z/N$ 取期望即得 (2)。

## 达到四分之一

取全格 $B=Q_R$，$R=2^n$，$X_R=\sum_{Q_R}G(o,x)$，$b_n=R^{-3/2} X_R$。若 $\beta>\beta_\chi$，则
$$
       \sum_n b_n^{-2}<\infty,\qquad
      L\ge c X_R,\qquad
                    Y\le C\sum_{j=0}^{n+1} b_j^2 .
$$
第一条用[倒数和 (1)](../../../ising-to-o-n/work/infrared/inverse.md#结论)与位置比较，第二条保留内半盒及 $X_{R/2}\gtrsim X_R$。最后一条用 $K(x,y)\le G(x,y)^2$，在每个二进壳 $|x|\asymp r$ 上有 $G(o,x)\lesssim r^{-3}X_r$，见[位置比较](../../../ising-to-o-n/work/infrared/scale.md)。也有 $b_{n+1}\lesssim b_n$。

取 $b_n$ 的历史纪录指标。这样的指标无穷多，且在其上 $b_n^2/n\to\infty$，因为 $n/(2b_n^2)\le \sum_{\lfloor n/2\rfloor\le j\le n} b_j^{-2}$。故
$$
                    \frac{L^6}{N^3 Y}\ge c\frac{b_n^4}{n+1}
                                      \longrightarrow\infty .
$$
由平移不变性，(2) 左边不超过 $\mathbb E(\sum_{y\in Q_{2R}} G^\tau(o,y))^{1/4}$。单调收敛给出 (1) 的发散。若 $\beta<\beta_\chi$，则 $G^\tau(o,y)\le1$ 且其一阶平均为指数下降的 $G(o,y)$，所以对任意 $a\ge1$ 用三角不等式便得 $\|\chi^\tau\|_a\le\sum_y G(o,y)^{1/a}<\infty$。较小正阶随即成立。

## 正阶矩阈值的间隔

设 $t(q)=\inf\{\beta:\mathbb E_{P_\beta}(\chi^\tau)^q=\infty\}$，$0<q\le1$。由 (1) 和[逐根的矩比较 (2)](logline.md#环面上算的对数矩可以直接用)，这些阈值在 $(0,1]$ 上不增且 Lipschitz，$[1/4,1]$ 上恒为 $\beta_\chi$。具体地，对于 $q>q'>0$，取正紧区间覆盖 $[\beta_\chi,\beta_c]$ 的邻域，则
$$
                 t(q)\le t(q')\le t(q)+C(q-q').
$$
可先对有限 $Q_R$ 的一行使用比较，送 $R$ 至无穷。区间之外无需较大的参数，因为 $\beta>\beta_c$ 时由[有序区](logline.md#固定根的磁化率)已有逐根发散。$q\downarrow0$ 时 $t(q)$ 的极限恰为逐根几乎必然发散的起始参数，由[有限事件推出一个正阶矩 (3)](logline.md#固定根的磁化率)和遍历性得到。这仍允许在 $q<1/4$ 处发生连续的偏移。
