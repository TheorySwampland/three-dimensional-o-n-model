# 随机角时间图的逐根磁化率有相同起点

研究推导，待复核。三维零场最近邻 XY。以 $P_\beta$ 记全格自由真空的[电缆角时间律](cable.md)，给定时间表后取对应圆周热核图的自由点积 $G_u$。这等于[实际条件核](logline.md)。记
$$
       X_R^\tau=\sum_{x\in Q_R}G_u(o,x),\qquad
       X_R(\beta)=\sum_{x\in Q_R}G_\beta(x),\qquad
                  \chi^\tau=\lim_R X_R^\tau .
$$

## 结论

$$
   \boxed{\begin{aligned}
       \beta<\beta_\chi&\ \Longrightarrow\
              P_\beta\{\chi^\tau<\infty\}=1,\\
       \beta>\beta_\chi&\ \Longrightarrow\
              P_\beta\{\chi^\tau=\infty\}=1 .
   \end{aligned}}                                                    \tag{1}
$$
两个结论均可同时取遍所有根。特别是[正阶矩的阈值](quarter.md#正阶矩阈值的间隔)对任意 $q>0$ 均等于 $\beta_\chi$。不判定恰在 $\beta_\chi$ 时的逐图有限性。这里的判定是条件图中逐根的磁化率，尚未证明普通磁化率发散起点等于自发磁化起点。

若 $\beta_\chi<\beta_c$，则对任意 $\beta_\chi<a<\beta\le\beta_c$，几乎必然有
$$
       \boxed{\qquad
           R^{-o(1)} X_R(a) \le X_R^\tau
                               \le R^{o(1)} X_R(\beta).
                  \qquad}                                         \tag{2}
$$
特别 $X_R^\tau\ge R^{3/2-o(1)}$。在至多可数个 $\beta$ 以外，$X_R^\tau$ 在 $\log R$ 尺度的上、下增长指数分别几乎必然等于 $X_R(\beta)$ 对应的两个指数。没有假设两个指数一致。

## 从点对的高矩到行和的小正阶

先在[任意高矩 (1)](envelope.md#结论)的满测集固定 $s$。对每个固定 $q\ge1$，
$$
            X_R(s)\le\|X_R^\tau\|_{L^q(P_s)}
                                    \le R^{o(1)}X_R(s).
                                                                    \tag{3}
$$
左边用均值等式。右边先用三角不等式，再对每个点用所引的轴值上界。这里 $\sum_{x\in Q_R} g_s(|x|)\le C X_R(s)$，因为 $G_s(y)\ge g_s(|y|_1)$，将 $x$ 各坐标的绝对值除以三向下取整并保留符号，所得映射有界对一。

由 $q=2$ 时的 Paley–Zygmund，$X_R^\tau$ 在 $P_s$ 下至少以 $R^{-o(1)}$ 的概率达到 $X_R(s)/2$。故每个固定 $0<q<1$ 同样有
$$
                 (\mathbb E_{P_s}(X_R^\tau)^q)^{1/q}
                        \ge R^{-o(1)} X_R(s).
                                                                    \tag{4}
$$
在单个轴向点距离 $R$ 时同理得到 (3)–(4)，只须将两边的行和分别换成对应的条件点积和普通轴值。特别地，任取 $\beta_\chi<a<b\le\beta_c$，有
$$
                   \mathbb E_{P_b}\log G_u(o,R e_1)
                                \ge \log g_a(R)-o(\log R).
                                                                    \tag{5}
$$
确实在 $a,b$ 之间取满测集中的 $s$，在 $s,b$ 之间把一个足够小的固定正阶传到零阶，用[逐对比较 (2)](logline.md#环面上算的对数矩可以直接用)和 $g_s\ge g_a$。同理
$$
                   \mathbb E_{P_b}\log X_R^\tau
                                \ge \log X_R(a)-o(\log R).
                                                                    \tag{6}
$$

## 几乎必然的下界

在 $a,\beta$ 之间另取 $b$，记 $f_R=\log X_R^\tau$。因 $0\le f_R\le\log |Q_R|$，由[全格的对数方差](logline.md#环面上算的对数矩可以直接用)有
$$
                  \int_b^\beta \operatorname{Var}_{P_s} f_R\,ds
                                \le C\log R .
$$
固定 $\epsilon>0$。由 (6) 及单调性，对充分大 $R$，在整个 $[b,\beta]$ 有
$\mathbb E_{P_s} f_R\ge \log X_R(a)-\epsilon\log R/2$。因而
$$
 \begin{aligned}
  P_\beta\{f_R<\log X_R(a)-\epsilon\log R\}
      &\le \frac1{\beta-b}\int_b^\beta
                P_s\{f_R<\log X_R(a)-\epsilon\log R\}\,ds\\
      &\le C_{a,b,\beta,\epsilon}/\log R .
 \end{aligned}
$$
取 $R_n=\lfloor\exp(n^2)\rfloor$ 作 Borel–Cantelli。若 $R_n\le R\le R_{n+1}$，则 $f_R\ge f_{R_n}$，且
$X_R(a)\le C(R_{n+1}/R_n)^3X_{R_n}(a)$。后式只须用外壳上的 $G_a(x)\le g_a(R_n)$ 和 $X_{R_n}(a)\ge c R_n^3 g_a(R_n)$。故在上述概率一事件上填补中间尺度的对数损失为 $o(\log R)$。取可数的 $\epsilon\downarrow0$ 即得 (2) 左侧。右侧在二进尺度直接用均值、Markov 和相同填补即可。两种普通增长指数关于温度参数单调，故在各自左连续点，令 $a\uparrow\beta$ 便得对应指数相等。

## 阈值

当 $\beta_\chi<\beta\le\beta_c$，由[假设温带内的倒数和](../../../ising-to-o-n/work/infrared/inverse.md#结论)，普通 $X_R(a)\gg R^{3/2}$。所以 (2) 蕴含 (1) 的发散。当 $\beta>\beta_c$，普通核有长程序，按[实际条件核与遍历性](logline.md#固定根的磁化率)，逐根行和不能几乎必然有限，因而几乎必然无穷。这一段不要求假设温带存在。$\beta<\beta_\chi$ 的有限性和全部正阶矩的有限性见[指数衰减的求和](quarter.md#达到四分之一)。
