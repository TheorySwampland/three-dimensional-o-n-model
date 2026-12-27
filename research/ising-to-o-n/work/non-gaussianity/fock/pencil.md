# 多仿射式的块谱与同时 Wick 消去

**研究推导，待复核。** [有号盒比较](resolvent.md)使用逐元二点开根的算子范数。要把定阶估计推到全部阶，这里改用各块之间的二点**一次和**。关键是对实稳定多仿射式逐次只分为两块。在这两个方向上使用[三元确定行列式表示](../../../../phase-diagram/work/resample/determinant.md#每张源表可以分别带符号)，可以比较全表的根与所有分块的根。

## 结论

取 $k$ 变量实稳定多仿射式 $P$，其中 $P(0)=1$、$\partial_iP(0)=0$。记 $B_{ij}=-\partial_i\partial_j P(0)$，逐项非负。取单点及不交的对作为块，记对的集合为 $\mathcal D$。给定任意正数 $d_i$，写
$$
               L=\sum_{\substack{i<j\\i,j\text{ 分属不同块}}}
                                      \frac{B_{ij}}{d_i d_j}.
$$
令 $\mathcal E$ 是任意允许收缩的对的集合，要求 $\mathcal E\supseteq\mathcal D$。则
$$
 \boxed{\quad
 \left|[t_1\cdots t_k]\,
        P(t)\exp\!\left(\sum_{\{i,j\}\in\mathcal E}B_{ij}t_it_j\right)
            \right|^2
     \le e^{4L}\prod_{i=1}^k d_i^2\!
             \prod_{\{a,b\}\in\mathcal D}
                       \left(1+\frac{4B_{ab}}{d_a d_b}\right).
         \quad}                                                    \tag{1}
$$
特别地允许将标号分成两侧，只在各侧内部作 Wick 排序。若只收缩 $\mathcal D$，则 $e^{4L}$ 可改成 $e^{2L}$。

## 两块的谱

用形式记号 $P(t)=\mathbb E\prod_i(1+t_i Z_i)$，如[两点及块](resolvent.md#两点及块)。任意 $I\subseteq[k]$ 上取
$$
       Q_I(v)=\mathbb E\prod_{i\in I}(v_i+Z_i)
              =\prod_{i\in I}v_i\ P\big((1/v_i)_{i\in I},0_{I^c}\big).
$$
在零处用多项式延拓。$Q_I$ 实稳定，因未用的变量可特化到零，全在上半平面的 $v_i$ 取倒数后全在下半平面，而 $P$ 为实系数。对任意实 $u_i$，令 $\lambda(I)$ 是首一式
$$
              \frac{Q_I((u_i+d_i t)_{i\in I})}{\prod_{i\in I}d_i}
$$
的全部实根表，保留重数。

若 $I=A\sqcup C$，对每个实凸函数 $\phi$ 有
$$
     \sum_{\lambda(I)}\phi(\lambda)\ \ge\
        \sum_{\lambda(A)}\phi(\lambda)+\sum_{\lambda(C)}\phi(\lambda).
                                                                    \tag{2}
$$
确实，将 $I$ 的式子里 $A,C$ 两组的 $t$ 分别改为 $x,y$，得二元实稳定式，最高次部分为 $x^{|A|}y^{|C|}$。齐次化至 $|I|$ 次，关于方向 $(1,1,0)$ 双曲。齐次参数非零时沿此方向的实根性由二元实稳定性给出，参数为零时直接看最高次项。由 [Helton–Vinnikov 定理，见 Hanselka 定理 1](https://arxiv.org/pdf/1411.1661#page=1)，在该方向作合同归一后，原二元式有表示
$$
                       \det(x E+y(I_{\rm mat}-E)+H)
$$
其中 $E,H$ 实对称，$I_{\rm mat}$ 是单位阵。最高次项使 $E$ 的本征值为 $|A|$ 个一及 $|C|$ 个零，故 $E$ 是正交投影。取 $y^{|C|}$ 的系数，左边给 $A$ 表的首一式，右边给 $-H$ 在 $E$ 像上的压缩的特征多项式。取 $x^{|A|}$ 同样得到另一压缩。故 $\lambda(A),\lambda(C)$ 合并后就是 $-H$ 在两个压缩本征基合成的基下的对角。逐个基向量用凸性，求和即得 (2)。每次二分可另取矩阵。

## 用平方和的增量

记 $\lambda$ 为全表的根，$\mu$ 为各块根的并表。比较首三项系数给
$$
         \sum_{\lambda(I)}\lambda^2
               =\sum_{i\in I} u_i^2/d_i^2
                     +2\sum_{\substack{i<j\\i,j\in I}}B_{ij}/(d_i d_j).
$$
这里用了一次矩为零。故 $\sum\lambda^2-\sum\mu^2=2L$。对
$\phi(x)=x^2-\log(1+x^2)$，有 $\phi''(x)=2x^2(3+x^2)/(1+x^2)^2\ge0$。重复 (2) 后得到
$$
       \frac{|Q_{[k]}(u)|^2}{\prod_i d_i^2}
              =\prod_\lambda\lambda^2
              \le\prod_\lambda(1+\lambda^2)
              \le e^{2L}\prod_\mu(1+\mu^2).
                                                                    \tag{3}
$$

单点取 $u_i=0$。每对 $\{a,b\}$ 取
$$
   u_a/d_a=u_b/d_b=\sigma_{ab}\sqrt{B_{ab}/(d_a d_b)},\qquad
                         \sigma_{ab}\in\{-1,1\}.
$$
单点根为零，每对的两个根是零与 $-2u_a/d_a$。于是 (3) 右端的乘积正好给 (1) 的对因子。各对符号独立等概率平均，$Q_{[k]}(u)$ 的每对因子换成 $Z_aZ_b+B_{ab}$。平方用 Jensen 即证 $\mathcal E=\mathcal D$ 的断言。

最后在 $\mathcal E\setminus\mathcal D$ 中先指定所有要收缩的对。其余标号保留原来的 $d_i$，每对删去一端时留下的端改成单点，所以 $L$ 及对因子的乘积均不增。在平方以前，已收缩部分只须另付相应的 $B_{ij}/(d_i d_j)$ 的乘积。各部分匹配的和由所有子集之和上控，至多 $e^L$，遂得 (1)。
