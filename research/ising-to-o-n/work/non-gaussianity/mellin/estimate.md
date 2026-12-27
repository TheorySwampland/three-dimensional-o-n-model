# 半球角权的常数界

**研究推导，含有限区间计算，待复核。** 用[齐次势核](cylinder.md)的球面单位、算子和乘子。取 $z$ 为球面点的第三坐标，
$$
     W=(3/2-z)\mathbf1_{z>0},\quad
     \lambda=15/8,\quad t=1/5,\quad \beta=1493/10000,\quad h=1/2 .
$$
则[首铃条件 (1)](cylinder.md#两项费用)成立，并且
$$
 \boxed{\qquad
       \|A_0\|<16/5,\qquad C_4<53/2,\qquad
       \beta-C_4\frac{-\log(1-t^4D^4)}{2D^4}>0.126
          \quad(D=16/5).
             \qquad}                                                \tag{1}
$$
所有有限的数值比较在[区间算术程序](estimate.py)中给出，运行用 `uv run estimate.py`。它只用有理运算和 Arb 球运算，比较均用严格区间分离。不以采样近似无穷积分。

## 开路

记 $\eta_l(b)=\mu_l(\mathrm i(\lambda/2+b))$，取单位向量 $\sqrt W$，因为 $\int W\,d\nu=1$。要上控
$$
 \langle\sqrt W,\mathcal A_b\sqrt W\rangle
        =\sum_{l\ge0}\eta_l(b)c_l^2,\qquad
        c_l=\sqrt{(2l+1)/2}\int_0^1 (3/2-z)P_l(z)\,dz ,
                                                                    \tag{2}
$$
$P_l$ 为端点值一的 Legendre 多项式。各 $\eta_l$ 在 $(0,\beta]$ 上递增。对 $l\ge1$，这是因为对 $x>0$，
$\log\Gamma(x)-\log\Gamma(x+p/2)$
凸，由三角伽马函数的正项级数逐项相减即可。两自变量为 $l/2-b/2,\ (l+\lambda)/2+b/2$。

对 $l=0$，以 $s>0$ 及 $u=e^{-s}$ 记
$$
       B(s)=\int_{-1}^1(1+u^2-2uv)^{-\lambda/2}dv
        =\frac{(1+u)^{2-\lambda}-(1-u)^{2-\lambda}}{(2-\lambda)u}.
$$
二项式展开给 $2\le B(s)\le 2^{2-\lambda}/(2-\lambda)$。扣去正半轴上的常数后，
$$
   \eta_0(b)=-2/b+\int_0^\infty
      \big[e^{bs}(B(s)-2)+e^{-(\lambda+b)s}B(s)\big]\,ds .
$$
其导数至少为 $2/\beta^2-2^{2-\lambda}/((2-\lambda)\lambda^2)>0$。

取 $M=20$。按 Gamma 递推，$\eta_l(\beta)$ 在 $l\ge1$ 隔两阶递减。$\eta_M(\beta),\eta_{M+1}(\beta)$ 均小于 $1/8$。由 (2) 和 Parseval，所有 $0<b\le\beta$ 的上界为
$$
     \sum_{l<M}\eta_l(\beta)c_l^2+
        \frac18\left[\int_0^1(3/2-z)^2 dz-\sum_{l<M} c_l^2\right]
                     <-5.0100 .
$$
这给首铃条件，保留严格余量。

## 两个无穷尾

在每个实频率 $\xi$，用 $D_\xi$ 表全球乘子 $\mu_l(\xi)$。非零谱的比较可将 $A_\xi$ 换成 $D_\xi^{1/2} W D_\xi^{1/2}$。任一球谐阶子集上相应压缩的四次迹至多为
$$
                \frac12\int W^4\,d\nu
                   \sum_{l\ \text{在子集中}} (2l+1)\mu_l(\xi)^4 .
                                                                    \tag{3}
$$
确实将 $D_\xi$ 在子集外置零。对 $\operatorname{tr}(D_\xi W)^4$ 先用
$\|(D_\xi W)^2\|_2\le\|D_\xi W\|_4^2$
和迹 Cauchy，再对 $\operatorname{tr}(D_\xi^2 W^2)^2$ 用同样的 Cauchy，得 $\operatorname{tr}(D_\xi^4 W^4)$。下标是 Schatten 阶数。各阶的投影核对角为 $(2l+1)/2$，故得 (3)。

若 $l\ge M$ 或 $|\xi|\ge25$，有
$$
             \mu_l(\xi)\le c(l^2+\xi^2)^{-9/16},\qquad c=7/2 .
                                                                    \tag{4}
$$
记 $u=a_l+\mathrm i\xi/2$，$a_l$ 如[球面乘子 (4)](cylinder.md#球面乘子)。对 $\Re w>0$，Gamma 对数导数 $\psi$ 满足
$$
     |\psi(w)-\log w|\le \frac1{2|w|}
        +\frac12\int_0^\infty\frac{dr}{|w+r|^2}
                    \le\frac{1+\pi/2}{2|w|}.
$$
这是对 $\sum_{k=0}^{n-1}1/(w+k)$ 作一次梯形求和、用周期一次 Bernoulli 函数模至多 $1/2$ 再送 $n\to\infty$。在 $u$ 至 $u+p/2$ 的线段积分，用 $2|u|\ge\sqrt{l^2+\xi^2}\ge M$，且
$C_\lambda 2^p \exp[p(1+\pi/2)/M]<7/2$，得到 (4)。

写 $S(b)=M^{-b}(1+M/(b-1))$，这是 $\sum_{l\ge M}l^{-b}$ 的上界。对 $|j|\le50$ 中 $l\ge M$ 的纯高阶块，以及 $|j|>50$ 的整个算子，合计费用至多为
$$
 \frac{c^4}2\int W^4\,d\nu\left[
    (2+1/M)\left(\frac h{2\pi} S(7/2)+\frac14 S(5/2)\right)
         +\frac{M^2}\pi\,\frac27\,25^{-7/2}\right]<0.524 .
                                                                    \tag{5}
$$
对前者和后者都用 (3)。$\mu_l^4$ 的上界先按 $l\ge M$ 和全部频率计，留零频一项，其余用减函数积分及 $\int_0^\infty(1+x^2)^{-9/4}dx\le\pi/4$。$l<M$ 的 $|j|>50$ 部分只用 $|\xi|^{-9/2}$ 积分。尚未计的低高交叉只在 $|j|\le50$。

## 有限矩阵的开销

固定 $\xi=jh,\ |j|\le50$。用投影 $P$ 取 $l<M$，在全空间按低高两块写
$$
 D_\xi^{1/2} W D_\xi^{1/2}
       =\begin{pmatrix}D_0'&F\\ F^*&J\end{pmatrix}.
$$
先用 Beta 积分取模得 $\mu_l(\xi)\le \mu_l(0)$。后者随 $l$ 递减，$\mu_M(0)<b_0=11/100$。于是
$$
   0\preceq J\preceq e I,\qquad e=3 b_0/2,\qquad
   FF^*\preceq E=b_0 D_\xi^{1/2}
       \big(PW^2P-(PWP)^2\big)D_\xi^{1/2}.
$$
记 $D'=D_0'$。从四次迹去掉 $\operatorname{tr}J^4$ 后，剩下的部分至多为
$$
       \operatorname{tr}\big((D')^4+4(D')^2 E+2 E^2+
                               4eD'E+4e^2 E\big).
                                                                    \tag{6}
$$
直接展开，逐项用正半定序和二次迹的单调性；带一个 $J$ 的交叉是 $4\operatorname{tr}D' F J F^*$。

固定方位角次数 $m=0,\ldots,M-1$，负次数和正次数的块相同。$PW^aP$（$a=1,2$）的这一块以 $m\le l,l'<M$ 为指标，矩阵元为
$$
  d_{lm} d_{l'm}\int_0^1 W(z)^a (1-z^2)^m
                       P_l^{(m)}(z)P_{l'}^{(m)}(z)\,dz,\qquad
  d_{lm}^2=\frac{(2l+1)(l-m)!}{2(l+m)!}.
$$
括号上标是普通导数。用有理多项式积分，左右放回 $\sqrt{\mu_l}$，将 (6) 按各块、各频率求和并乘 $h/(2\pi)$，得上界 $25.513$。加上 (5) 得 $C_4<26.037$。

在零频的 $m=0$ 块，$\operatorname{tr}(D')^8<(63/20)^8$，$\operatorname{tr}E^2<1/100$。在该方位角块上用 Schur 补，因
$$
      63/20 + \frac{1/10}{16/5-e}<16/5 ,
$$
全阶的上界严格小于 $16/5$。$\|A_0\|$ 在此块取到，因为角核非负，取最大特征值的非负特征函数再沿方位角平均即可。最后用 $53/2$ 和 $16/5$ 代入[四次迹 (3)](cylinder.md#两项费用)得每单位长度的对数费用小于 $0.023207$，这就给出 (1)。

## 余量的稳定性

同一结论允许 $\lambda$ 在 $15/8$ 的一个固定邻域，并把 $W$ 换成 $W\mathbf1_{z>c_0}$，$c_0>0$ 充分小。对开路仍用截过的 $\sqrt W$ 归一后作试向量。只须在 $b=\beta$ 使用连续性，之前的递增证明在此邻域成立。对 $C_4$ 及算子范数可以直接放回全半球，以非负核比较。固定频率算子关于 $\lambda$ 有范数连续性，由球面行和及支配收敛即可。对迹的级数，由 (4) 的证明有局部一致的 $C(1+l+|\xi|)^{-p}$ 界，四次可和，有限块截断后按 Schatten 范数收敛。因此各处严格不等式仍保持。
