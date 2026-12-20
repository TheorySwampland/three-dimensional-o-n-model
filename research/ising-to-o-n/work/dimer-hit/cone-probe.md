# 单个零场四阶量控制整盒复向量场

## 定理

任取有限铁磁单位球面图，$N\ge2$。以下证明也适用于[球面 Lee–Yang 定理](../continuity/cone-source.md#实铁磁图)中的实各向异性边和同点二次项。原模型零外场，写 $s_i=(X_i,V_i)$，第一轴为该定理中的特殊轴。对非负窗口 $U,W$ 和复向量源 $h,l$ 写
$$
 \begin{gathered}
   X_U=\sum_i U_i X_i,\qquad
   H(h)=\sum_i h_i\cdot s_i,\qquad Z(h)=\mathbb E e^{H(h)},\\
   \chi_{WU}=\mathbb E X_W X_U,\qquad
   D_U=-\operatorname{cum}_4(X_U)/3\ge0 .
 \end{gathered}
$$
源作用双线性，复向量长度则用 Hermitian 范数。存在绝对常数 $A$，例如 $A=16e$，使以下各式同时成立，常数不依赖图、$N$、耦合、外腿数或窗口。

对每个 $k\ge2$ 和 $2k$ 个任意源 $h^j$，若 $\|h_i^j\|\le U_i$，则
$$
  \boxed{\quad
   \frac{|\operatorname{cum}(H(h^1),\ldots,H(h^{2k}))|}{(2k)!}
            \le \frac{A^{2k}}{k}\,(D_U/4)^{k/2}.
      \quad}                                                       \tag{1}
$$
允许第一条腿改为 $\|l_i\|\le W_i$，$W$ 与 $U$ 之间不要求任何支撑或大小关系。对每个 $k\ge1$ 有
$$
 \boxed{\quad
 \frac{|\operatorname{cum}(H(l),H(h^1),\ldots,H(h^{2k-1}))|}
      {(2k-1)!}
       \le 8A^{2k-1}\chi_{WU}(D_U/4)^{(k-1)/2}.
       \quad}                                                      \tag{2}
$$
也就是说，即使额外观测与源窗的二点趋零，余项仍带这个二点因子。第一式在四阶时是[同窗四点支配](rigidity.md#有限图上的双重支配)的一种较粗版本，作用在于所有阶统一地只损失指数因子。

记 $q=A^2\sqrt{D_U}/2$。当 $q<1$ 时，所有 $\|h_i\|\le U_i$ 上 $Z(h)$ 都无零点，在零点值为零的对数分支上有
$$
 \begin{aligned}
 \left|\log Z(h)-\tfrac12\mathbb E H(h)^2\right|
     &\le\frac{q^2}{2(1-q)},\\
 \left|\frac{\mathbb E H(l)e^{H(h)}}{Z(h)}
                         -\mathbb E H(l) H(h)\right|
     &\le\frac{8Aq}{1-q}\chi_{WU}.                                   \tag{3}
 \end{aligned}
$$
这些结论适用于原始场强。例如若 $U$ 已按方差一归一化且 $D_U\to0$，每个固定倍数的整个源盒最终都满足无零点和一致高斯逼近。第二式的相对尺度取正包络的二点，允许复线性组合发生相消。对正同轴源另有[不损失指数常数的相对界](relative-probe.md)。对单个实读数及其复倍数，[三元矩阵束](cubic/pencil-cumulant.md)给出更小的常数和联合分布误差。本页重点在不同复向量方向的同时极化，以及额外一条观测腿的相对量级。

## 同一锥中的偏导

对实列 $u_i$ 和实向量列 $v_i$，置
$$
             B(u,v)=\sum_i(u_i X_i+\mathrm i\,v_i\cdot V_i).
$$
用 $\mathcal K$ 表示 $u_i\ge|v_i|$ 的乘积锥，写 $B\preceq C$ 表示两者之差 $C-B$ 属这个锥。给出下面两个事实，其中第一个是证明的关键，
$$
 \begin{aligned}
 &(-1)^{k-1}\operatorname{cum}(C,\underbrace{B,\ldots,B}_{2k-1})
                   \ge0 \qquad (B,C\in\mathcal K,\ k\ge1),\\
 &0\le
 \frac{(-1)^{k-1}\operatorname{cum}(C,B,\ldots,B)}{(2k-1)!}
   \le \mathbb E(CB)
          \left(\frac{-\operatorname{cum}_4(B)}{12}\right)^{(k-1)/2}.
 \end{aligned}                                                       \tag{4}
$$
第二行仍有 $2k-1$ 个 $B$。$k=1$ 的零次幂取一。这些累积量按双线性运算，符号结论也包括它们为实数。

先取 $B,C$ 都在锥内部。由[稳定多项式逼近](../continuity/cone-source.md#实铁磁图)，
$\mathbb E\exp(tB+yC)$ 是关于 $t,y$ 的实多项式 $P_m(t,y)$ 在紧集上一致的极限，且
$$
       P_m(t,y)\ne0\qquad(\operatorname{Re}t>0,\ \operatorname{Re}y>0).
$$
具体地，在该文的 $Z(-\mathrm i x_0,x')$ 逼近中取
$(x_0,x')=\mathrm i[t(u,v)+y(\tilde u,\tilde v)]$。逼近中总次数为偶数，故替换后系数仍实，$P_m(-t,-y)=P_m(t,y)$。偶性由球面单点多项式和二阶波算子保留。常数项趋于一，可略去前几项后归一化为一。

固定其中一个逼近，省略下标。令
$$
                     F(t)=P(t,0),\qquad
             L(t)=\frac{\partial_y P(t,0)}{F(t)}.
$$
$F$ 无右半平面零点，因可令 $y\downarrow0$ 用 Hurwitz 定理；它是偶多项式，故全部零点在虚轴，零不在其中。于是
$$
                F(t)=\prod_j(1+t^2/\lambda_j),
                      \qquad\lambda_j>0 .
$$
按重数计。$L$ 为实系数奇有理函数，在右半平面的实部非负。事实上对这样的 $t$，作为 $y$ 的多项式的根均在闭左半平面，取 $y=0$ 的对数导数即可。

因此有
$$
                  L(t)=c t+\sum_j c_j \frac{t}{t^2+\lambda_j},
                         \qquad c,c_j\ge0.                            \tag{5}
$$
为核对，在虚轴极点附近从右侧取所有方向逼近，首个 Laurent 项的实部不能在长度为 $\pi$ 的角区间里取负，所以至多一阶且留数实非负。共轭极点合并给出所列的分式。相同方向论证在无穷远给多项式部分次数至多一且斜率非负，奇性去掉常数。重根时合并同参的项即可。

$t^{2k-1}$ 系数的交错符号由 (5) 立得。对于 $k\ge2$，该系数的绝对值至多为 $L'(0)$ 乘
$(\sum_j\lambda_j^{-2})^{(k-1)/2}$。因为
$$
         \sum_j \lambda_j^{-2}=-2[t^4]\log F(t),
$$
逐阶取逼近极限即得 (4)。常数多项式给空和，结论一样。再从内部逼近得到闭锥版本，包括各点外场取零的情形。

## 从锥到全部向量

(4) 第一式的 $k=1$ 表示二点在两锥方向上非负，因此若 $0\preceq B\preceq X_U,\ 0\preceq C\preceq X_W$，则 $\mathbb E CB\le\chi_{WU}$。在 $k=2$ 时，沿锥线段积分给出
$$
         0\le-\operatorname{cum}_4(B)/12\le D_U/4.
$$
同时，当 $k\ge2$ 时，从 $F$ 的根乘积有
$$
    \frac{|\operatorname{cum}_{2k}(B)|}{(2k)!}
      =\lim_m\frac1k\sum_j\lambda_j^{-k}
                 \le\frac1k(-\operatorname{cum}_4(B)/12)^{k/2},
                                                                    \tag{6}
$$
其中根参数属于第 $m$ 个逼近。用的是非负数列的 $\ell^k$ 范数不超过 $\ell^2$ 范数，和逼近多项式的次数无关。

一个任意 $\|h_i\|\le U_i$ 的复向量源可写成至多八个锥方向的线性组合，系数绝对值为一，各方向均在 $[0,X_U]$ 内。把实部、虚部分开，对每份的第一坐标 $a$ 写
$$
           X_a=B((U+a)/2,0)-B((U-a)/2,0),
$$
对每份的其余向量 $b$ 写
$$
      \sum_i b_i\cdot V_i
         =\frac{B(U/2,b/2)-B(U/2,-b/2)}{\mathrm i}.
$$
这一步的项数不依赖分量数。

对称 $m$ 线性式可以从对角值恢复，
$$
 R(v_1,\ldots,v_m)=\frac1{m!}
          \sum_{I\subset\{1,\ldots,m\}}(-1)^{m-|I|}
            R\left(\sum_{i\in I}v_i,\ldots,\sum_{i\in I}v_i\right).
$$
各条腿用上述分解。每个子集和不超过锥序下的 $m X_U$。若 $m=2k$，用 (6) 于对角值。若 $m=2k-1$，先将观测方向单独分解成至多八项，保持其余 $m$ 腿作极化，再用 (4) 第二式。两个情形对 $m$ 条腿所付的总因子均至多
$$
                 8^m\,2^m\,m^m/m!\le(16e)^m.
$$
这分别给出 (1)、(2)。

对数在原点附近按累积量展开，奇数阶由全局反号对称性消失。由 (1)，沿 $t h$ 的展开在 $|t|^2 q<1$ 绝对收敛，取指数后与整个矩母函数相等，故这个圆盘内无零点。代入 $t=1$，从 $k=2$ 起的和至多为 $\sum q^k/k\le q^2/(2(1-q))$。一阶源导数同样用 (2) 求和得到 (3)。由 $q<1$ 的严格裕度，可以在整盒的一个稍大邻域上一致使用同一原点展开分支。

## 整个场的一个推论

设一列有限图或其固定有限区域的零场弱极限上，实向量线性读数 $Y_j$ 的源逐点由 $U$ 控制，$D_U\to0$，并且这些读数的协方差矩阵趋于一个有限极限。则任意固定个 $Y_j$ 联合趋于该协方差的高斯律，且所有固定阶混合矩及复矩母函数在紧集上一致收敛。事实上对固定复系数的线性组合只需将 $U$ 乘系数绝对值之和，(3) 直接给出结论，矩收敛也可由 Cauchy 积分得到。

因此如果一个格点场极限有一族可包络全部紧支测试的非负窗口，且这些窗口的同轴四阶亏损全趋零，那么其整个向量场是高斯场，包含重合位置的贡献。此处只用有限图上的高阶控制，不先删去接触项。和[从单个非零测试推出高斯性](rigidity.md)相比，若只知道一个局部窗口的亏损为零，仍需将此消失性传播到全空间；在有非接触解析性和相应场论假设时可用该文的方法。
