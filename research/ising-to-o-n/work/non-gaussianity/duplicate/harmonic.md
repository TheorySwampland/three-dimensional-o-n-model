# 磁四阶亏损控制全部高偶荷的单点线性投影

**研究推导，待复核。** 有限零场铁磁单位球面图，$N=2,3,4$。不需极点与标度假设。取任意非负实磁窗 $f$，令 $M=\sum_i f_i s_i$ 并归一到 $\langle M_1^2\rangle=1$，记
$$
       \Delta=1-\langle M_1^4\rangle/3,\qquad
       z_i=s_i^1+\mathrm i s_i^2,\qquad m=M_1+\mathrm i M_2 .
$$
对每个固定整数 $k\ge2$，任意实或复系数 $h_i$，令 $L=\sum_i h_i z_i^{2k}$。则
$$
     \boxed{\qquad
            |\langle \bar L m^{2k}\rangle|^2
               \le C_{N,k}\,\Delta(1+\log_+(1/\Delta))^k
                                                  \langle|L|^2\rangle .
              \qquad}                                               \tag{1}
$$
零亏损时右侧按零读。等价地，磁幂在全部单点 $2k$ 荷所张空间上的正交投影平方范数受同一常数控制。格点数与权的符号均无影响。尤其[磁极点](../arrival/polemode.md)的三、四分量图列上，虽然真二荷须线性恢复 $m^2$，真四荷对 $m^4$ 的线性投影却须消失。

## 给定两份振幅无序对

把坐标分成 $X,Y$ 两块，维数 $p,q\in\{1,2\}$。记 $a_i=|X_i|^2$，$P=|M_X|^2,Q=|M_Y|^2$。两份独立样本用撇号区分，$\mathcal U$ 给出逐点无序对 $\{a_i,a_i'\}$。取 $r,s\ge1,\ r+s=k$，置 $F=P^r,G=Q^s$，则
$$
        Z=\tfrac12\mathbb E[(F-F')(G'-G)\mid\mathcal U]\ge0 .
$$
确实给定全部振幅，两块方向独立。给定振幅的 $F$ 的均值随 $a$ 不减，$G$ 的均值不增，因为单块的偶磁矩在一维由 Ising 相关不等式，在二维由旋转化为单轴偶矩后用角差余弦与余弦字的 Ginibre 不等式。端窗非负。由[振幅格条件](../../os/vector/cluster.md#振幅单调差与正链权)，给定 $\mathcal U$ 后各点排序号仍有格条件，且全体换号对称。两个差的条件角均值都是递增奇函数，见[无序对正性](../discovery/gap.md#一张非负密度)。

记 $u_j=\langle M_1^{2j}\rangle/(2j-1)!!$。由[实方向根式](../traceaxis/tilt.md#与普通源相同的交错)，
$\sum_j u_j t^j/j!=e^{a t}\prod_i(1+\lambda_i t)$，$a,\lambda_i\ge0$，$a+\sum\lambda_i=1$。所以 $u_j$ 是独立抽 $j$ 次时质量 $\lambda_i$ 的各个原子都没有重复的概率，余量 $a$ 取连续分布。故 $0\le1-u_j\le\binom j2\Delta$。记 $c_{d,j}$ 为标准 $d$ 维高斯平方长度的 $j$ 次矩。由球面对称，
$$
  \mathbb E Z=-\operatorname{Cov}(F,G)
       =c_{p,r}c_{q,s}(u_r u_s-u_k)\lesssim_{N,k}\Delta,\qquad
  \|Z\|_t\lesssim_{N,k} t^k\quad(t\ge2).
$$
高矩只需条件 Jensen、Hölder 和 $u_j\le1$。在一次与 $t$ 次范数间插值，取 $t=3+\log_+(1/\Delta)$ 即得
$$
                 \mathbb E Z^2
                      \lesssim_{N,k}\Delta(1+\log_+(1/\Delta))^k .
                                                                    \tag{2}
$$

对于任意逐点可加的 $B=\sum_i b_i(a_i)$，由于 $B+B'$ 由 $\mathcal U$ 可读，
$$
   \operatorname{Cov}\big(B,(F-\mathbb EF)(G-\mathbb EG)\big)
              =-\mathbb E[(B+B'-2\mathbb E B)Z].                    \tag{3}
$$
展开两份独立即得。其平方绝对值至多 $2\operatorname{Var}(B)\mathbb E Z^2$，复系数时方差按模方。

## 只留最高球谐

令 $Y_{2k}$ 为齐次多项式 $|x_X|^{2k}$ 在 $\mathbb R^N$ 上的最高次调和部分，取
$B=\sum_i\bar h_i Y_{2k}(s_i)$。它只读各点 $a_i$，因为在两块各自旋转下不变。该球谐非零，取一根 $X$ 轴加 $\mathrm i$ 倍一根 $Y$ 轴所得复零向量，原多项式值为一，而所有含 $|x|^2$ 因子的低项为零。共同旋转后，$B$ 均值为零，和 $M$ 的任意低于 $2k$ 次多项式正交。又
$$
           |M_X|^{2r}|M_Y|^{2s}
                =(-1)^sY_{2k}(M)
                         + |M|^2\cdot (\text{次数 }2k-2\text{ 的多项式}).
$$
后项在角方向上只含较低球谐。故 (3) 左边就是 $(-1)^s\mathbb E[B Y_{2k}(M)]$。

任意两处向量的联合律在共同正交变换下不变时，同一阶球谐的两点积平均只随该球谐的球面平方范数成比例。这可固定两长度和夹角后用球谐加法定理，齐次延拓到非单位长度。也可把两枚无迹对称张量在旋转后展开，所有同侧配对都消失，只余两张量的完全收缩。令 $\gamma>0$ 为 $Y_{2k}$ 与 $(x_1+\mathrm i x_2)^{2k}$ 的球面平方范数之比，便有
$$
          \mathbb E[B Y_{2k}(M)]=\gamma\langle\bar L m^{2k}\rangle,
          \qquad \mathbb E|B|^2=\gamma\langle |L|^2\rangle .
$$
代入 (2)、(3) 即得 (1)。

## 两处限制

$k=1$ 时不能给两块各放正整数次幂。取一项为常数则 (3) 为零，取两项各一次则已经是中心乘积的四次式，对标准高斯的二次多项式正交。因而未从 (1) 得到[二荷严格常数](../arrival/polemode.md#正秩一增边后一个高斯向量的二次型)。

若改用两处 $i\ne j$ 的二荷积，其最高次即使也是四荷，$B+B'$ 一般也不再由无序对可读。例如 $a_i a_j+a_i'a_j'$ 中有 $\tfrac12(a_i-a_i')(a_j-a_j')$，需要两点相对的排序号。只在同一处放四荷避开了这项。
