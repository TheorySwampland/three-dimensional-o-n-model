# 将整张高斯中心矩推到超过最近磁根的实场

**研究推导，待复核。** 用[盘系数的增长阶数](rise.md)与[符号簇的压缩](deep.md#与符号簇的二点作解析配对)。在同轴实场上，平方范数比较可以越过原来的 $D^{-1/4}$ 尺度一个固定幂，允许第一根可见。若没有可见根，还可按实际最大倒根继续延长。

## 结论

沿用[两枚分离真点](rise.md#结论)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的原温度周期极限、W、$1<\rho<3/2$ 的可积二荷纪录及格点磁列 $Y$。$K$ 为单色零场协方差，算子范数一。$f$ 取盒内常数或主特征列，$K(f,f)=1$，
$$
     \langle e^{tY_f^1}\rangle=\prod_j(1+\gamma_j t^2/2),
        \qquad D=\sum_j\gamma_j^2,\quad \lambda=\max_j\gamma_j,
           \qquad J=\log(2/D).
$$
令 $\langle\cdot\rangle_t$ 为 $tY_f^1$ 的实场律，$\Sigma_t$ 为全部位置和颜色的协方差，$X=Y-\langle Y\rangle_t$，$Y^{\rm G}\sim\mathcal N(0,K\otimes I_N)$。有固定常数 $b>0$、$A<\infty$，使只要
$$
          1\le a\le\lambda^{-1/2},\qquad
       T=1/(a^2D)\ge J^A,\qquad |t|\le a T^b ,                      \tag{1}
$$
就有
$$
 \boxed{\begin{aligned}
         \|\Sigma_t-K\otimes I_N\|_{\rm HS}&\lesssim T^{-b},\\
    \sum_{k\ge2}\frac{r^k}{k!}
      \left\|\langle X^{\otimes k}\rangle_t
               -\mathbb E[(Y^{\rm G})^{\otimes k}]\right\|_{\rm HS}^2
                    &\longrightarrow0 \quad\text{对某个固定 }r>0.
 \end{aligned}}                                                     \tag{2}
$$
常数不读格距或 $a,t$。两条具体的范围如下。

* 一律可取 $a=D^{-1/4}$，所以对某个 $c>0$，所有 $|t|\le D^{-1/4-c}$ 均适用，协方差误差 $O(D^c)$。
* 若 $\lambda/D\ge J^A$，可取 $a=1/\sqrt\lambda$，所得实场上限为 $\lambda^{-1/2}(\lambda/D)^b$。一般可取 $a=\min\{\lambda^{-1/2}, D^{-1/2}J^{-A/2}\}$。

这里没有把实场律自身的磁化替换为线性响应。文末给出可以这样替换的区间。

## 有非负分解的配对

用 $B(w)$ 表 $z=a w/(1-w^2)$ 的单横轴二点，$K=B(0)$。对 $t$ 如 (1)，取对应的实 $w_*$，有 $1-|w_*|\gtrsim T^{-b}$。暂记 $A_*=B(w_*)$。以 $P$ 表 $K$ 或 $A_*$，均有[非负列的外积表示](../larger/transverse.md#用横向核自身作非负分解)。由[整盘 (1)](arc.md#结论)及[符号簇的配对](deep.md#与符号簇的二点作解析配对)，对任何位置子集 $U$，用下标表示主压缩，有
$$
 \begin{aligned}
  \|P_U\|_{\rm HS}&\lesssim T^{6b}\|K_U\|_{\rm HS},\\
     |\operatorname{tr}[(B(w)-K)_U P_U]|
        &\lesssim(1-|w|)^{-6}T^{6b}\|K_U\|_{\rm HS}^2.             \tag{3}
 \end{aligned}
$$
第一式先在第二点估计中用 $B(w_*)$ 本身作配对，消去其范数即可。对于 $U,V$ 间的一份长方形，第二式右端的最后因子可换成
$\|K_U\|_{\rm HS}\|K_V\|_{\rm HS}$，由同一证明中的非负列极化。

取[增长阶参数](rise.md#结论)的 $\delta,\tau$，$M=\lfloor T^\tau\rfloor$。从 $\operatorname{tr}[(B(w)-K)P]$ 的点对和删掉距盒界至多 $2R T^{-\delta}$ 的各点所及的项。再把剩下位置按边长约 $R T^{-\delta}$ 分成小胞，删去同胞及相邻胞间的项，留下的记为 $F(w)$。由 (3) 及
$K_{ij}\lesssim n^{-1}d_{ij}^{-\rho}$，
$$
 \begin{aligned}
  |\operatorname{tr}[(B(w)-K)P]-F(w)|
       &\lesssim (1-|w|)^{-6}T^{6b-\sigma},\\
      |F(w)|&\lesssim (1-|w|)^{-6}T^{6b},
            \qquad \sigma=\delta\min\{1/2,3-2\rho\}>0 .
 \end{aligned}                                                      \tag{4}
$$
确实边界带主压缩平方和开根至多 $C T^{-\delta/2}$，用每行的平方和。近邻胞对每份费用的几何因子至多 $C T^{-\delta(6-2\rho)}$，合计至多 $C T^{-\delta(3-2\rho)}$。同盒点数上的取整只需调整绝对常数。

## 低次与余项

$F(0)=0$。对 $1\le l\le M$，按[逐点盘系数](rise.md#结论)和 (3) 的整盒估计，有
$$
                      |[w^l]F(w)|\lesssim T^{6b-1/2}.
$$
取 $0<b<\min(\tau/2,\sigma/20,1/100)$。在 $|w|=1-1/M$ 用 (4) 取 Cauchy 估计，再代入 $w_*$，得到
$$
        |F(w_*)|\lesssim
             T^{\tau+6b-1/2}
            + M^6 T^{7b}\exp(-c M T^{-b}).
$$
再按 (4) 首行付删去部分 $O(T^{12b-\sigma})$，即有
$$
                |\operatorname{tr}[(A_*-K)P]|\lesssim T^{-2b}.
$$
分别取 $P=A_*,K$ 并相减即证横向结论。

对纵向协方差 $C_*$ 在同一实场作比较。除了 $A_*$ 的非负分解不变外，解析的一侧由 $B(w)$ 全部换为纵向，(3)、(4) 及逐点系数的界均不变。所以
$|\operatorname{tr}[(C_*-K)A_*]|\lesssim T^{-2b}$。由[空轴比较](../../continuity/last-axis.md#两个比较)有逐项 $|(C_*)_{ij}|\le(A_*)_{ij}$，因此
$$
      \|A_*-C_*\|_{\rm HS}^2
           \le 2\operatorname{tr}[A_*(A_*-C_*)]\lesssim T^{-2b}.
$$
这就证明 (2) 首行。

## 高阶及均值

对任意固定 $k\ge3$ 和逐点模至多 $C f_i$ 的体窗，按[盘内的任意次数 (4)](arc.md#受支配的探针)，实场累积量至多
$$
                C_k T^{2bk}\lambda^{(k-2)/2}
                      \le C_k T^{2bk-(k-2)/4}=o(1) .
$$
这里用 $\lambda\le\sqrt D\le T^{-1/2}$。已有整张协方差的收敛，故[两个独立中心列的重叠论证](deep.md#高阶张量)逐字适用。它只需要横向平方和有界、固定体窗的累积量收敛及零场磁核的平方紧性。得到 (2) 次行。

在不看 $\lambda$ 的第一条具体范围内，进一步缩小 $c>0$ 后，可直接用 $Y-t(K f)\otimes e_1$ 作中心。确实记
$$
      h_i=(K f)_i,\qquad
      b_i=S_R(e_i,f;f,f)
$$
取单实色的[两对单位](first.md#结论)，此处 $e_i$ 为位置单位列。由[单腿根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)，
$$
        |\langle Y_i^1\rangle_t-t h_i|
                                      \le C |t|^3 b_i .
$$
有 $b_i\ge0,\ \sum_i f_i b_i=D$。按[逐格三枚窗 (1)](../harmonic/row.md#结论)及 $f_i\asymp n^{-1/2}$，
$b_i\lesssim f_i D^{1/2+\alpha}$，其中 $\alpha>0$ 固定。该处取宽纪录的证明也能在可积纪录上使用，因为可以增大纪录指数。于是
$$
         \|\langle Y\rangle_t-t(K f)\otimes e_1\|_2
                     \lesssim |t|^3 D^{3/4+\alpha/2}.
$$
取 $c<\min\{b/2,\alpha/8\}$ 即有正幂增益。按[中心化重叠的确定偏移](../largefield/center.md#同一图或两份独立图上的重叠)，此时两个偏移后的重叠仍有一致小指数矩。逐个固定阶展开，确定误差的二范数趋零，故 (2) 次行仍成立，允许缩小 $r$。这个换中心结论并未扩展到 (1) 的全部情形。
