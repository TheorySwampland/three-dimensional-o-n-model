# 随机钉扎后任意单点函数的方差比

取[真实钉扎](pin.md)的三维临界 XY 自由态、半径列及假设，即 $N=R^3$，$X=X_R$，
$$
 X_s/X\le C_0(s/R)^{3/2}\quad(1\le s\le R),\qquad X/\sqrt N\to\infty ,
$$
沿本列全部归一磁场极限为高斯。在固定有界长方体的格点 $D$ 内以概率 $p$ 逐点独立揭示真自旋，记揭示集合为 $S$，全部信息为 $\mathcal P_p=(S,s_S)$。给定这份信息后定义
$$
 \mathfrak R_{R,p}=
   \sup_{(f_i)}
   \frac{\operatorname{Var}(\sum_{i\in D\setminus S} f_i(s_i)
                                  \mid\mathcal P_p)}
        {\sum_{i\in D\setminus S}\operatorname{Var}(f_i(s_i)
                                  \mid\mathcal P_p)} .
$$
这里 $D$ 已按 $R$ 放大。允许按实际报告选任意实平方可积单点函数，只取分母为正的比值。全部点都已读时定义为零。用有理系数的三角多项式即可求上确界，故结果可测。显然 $\mathfrak R_{R,p}\le |D|$。

## 固定强度

记 $G=(\mathbb E[s_i\cdot s_j])_{i,j\in D}$，$d=p/(1-p)$，$Q_p=G(I+dG)^{-1}/X$。对每个固定 $T<\infty$，一致于 $p\le T/X$，
$$
 \boxed{\qquad
       \mathbb E\left|\mathfrak R_{R,p}/X-\|Q_p\|_{\rm op}\right|
                                  \longrightarrow0 .
       \qquad}                                                        \tag{1}
$$
特别是 $d\mathfrak R_{R,p}$ 以趋于一的概率小于 $1-c_{D,T}$，因为 $\|G\|_{\rm op}=O_D(X)$。这里比较的是条件方差比，允许在揭示后同时选取全部频率和系数。

删去常数，把 $f_i$ 在 Haar 正交归一系
$\sqrt2\Re z^k,\sqrt2\Im z^k$（$k\ge1$）中展开，系数记作 $a_i$，在 $S$ 上延零。由单点 Gibbs 密度的上下界，对 $i\notin S$，边缘相对 Haar 密度 $r_i$ 也有一致上下界。因此条件方差与 $\|a_i\|^2$ 一致可比，下界可先减去任意常数再用密度下界。

记 $a^{(1)}$ 为一次系数。先证对全部系数同时有
$$
 \left|\frac1X\operatorname{Var}\left(\sum_i f_i(s_i)
                            \,\bigg|\,\mathcal P_p\right)
           -\langle a^{(1)},(Q_p\otimes I_2)a^{(1)}\rangle\right|
       \le E_R\sum_i\|a_i\|^2,\qquad \mathbb E E_R=o(1).              \tag{2}
$$
对未读的两个不同点且距离大于二，用[局部恒等式 (1)](local.md)逐点将高次角谐波 $z_i^k$ 换成 $g_{i,k}$，条件均值和两点乘积的条件均值都不改变。因为除本站外的自旋已经决定了其它揭示值，且替换后的读数不含远处另一点。对邻近点及同一点，换前、换后的协方差均按 $C\|a_i\|\|a_j\|$ 控制，用密度上界及局部读数的上确界平方和即可，故总误差除以 $X$ 后为 $O(X^{-1})\sum_i\|a_i\|^2$。换后的表可在 $L=\lceil R\rceil$ 截断，按阶乘尾和 $|D|=O(N)$ 计费可忽略。

