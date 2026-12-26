# 整数荷磁词的一阶端角响应

**有限图推导，待复核。** 用[相对误差](relative.md)的记号。$B(\varphi)$ 是 $V$ 转角 $\varphi$、$U$ 保持零角时的磁词，$B_*=C_0(\sigma)$ 是两个自由端点下的值。置
$$
                       L=B'(0)/\mathrm i.
$$
对 $0<\delta<2$，$1\le|Q|\le(2-\delta)T$ 以及任意固定长度 $n$，有
$$
 \boxed{\quad
     \left|C_Q(\sigma)-B_*+\frac Q T L\right|
                \le C_{n,\delta}\frac{Q^2}{T^2}P_I .
 \quad}                                                             \tag{1}
$$
$P_I$ 是[接场腿权](sector.md#结论)。若 $T$ 足够大，可把它换成 $B=B(0)$。还可按以下方式允许词长增长。在[相对误差 (1)](relative.md#词长和通量的共同范围)的共同范围内，
$$
      \left|C_Q(\sigma)-B_*+\frac Q T L\right|
            \le C_\delta B
                \left[\frac{n^2Q^2}{T^2}+\frac{n^3 |Q|}{T^2}\right]. \tag{2}
$$
两式都在零通量值上作展开。对齐端角处的磁矩 $B$ 与 $B_*$ 一般尚有一阶的 $1/T$ 差异。

## 一个角分布的对称差

取余图或原图的角分布，曲率暂记 $S$，归一配分为 $H$，第 $j$ 个 Fourier 系数与常数项的比为 $R_j$。对 $1\le j\le S/2$、$|l|\le n$，当 $n^2\le C_0 S,\ nj\le C_0 S$ 时，
$$
 \left|\frac{R_{j+l}-R_{j-l}}{2R_j}+\frac{lj}{S}\right|
   \le C_{C_0}\left[\frac{n^2j^2}{S^2}+\frac{n^3 j}{S^2}\right].
                                                                    \tag{3}
$$
同样有
$$
 \left|\frac{R_{j+l}+R_{j-l}}{2R_j}-1\right|
           \le C_{C_0} n^2\left[\frac1S+\frac{j^2}{S^2}\right].      \tag{4}
$$

若 $j^2\le S$，按[荷系数比较 (3)](sector.md#荷系数的相邻比)逐个相乘有 $R_j\ge c>0$。在真实角律中 (4) 由 $|1-\cos l\varphi|\le l^2(1-\cos\varphi)$ 立即得到。为证 (3)，先取有限的角乘积 $H(c)=\prod_i[1-b_i(1-c)]$，$S=\sum b_i$，$b_i\le1/2$。有
$$
         0\le \frac{H'(c)}S-H(c)
                 \le C(1-c)e^{-S(1-c)}\quad (-1\le c\le1).
$$
逐个删去一个因子展开即可，端点不作除法。对 $\sin(j\varphi)H(\cos\varphi)$ 分部积分得
$$
       \mathbb E[\sin(j\varphi)\sin\varphi]
                              =jR_j/S+O(j/S^2),
$$
其中 $\mathbb E$ 表真实角平均。误差由上式、常数项 $\asymp S^{-1/2}$ 和 $|\sin j\varphi|\le j|\sin\varphi|$ 得到。又
$|\sin(l\varphi)-l\sin\varphi|\le C |l|^3|\varphi|^3$ 于 $|\varphi|\le\pi$。合用四阶角矩得 (3)。上述乘积估计和分部积分可直接取极限。

若 $j^2>S$，将独立对称增量之和按 $e^{tQ}$ 倾斜，使均值恰为 $j$。仍先取有限乘积。均值是
$$
       \sum_i\frac{b_i\sinh t}{1+b_i(\cosh t-1)}
                     \ge 2S\tanh(t/2).
$$
故所需 $0\le t\le Cj/S$，且 $t=j/S+O((j/S)^3)$。倾斜后每个增量的零概率有常数下界，非零概率与 $b_i$ 可比，故总方差 $V\asymp S$。记中心化后的特征函数为 $\chi(z)$，$|z|\le\pi$。直接取各因子模的平方，保留零与非零之间的交叉项，及在小邻域内作对数 Taylor 展开，得
$$
       |\chi(z)|\le e^{-c S z^2},\qquad
       \log\chi(z)=-Vz^2/2+O(S|z|^3)\quad(|z|\le c_1).
$$
每项三阶余数至多 $C b_i |z|^3$，因为非零概率为 $O(b_i)$。特别
$|\operatorname{Im}\chi(z)|\le C S |z|^3 e^{-c S z^2}$ 于小邻域内。中心化后格点零的概率至少为 $c/\sqrt S$，可令 $z=y/\sqrt V$ 作积分，由上两式和高斯主项得到。对有界的 $S$ 可直接用 (3) 所引相邻比界和 $t$ 有界。

读倾斜律在 $j+l$ 与 $j$ 的概率之差。实部乘 $1-\cos(lz)$，虚部乘 $\sin(lz)$，上两式给绝对差 $O((l^2+|l|)S^{-3/2})$。故
$$
          R_{j+l}/R_j=e^{-tl}\big[1+O(n^2/S)\big].
$$
因 $n|t|$ 有界，代入 $l,-l$ 后，$n^2/S$ 可由 $n^2 j^2/S^2$ 支付，得到 (3)、(4)。取原角乘积极限时先允许 $j\le 3S/4$，只是把 $t$ 的常数上界稍放宽。

## 换回插入路

写 $d\lambda=w\,d\nu_I$，$D_a=r^a_0/r_0$，$l$ 是接到 $V$ 的符号和。由[有向配偶展开](relative.md#按取向选择插入路)，$L=\int l\,d\lambda$。只看 $l\ne0$ 的部分，(1) 的证明可用
$$
 \begin{aligned}
  \int_{l\ne0}(1+T-T_a)\,d\lambda &\le C_n P_I,\\
  \int_{l\ne0,\,T_a\le T/4}D_a\,d\lambda
                                &\le C_n e^{-\eta_n T}P_I .
 \end{aligned}                                                       \tag{5}
$$
第一行用 $w\le2^{n/2}$、$r\ge1$ 和[一次交换 (4)](factorial.md#从自由端点恢复零角)，第二行用[接场权的降损尾 (6)](sector.md#接场腿权下的大幅降损)及 $D_a\le C\sqrt{1+T}$。证明 (2) 时第一行可换成 $C n^2 B$，仅积分 $1$ 时用 $B$。第二行可换成 $C(1+T)^{-4}B$，见[按取向选择插入路](relative.md#按取向选择插入路)，必要时缩小共同范围内的常数 $c$。

只需处理 $j=Q>0$，反向时改 $l$ 的符号。若 $j>T/8$，用已有的[有向差](sector.md#结论)、[相对差](relative.md#词长和通量的共同范围)及 $|L|\le C_n P_I$ 或 $n B$ 即够。设 $j\le T/8$。可忽略 $T_a\le T/4$ 的部分，因为按 Ginibre，
$$
             R^a_{j\pm l}/R_j\le R_{j\pm l}/R_j\le C
$$
在所需范围内成立，常数同各自结论。下文将两种证明共写，用 $B'$ 表 (1) 中的 $P_I$ 或 (2) 中的 $B$，前一种情况常数还可依赖 $n$。由 $D_a\ge1$、$B_*\le B$ 及[插入路公式 (8)](sector.md#保留全部外腿的方向)，
$$
       \int(D_a-1)\,d\lambda
             \le\int D_a(1-R^a_l)\,d\lambda\le C n^2 B'/T .
$$
再置 $U_a=R^a_j/R_j\in[0,1]$。用 $B_*\le(C_j+C_{-j})/2$，有
$$
 \begin{aligned}
    \int D_a(1-U_a)\,d\lambda
    &\le\int D_a\left[1-R^a_l+
           \frac{R^a_{j+l}+R^a_{j-l}-2R^a_j}{2R_j}\right]d\lambda\\
    &\le C n^2 (T^{-1}+j^2/T^2) B' .
 \end{aligned}
$$
第二步用 (4) 乘 $U_a$，坏集用 (5)。两处括号在 $l=0$ 时都为零。现在对 (8) 取反对称部分，在好集用 (3)，得到主项
$$
              -\int_{T_a>T/4}D_a U_a\, \frac{lj}{T_a}\,d\lambda .
$$
依次换 $T_a$ 为 $T$、$D_a U_a$ 为一，再补全坏集。总误差按 (5) 和上两式至多
$$
      C B'\left[
         \frac{n^3 j}{T^2}+\frac{nj}{T}n^2
                         \left(\frac1T+\frac{j^2}{T^2}\right)\right].
$$
由于 $nj/T$ 有界，此项和 (3) 的误差均在目标内。对称部分直接用已得的二次差，证明 (1)、(2)。

## 整数流与角响应

对普通有向边 $ij$，取 $B(\varphi)=\langle z_i\bar z_j\rangle_{h(\varphi)}$。按实际箭头约定，$ij$ 方向的权为 $J_{ij}z_i\bar z_j/2$，端点插入为 $(z_V\bar z_U)^Q$。由 (1) 得
$$
    \left|\mathbb E_Q I_{ij}+\frac{J_{ij}Q}{T}\,
                \partial_\varphi\big|_0
                       \langle\sin(\theta_i-\theta_j)\rangle_{h(\varphi)}
           \right|
            \le C_\delta J_{ij} (Q/T)^2 M_{ij}.
$$
这是同一张图上固定整数流与对齐处相位微分的比较。对大面积上的有号求和须按权累计误差，尚不能直接据此交换柱尺度和求导。
