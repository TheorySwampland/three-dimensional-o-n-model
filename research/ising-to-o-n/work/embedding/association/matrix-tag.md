# 任意分量数的局部矩标记和边扰动

取单位球面 $S^{N-1}$，$2\le N<\infty$，在三维格点上比较两套条件规格。相互作用指数为
$$
        \sum_{\{i,j\}} s_i^{\mathsf T} A^u_{ij} s_j
                        +\sum_i H_i^u\cdot s_i,\qquad
        A^u_{ji}=(A^u_{ij})^{\mathsf T},\quad u=0,1 .
$$
只取最近邻，矩阵范数和场模长有共同上界 $K$。允许任意符号、非对称矩阵和非均匀外场。先验为独立均匀球面律。令
$$
 B_{ij}=A^1_{ij}-A^0_{ij},\qquad b_i=H_i^1-H_i^0,\qquad
 e_i=|b_i|^2+\sum_{j\sim i}\|B_{ij}\|_{\rm HS}^2.
$$
取任意一组中心 $I$，只要求每个中心和它的六个邻点处有对应规格的 Gibbs 条件更新。在有限区域内，这允许外面任意的两种不同边界或各自混合。

## 只用一个有限值标记

给定全部自旋，在各点独立地用相同单点通道取标记。假定一次标记可以给出 $s$ 和 $ss^{\mathsf T}$ 每个分量的有界无偏估计，即有一致有界的读数 $X,L$ 满足
$$
                   \mathbb E[X\mid s]=s,\qquad
                   \mathbb E[L\mid s]=ss^{\mathsf T}.
$$
无需读出原自旋。记两律在所用星并集上的标记边缘为 $\lambda_0,\lambda_1$，并写 $\mathcal A(\lambda_0,\lambda_1)=\int\sqrt{d\lambda_0\,d\lambda_1}$ 为 Hellinger 亲和度。

**定理。** 有正数 $c$ 只依赖 $K,N$ 和读数的上界，使
$$
 \boxed{\quad
 \begin{aligned}
 \mathcal A(\lambda_0,\lambda_1)&\le \exp(-c\sum_{i\in I}e_i),\\
 D_{\rm KL}(\lambda_1\Vert\lambda_0),\quad
 D_{\rm KL}(\lambda_0\Vert\lambda_1)&\ge 2c\sum_{i\in I}e_i,\\
 \|\lambda_1-\lambda_0\|_{\rm TV}&\ge 1-\exp(-c\sum_{i\in I}e_i).
 \end{aligned}
 \quad}                                                             \tag{1}
$$
第二行对两个方向分别成立。特别地，平方和无穷时，这两个规格的任意 Gibbs 态给出的标记律都互相奇异。

只需
$$
                            d=N(N+3)/2
$$
个可能的单点标记值。事实上取 $g_1,\ldots,g_{d-1}$ 为所有一次坐标、非对角二次坐标和前 $N-1$ 个对角二次坐标。取 $0<\varepsilon<1/(2d)$，各标记的给定自旋概率为
$$
     p_a=(1+\varepsilon g_a)/d\quad(a<d),\qquad
     p_d=(1-\varepsilon\sum_{a<d}g_a)/d .
$$
那么 $(d\mathbf1_{\{Y=a\}}-1)/\varepsilon$ 无偏估计 $g_a$。最后一个对角元由迹一给出。这些概率可任意接近均匀，代价是 (1) 中的常数依赖 $\varepsilon$。条件一阶与二阶矩都可无偏读出是本定理的充分条件。在 XY 模型只读一个交错符号时，另有[小扭转版本](bit-twist.md)。

## 单点 Ward 测试

写
$$
       h_i^u=H_i^u+\sum_{j\sim i} A^u_{ij}s_j,\qquad
       v_i=h_i^1-h_i^0.
$$
定义星上的多项式
$$
   F_i=(N-1)v_i\cdot s_i-
               v_i^{\mathsf T}(I_N-s_i s_i^{\mathsf T})h_i^0 .
$$
在场 $h$ 的单点球面先验上，坐标的一阶分部积分给
$$
           (N-1)\mathbb E_h s
                        =\mathbb E_h(I_N-ss^{\mathsf T})\, h.
$$
例如对坐标函数的球面梯度应用散度公式，用其球面 Laplace 特征值 $-(N-1)$。所以给定中心以外的自旋，在第一种规格下 $F_i$ 条件均值为零，在第二种下则为
$$
              v_i^{\mathsf T}\mathbb E_{h_i^1}
                (I_N-ss^{\mathsf T})v_i\ge c_1 |v_i|^2.
$$
矩阵下界只须使用 $|h_i^1|\le7K$，条件密度支配均匀球面律乘以 $e^{-14K}$。

再只给定整颗星外部的数据。第二种规格中六个邻点的条件联合密度有一致正下界，因涉及的相互作用有统一界。在独立均匀邻点下，
$$
          \mathbb E|v_i|^2=|b_i|^2+
                    \tfrac1N\sum_{j\sim i}\|B_{ij}\|_{\rm HS}^2 .
$$
因此第二种规格的条件期望至少为 $c_2 e_i$，第一种仍为零。