所得协方差表正是[后验迹估计](trace.md#条件高斯近似)中的增广表 $W/\sqrt X$ 的条件协方差乘二，再压到未读点。该估计的证明对整个增广表给出 Hilbert–Schmidt 范数的平均误差 $o(1)$。线性残差的一次块乘二为 $Q_p\otimes I_2$，高次块由[局部读数的二点估计](local.md)在此归一化下为 $o(1)$，一次与高次间的块为零。这就证明了 (2)。

令 $B$ 为已读点及其余点中 $\|r_i-1\|_2>R^{-1/8}$ 的集合。用 Parseval、同一个局部恒等式及[后验矩界 (5)](trace.md)在终点 $a=1,b_0=0$ 的结论，
$$
 \mathbb E |B|
 \le C Np+C R^{1/4}\mathbb E\|\mathbb E[W\mid\mathcal P_p]\|^2+o(1)
 \le C_T(N/X+R^{1/4}X\log(2R))+o(1)=o(N).
$$
这里用 $X\lesssim R^2$。对任意点集 $B$，写 $P_B$ 为坐标投影，由 $0\le Q_p\le G/X$ 和 $G_{ij}/X\le C N^{-1/2}(1+|i-j|)^{-3/2}$，
$$
        \|P_B Q_p P_B\|_{\rm op}\le C (|B|/N)^{1/2}.
$$
确实，给定行，将最近的 $|B|$ 个点代入核的上界即可。由正性控制交叉块，扔掉 $B$ 使 $Q_p$ 的算子范数误差至多 $C(|B|/N)^{1/4}$。

在好点上，对任意单位一次谐波 $\phi$，按 Haar 内积有
$$
 |\langle f_i,\phi\rangle|^2
   \le \operatorname{Var}(f_i(s_i)\mid\mathcal P_p)
                     \int\phi^2/r_i
   \le (1+C R^{-1/8})\operatorname{Var}(f_i(s_i)\mid\mathcal P_p).
$$
第一步可先减去条件均值，第二步用 $r_i$ 的下界和 $\|\phi\|_\infty\le\sqrt2$。反之只用一次谐波时方差至多 $(1+C R^{-1/8})\|a_i\|^2$。故 (2) 的上界给出所需方差比上界，下界取好点压缩矩阵的最大特征向量作一次系数。坏点的误差已由 $E_R$、$C(|B|/N)^{1/4}$ 及方差一致下界控制，得到 (1)。

## 更高揭示密度下的必要条件

进一步取[弱场检验](excess.md)的过去薄盒 $D$、正时间窗 $U$ 和预测算子 $P,L$。要求同一列满足
$$
      \liminf_R\|(P-L)U\|_2>0,\qquad X\le R^{q+o(1)},\qquad
                             3/2\le q<2 .
$$
最后一项是对增长的额外上界。$\delta>0$ 任意固定，薄盒的横向倍数 $M$ 取充分大。记
$$
   K_R(p)=\inf\{k\ge0:\Pr(d\mathfrak R_{R,p}>k)\le R^{-5}\}.
$$
存在充分慢的 $T_R\to\infty$，$T_R\le\log R$，使得对 $0<b=b_R\le 1/2$，$bR/\log R\to\infty$，有
$$
   \boxed{\qquad
      \int_{T_R/X}^b K_R(p)\,\frac{dp}{p}
                     \ge 2\log\frac{bR}{\log R}-C .
         \qquad}                                                     \tag{3}
$$
特别取 $b=1/\log^2 R$，有确定的 $p_R\to0$，$p_R X\to\infty$，使
$$
   \Pr\!\left(\frac{p_R}{1-p_R}\mathfrak R_{R,p_R}
                            \ge 2/q-o(1)\right)>R^{-5}.               \tag{4}
$$
没有纯接触协方差子列的全局高斯假设下，[预测秩](../spectrum/rank.md)和[远端传递](../../large-charge/outerleg.md)给可用 $q=3/2$ 的列，此时阈值为 $4/3-o(1)$。式 (1) 没有给出多项式小的例外概率，故 (4) 与它的区别包括报告强度及所测分位数两项。

### 真自旋的厚壳

先把[厚壳读数 (1)](shell.md)换成以概率 $b$ 揭示真自旋。若 $A,B'$ 两组点之间的每条路都穿过给定壳的至少 $h$ 个不同内点，且壳与两组不交，在壳内独立随机揭示，记报告为 $\mathcal E$，则
$$
             I(s_A;s_{B'}\mid\mathcal E)
                         \le C |A||B'| (1-b)^h .                    \tag{5}
$$
在有限自由图中先固定揭示集合，对两个端点用[带噪路径 (2)、(3)](../../continuity/noisy-path.md)，高斯精度均取零。交比上界中余下的每条路补上两端边后连接两组。它在路径公式中带有避开全部已读点的指示，关于集合取平均就给 $(1-b)^h$。对两组作链式分解时，先前已用的端点仅在公式中多加避开条件，不改变原路径权。用该文有限窗极限步骤即得 (5)。

在[厚壳构造](shell.md#多个互不相交的壳)中报告换为这些揭示，壳厚仍取 $h=\lceil K\log R/b\rceil$。由 (5) 同样有 $\|T_i'-T_i\|_2\le R^{-10}$。给定所有自旋后各壳的抽签独立，因此该文 (3) 后的截断、平均、再消去独立抽签的步骤全部适用。对任意固定 $\eta>0$ 得 $|V|\le C_\eta$，$\|V-PU\|_2\le\eta$，且
$$
          \mathbb E\operatorname{Var}(V\mid\mathcal P_b)
                                  \le C_\eta(\log R/(bR))^2 .
$$

### 逐点揭示的导数

与[弱场检验](excess.md#两个精度的方差)相同，低端改用[真实钉扎 (2)](pin.md)，只揭示过去，在容纳过去和未来支集的大盒内取窗。由预测差先固定充分小的 $\eta$，再固定 $M$，对角取 $a=T_R/X$。对整个 $[a,b]$ 使用上面同一个 $V$，有
$$
       F(p)=\mathbb E\operatorname{Var}(V\mid\mathcal P_p),
                 \qquad F(a)\ge c>0 .
$$
对独立抽签的乘积概率逐因子求导，得到
$$
 \begin{aligned}
 -(1-p)F'(p)
   &=\mathbb E\sum_{i\notin S,\ i\in D}
         \operatorname{Var}(\mathbb E[V\mid\mathcal P_p,s_i]
                                                \mid\mathcal P_p)\\
   &\le\mathbb E\left[\mathfrak R_{R,p}
                         \operatorname{Var}(V\mid\mathcal P_p)\right].
 \end{aligned}                                                       \tag{6}
$$
第一行用全方差公式。给定报告后，从各未读点中心化单点函数的 Hilbert 直和到条件 $L^2$ 的求和映射，范数平方为 $\mathfrak R_{R,p}$。其伴随作用于中心化的 $V$ 正好给第一行各个条件预测的中心化版本。对实、虚两项分别使用即得第二行。

在超出分位数的事件上用 $\mathfrak R_{R,p}\le |D|$，故 $-F'(p)\le K_R(p) F(p)/p+C R^{-2}$。代入两端的方差界，按[分位数积分](excess.md#用高分位数控制衰减)得到 (3) 和 (4)。此处还缺较高密度下的方差比上界，尤其没有证明 (4) 的大响应必须在典型报告下出现。
