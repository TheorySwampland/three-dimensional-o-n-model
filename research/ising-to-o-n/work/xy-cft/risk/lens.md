# 整球外真场已知时，贴边弱报告的预测增益

**条件推导，待复核。** 取三维自由 XY 的共形磁场实现，$1/2<\Delta<3/4$，每球有[开环带 Markov 分隔](../entropy/domain.md)。只用后者及[同色 Wick 界](../../os/cluster.md#分量不等式)、共形律与反射正性。取半径 $r$ 的欧氏开球 $D$，$W$ 是其闭包外的全部真磁场。把球内磁场乘 $\sqrt t$ 加标准白噪声，给出**整个**报告 $Y$，允许与真外部紧贴。令
$$
       \kappa=r^{3-2\Delta},\qquad
       V=E|F-E[F\mid W]|^2,\qquad |F|\le1 ,
$$
其中 $F$ 可以是全场的任一复读数。对任意
$$
            2<p<\frac2{2\Delta-1},\qquad 0<\sigma<1/2
$$
存在 $c,C>0$，若 $t\kappa\le c$，则对 $0<\eta\le1/4$，
$$
 \boxed{\quad
 E|E[F\mid W,Y]-E[F\mid W]|^2
         \le C\eta^{1/4} V^{1-\sigma}
                     + C\eta^{-p-1}(t\kappa)^p .
       \quad}                                                        \tag{1}
$$
特别地，若 $V\ge r^a$，$a<p(3-2\Delta)$，则存在 $\epsilon>0$ 使 $t\le r^{-\epsilon}$ 时右端为 $o(V)$，随 $r\downarrow0$ 一致成立。只需取 $\eta=r^\lambda$，$\lambda>0$ 充分小，再取 $\sigma$ 使 $a\sigma<\lambda/4$。

## 镜像重叠的中心化

先只取一列有限格胞正交坐标。各坐标是两实色各自的格胞积分除以体积平方根，格胞可用任意互离可测分块，须落在各自的下述距离层中。取有限多层，细分并添层即可递增生成全部报告。记 $X$ 为这些无噪坐标，$X'$ 是给定 $W$ 后的条件独立副本，
$$
                    O=X\cdot X',\qquad m=E[X\mid W],
                    \qquad \mu=E O=E|m|^2.
$$
下列界的常数不依赖投影，
$$
 \boxed{\quad
   Ee^{s(O-\mu)}\le e^{C s^2\kappa^2}\quad(0\le s\kappa\le c_0),
                \qquad \|O-\mu\|_p\le C_p\kappa .
       \quad}                                                        \tag{2}
$$
$\mu$ 本身不必随分块加密保持有界。第二项包含负向偏差，不能只从第一项读取。

换成单位球坐标。由[反演和球面接缝的等距](../../ising-iii/germ.md)，$(X,X')$ 未给定 $W$ 时的联合律正是 $(X,\Theta X)$，$\Theta$ 为球面反演。事实上在接缝上给定后两侧独立，反演固定接缝且保持场律。故镜侧坐标也为非负窗乘单色磁场。若格胞穿过反演中心，可先舍去原点附近再用二点均方及 Wick 取极限。两个同侧的单色核在单位坐标下均为 $c_*\kappa|x-y|^{-2\Delta}$，异侧为
$$
         c_*\kappa(1-2x\cdot y+|x|^2|y|^2)^{-\Delta}
                              \le c_*\kappa|x-y|^{-2\Delta}.
$$
全部坐标的协方差矩阵 $A$ 满足 $\|A\|_{\rm HS}\le C\kappa$，因为 $4\Delta<3$。用同协方差中心高斯向量替换该坐标表，所得二次式记 $O_G$。由同色 Wick，
$$
       0\le E O^j\le E O_G^j,\qquad E O=E O_G .
$$
这些比较也适用于任意坐标子表。以 $A^{1/2}$ 夹住交换两份的矩阵的一半，所得实对称矩阵的特征值 $\lambda_i$ 有 $\sum\lambda_i^2\le C\kappa^2$。故 $O_G-\mu$ 是系数 $\lambda_i$ 的独立中心化高斯平方和。高斯指数积分及精确相同的一次项给 (2) 的第一式。小 $s$ 展开可由高斯偶矩支配绝对收敛。

对 $g=2^{-j}$，把球中距球面在 $(g/2,g]$ 的部分称为第 $j$ 层，重叠限制记作 $O_j$。该层有
$$
            \mu_j=E O_j\le C\kappa g^{1-2\Delta},\qquad
            \|A_j\|_{\rm HS}\le C\kappa g^{2-2\Delta}.
$$
第一式直接用异侧核至多 $C\kappa g^{-2\Delta}$ 和总体积 $O(g)$。第二式中，固定 $x$，积分 $|x-y|^{-4\Delta}$ 到距离 $g$ 付 $C g^{3-4\Delta}$，随后的二进距离 $l\ge g$ 每档体积至多 $Cgl^2$，因 $4\Delta>2$ 求和仍是这一量级。再积 $x$ 即得。二阶 Wick 消去同一均值给
$$
           \|O_j-\mu_j\|_2\le C\kappa g^{2-2\Delta}.
$$
任意大偶数 $q$ 阶不作消去，用高斯偶矩即有
$\|O_j-\mu_j\|_q\le C_q\kappa g^{1-2\Delta}$。插值到 $p$ 阶，其 $g$ 指数随 $q\to\infty$ 趋于 $1-2\Delta+2/p>0$，故可选固定 $q$ 在层上求和。这证明 (2)。

## 只在罕见资料上舍去预测

取常数 $T>2$，下文可依赖 $\sigma$ 选大，置 $s=Tt$，$t>0$。由 (2) 及条件收缩，
$$
   \||m|^2-\mu\|_p+\|X\cdot m-\mu\|_p\le C_p\kappa,\qquad
   \|(E[e^{s(O-\mu)}\mid W]-1)_+\|_p\le C_p s\kappa .
$$
最后一式用 $s(O-\mu)_+\exp(s(O-\mu)_+)$ 和 (2) 的正向指数界，$s\kappa$ 取充分小。称 $X$ 通过筛选，若 $|X\cdot m-\mu|\le\eta/s$，记此事件为 $A$。保留同时满足下列三项的 $W$，
$$
  \big||m|^2-\mu\big|\le\eta/s,\quad
  E[e^{s(O-\mu)}\mid W]\le1+\eta,\quad
                     P(A^c\mid W)\le\eta .
$$
不保留的 $W$ 总概率加上 $P(A^c)$ 至多
$C_{p,T}\eta^{-p-1}(t\kappa)^p$。

固定保留的 $W$，以下 $E_*$ 取给定 $W,A$ 的律。报告减去已知的 $\sqrt t\,m$，把信号写成 $S=X-m$。两份独立同律 $S,S'$ 满足
$$
   E_* e^{s S\cdot S'}\le e^{3\eta}(1+\eta)(1-\eta)^{-2}
                          \le 1+C\eta .
$$
这是在两份样本各通过筛选后逐项展开内积。因 $E_* S\cdot S'=|E_*S|^2\ge0$，对 $0\le u\le s$ 以上指数期望均在 $[1,1+C\eta]$ 中。所以
$$
                   E_* |e^{t S\cdot S'}-1|^2\le C\eta .              \tag{3}
$$

## 从纯噪声换回真实报告

设 $L_u(y,S)$ 为 $\sqrt u\,S+N$ 对纯噪声 $\gamma$ 的密度，$p_u=E_*L_u$。上节给 $\|p_s\|_{L^2(\gamma)}^2\le1+C\eta$。由[高斯降剂的负矩](../arm/report.md#整盒报告的负矩)，任意固定 $h>0$，选 $T>2(1+h)$ 就有 $\int p_t^{-h}d\gamma\le C_h$。记
$$
      G=F-E_* F,\qquad V_*=E_*|G|^2,\qquad
      f(y)=E_*[G\mid \sqrt t\,S+N=y].
$$
由 $\int |f|^2 p_t\,d\gamma\le V_*$，$|f|\le2$，Hölder 及负矩给
$\|f\|_{L^2(\gamma)}\le C_\sigma V_*^{1/2-\sigma}$，只需取
$h=(1-2\sigma)/(2\sigma)$。另一方面，按 (3)，
$$
  \int |E_*[G L_t(y,S)]|^2 d\gamma(y)
      = E_*[G\bar G'(e^{t S\cdot S'}-1)]
                         \le C\sqrt\eta\, V_* .
$$
两式相乘得到
$$
           \int |f|^2 p_t\,d\gamma
                   \le C_\sigma\eta^{1/4} V_*^{1-\sigma}.
$$
在实际实验中额外告诉所用筛选是否通过，预测增益只会增加。固定 $W$ 后，告知一次筛选以及处理未通过部分，额外费用至多 $C P(A^c\mid W)$。不保留的 $W$ 上用常数。对保留部分，以 $P(A\mid W)$ 加权，$V_*$ 的加权平均不超过 $V$。Jensen 即得 (1)。最后放开格胞坐标，条件均值鞅收敛。整个计算没有对无限维报告减去一份未经证明平方可积的边界漂移。