$F_i$ 在每个位置的次数都不超过二。把单点一次项换成 $X$ 的对应读数，二次项换成 $L$ 的对应读数，分属不同位置的因子作乘积，得到只看标记的 $\widehat F_i$。同点二次项不能用同一份 $X$ 读数自乘。由条件独立性和无偏性，$\widehat F_i$ 保留整星外部给定时的条件均值，且
$$
                         \|\widehat F_i\|_\infty\le C\sqrt{e_i}.
$$

对有限 $I$，按模四坐标取一类中心 $J$，使 $\sum_J e_i\ge 4^{-3}\sum_I e_i$。这些星互不邻接。给定所有这些星外的自旋后，星内更新相互独立，再加标记也不改变这点。置 $S=\sum_J\widehat F_i,E=\sum_J e_i$。有界变量的中心化指数矩界给出
$$
               \lambda_0 e^{tS}\le e^{Ct^2 E},\qquad
               \lambda_1 e^{-tS}\le e^{-c_2 tE+Ct^2 E}
                       \qquad(t\ge0).
$$
因此由 Cauchy，
$$
         \mathcal A(\lambda_0,\lambda_1)
                   \le (\lambda_0 e^{tS}\,\lambda_1 e^{-tS})^{1/2}
                   \le e^{(-c_2t/2+Ct^2)E}.
$$
取固定充分小的正 $t$。相对熵下界由 Jensen 得到，总变差下界由两密度的较小者不超过它们的几何平均得到。任意 $I$ 可取有限子集增大，由忘记标记只会增大亲和度即得 (1)。

## 正交旋转的充要能量条件

回到三维最近邻零场齐次 $O(N)$ 模型，$0<\beta<\infty$。给任意逐点正交矩阵 $R_i$，记 $T_R s=(R_i s_i)_i$，定义
$$
                     \mathcal E(R)=\sum_{\{i,j\}}
                                 \|R_i-R_j\|_{\rm HS}^2 .
$$
对任一 Gibbs 态 $\eta$ 有以下结论。

1. 若 $\mathcal E(R)=\infty$，则 $T_R\eta$ 的上述标记律与**每一份**原 Gibbs 态的标记律互奇。
2. 若 $\mathcal E(R)<\infty$，则存在 $R_\infty\in O(N)$ 使 $R_i\to R_\infty$。真实自旋律 $T_R\eta$ 与共同旋转后的 $T_{R_\infty}\eta$ 等价，因而标记律也等价。

所以当 $\eta$ 在共同的 $O(N)$ 作用下不变，旋转前后标记律等价恰以有限能量为条件。对真实自旋得到相同的充要条件。这允许逐点不同的行列式符号，未要求整个正交群连通。

第一项直接用 (1)，旋转后的边矩阵是 $\beta R_iR_j^{\mathsf T}$，与原矩阵的差范数为 $\beta\|R_i-R_j\|_{\rm HS}$。第二项沿用[有限能量旋转的截断](bit-rotation.md#有限能量的真实自旋)，对各矩阵元用离散 Sobolev 和立方体截断，得到 $R-R_\infty\in\ell^6$。正交群闭给 $R_\infty\in O(N)$。

固定一组实反对称矩阵基 $B_1,\ldots,B_m$。在单位阵附近
$$
                 (t_1,\ldots,t_m)\longmapsto
                            e^{t_1B_1}\cdots e^{t_mB_m}
$$
由逆函数定理有光滑局部逆。在更小邻域取此逆，分量函数关于矩阵元 Lipschitz。对 $R_\infty^{\mathsf T}R_i$ 在所有充分远的位置作此分解。每个坐标 $t_l(i)$ 属于 $\ell^6$ 且梯度平方可和，可在剩余有限位置置为零。有限多点的任意正交变动由有限条件密度严格正而保持等价。

只需验证对于一个固定的反对称 $B$ 和 $\ell^6$ 中梯度平方可和的 $f$，单参数旋转 $e^{f_i B}$ 保持 $\eta$ 的测度类。取有限支撑的截断 $f_n$ 使其梯度趋于 $\nabla f$ 于二范数，且逐点趋于 $f$。截断旋转后相对于 $\eta$ 的密度为 $e^{V_n}$，
$$
           V_n=\beta\sum_{\{i,j\}}s_i^{\mathsf T}
                      (e^{(f_n(i)-f_n(j))B}-I_N)s_j .
$$
相对于 $f_n$ 的线性部分记作 $L(f_n)$。由 $\eta e^{V_n}=1$ 及二次 Taylor 上界，同样把 $f_n$ 换成其任意实倍 $t f_n$，得
$$
      \eta L(f_n)=0,\qquad
      \log\eta e^{t L(f_n)}\le
                \tfrac12\beta \|B\|_{\rm op}^2 t^2 \|\nabla f_n\|_2^2 .
$$
这里二阶导数只用实参数下矩阵指数正交。对差也有同一估计，故线性项在 $L^2$ 中收敛。其余项在上确界范数下收敛，由二阶导数界及 Cauchy。于是密度一致可积且在概率中趋于严格正的随机变量，给出所需等价。有限次复合保持测度类，无需假定各次旋转后的中间律仍为原 Gibbs 态。

这条比较涉及不同的边矩阵。它本身不能区分原规格中两份不同而未加扭转的 Gibbs 态。
