# 用一份随机方阵读出任意中性荷

**研究推导，待复核。** [四分量的行列式](../center/determinant.md)在二部图上逐样本消去场角的一阶变化。这里改用两个方向独立的矩阵元和一份辅助矩阵，可在一般图上处理所有 $N\ge2$ 的任意中性荷。所得二点读数是平面内积。横向二点还要另作分解。

## 角配分和随机矩阵

取有限无自环铁磁图，沿第一轴有场 $h_i>0$。给定前两轴以外的投影，写 $X_i+\mathrm iY_i=r_i z_i$，$|z_i|=1$。几乎必有 $r_i>0$。记
$$
    c_{ij}=\beta_{ij}r_i r_j/2,\qquad u_i=h_i r_i/2,
$$
未连边者置 $c_{ij}=0$。以下 $Z,\langle\cdot\rangle$ 只计给定投影后的角积分，先验为各圆均匀概率，指数为
$$
      \sum_{i,j} c_{ij}z_i\bar z_j+\sum_i u_i(z_i+\bar z_i).
$$
普通边的和计两个方向。最后可按原投影的真实边缘平均。

每点放 $d_i\ge0$ 个有编号的槽，槽集记 $S$，总数 $n=\sum_i d_i$。约定 $i(a)$ 是槽 $a$ 所在点，$u_a=u_{i(a)}$，$U=\operatorname{diag}(u_a)$。取 $S$ 上的两个独立方阵。

* $A$ 的各元独立、中心，$\mathbb E_0 |A_{ab}|^2=c_{i(a)i(b)}$，两个方向也独立。可取圆对称复高斯或定模长随机相位。
* $W=P\operatorname{diag}(s_1,\ldots,s_n)Q$，其中 $P,Q$ 独立且服从酉群 Haar 概率。各 $s_l>0$ 按
  $$
       \prod_{l=1}^n(1+t s_l^2)=\sum_{k=0}^n\binom nk^2 t^k
  $$
    选取。

为说明 $s_l$ 存在，取 $P_n(x)=(2^n n!)^{-1}(d/dx)^n(x^2-1)^n$。反复用 Rolle 定理，得到 $n$ 个根都在 $(-1,1)$。按两因子分配导数就有
$$
     (1-t)^n P_n((1+t)/(1-t))=\sum_{k=0}^n\binom nk^2t^k .
$$
因而右式各根严格负。每对等势子集 $I,J\subset S$ 都有
$$
       \mathbb E_0 |\det W_{I,J}|^2=1 .
$$
事实上同阶子式由行列置换对称给出相同均值，而它们的模方和是 $\det(I+t WW^*)$ 对应的系数。不同子式的内积为零，因为可对一行或一列独立转相位。用实正交群和随机符号也有同样结论。

置
$$
                  M=A+U^{1/2} W U^{1/2}.
$$
对固定 $A$，在 $W$ 上再乘一个公共均匀相位，其分布不变，而 $\det M$ 关于该相位的最高项不为零，故几乎必可逆。空矩阵行列式为一。对任意 $d$ 以 $\mathbb E_0$ 记上述基准期望，有
$$
 \boxed{\qquad Z=\sum_{d\ge0}\frac{\mathbb E_0|\det M|^2}{\prod_i (d_i!)^2}.\qquad}        \tag{1}
$$
用 $\mathbb E$ 表示按 (1) 右侧重权、除以 $Z$ 后的联合期望。

## 中性荷与互补子式

取两张非负整数表 $p,q$，$\sum_i p_i=\sum_i q_i=k$，同一点允许两者都正。在点 $i$，把 $p_i$ 根有标号的正腿单射到该点的行槽，把 $q_i$ 根有标号的负腿独立单射到列槽。各自所占集合为 $R,C$。求和记作 $\sum_{R,C}^{p,q}$，同一集合的不同标号均须保留。则
$$
 \boxed{\quad
  \Big\langle\prod_i z_i^{p_i-q_i}\Big\rangle
      =\mathbb E\sum_{R,C}^{p,q}|\det (M^{-1})_{C,R}|^2 .
 \quad}                                                            \tag{2}
$$
特别地，对任意点 $i,j$，包括 $i=j$，
$$
        \langle z_i\bar z_j\rangle
       =\mathbb E\sum_{a:i(a)=i,\ b:i(b)=j}|(M^{-1})_{b,a}|^2.
$$

同时证明 (1)–(2)。先看删掉 $R$ 行和 $C$ 列后剩余矩阵的行列式模方。把行列式按取自 $A$ 的部分双射展开。两份展开中所取的有向矩阵元必须逐个相同，否则中心独立性使期望为零。剩余槽在 $W$ 中贡献一个子式的模方，均值一，另有每个剩余行或列各自的 $u$。留下的每份部分双射按所用普通箭头付相应的 $c$。

设普通箭头数为 $n_{ij}$，未配行、列数为 $k_i^+,k_i^-$。槽约束是
$$
       \sum_j n_{ij}+k_i^++p_i=\sum_j n_{ji}+k_i^-+q_i=d_i .
$$
计入腿的有序分配，部分双射共有
$$
        \frac{\prod_i(d_i!)^2}
        {\prod_{i,j} n_{ij}!\prod_i k_i^+! k_i^-!}
$$
种。逐点把行槽、列槽各自分组，然后按点对把对应的普通槽一一配对，即得此数。除去槽阶乘平方，恰是插入荷后角积分的指数展开。取零插入即 (1)。一般情形用互补子式恒等式
$$
      |\det M_{S\setminus R,S\setminus C}|^2
              =|\det M|^2 |\det(M^{-1})_{C,R}|^2
$$
得到 (2)。展开已经变成非负级数，且由有限图的指数级数控制。

## 任意两窗的全部同阶矩

取非负表 $f,g$ 对应的槽对角阵 $F,G$，置 $T=G^{1/2}M^{-1}F^{1/2}$。则
$$
   \mathbb E\det(I+t TT^*)
     =\sum_{k\ge0}\frac{t^k}{(k!)^2}
        \left\langle\Big(\sum_i f_i z_i\Big)^k
                 \Big(\sum_j g_j\bar z_j\Big)^k\right\rangle .    \tag{3}
$$
按 Cauchy–Binet 左边的 $k$ 次项为全部 $k$ 阶子式模方和。右边按出现次数分组，两个多项式系数与 (2) 中每幅行列集合的标号数恰好抵消。两边在全部复 $t$ 上绝对收敛，因为系数非负且至多 $(\|f\|_1\|g\|_1)^k/(k!)^2$。例如 $f=g=\delta_i$ 时右边恒为 $\sum t^k/(k!)^2$，不依赖场和耦合。

## 先积分辅助矩阵

可在同一图上直接取两份槽 $L,R$ 作为行、列，写
$$
       \mathcal N=\begin{pmatrix}U&A\\-A^*&U\end{pmatrix},\quad
       D=\det\mathcal N,\quad
       B=\mathcal N^{-1}=\begin{pmatrix}X&-T\\T^*&Y\end{pmatrix}.
$$
这里 $T$ 仅指逆矩阵的非对角块，$X,Y$ 为正定 Hermite 矩阵。由不同 $W$ 子式的正交性和按对角元展开，
$$
  \mathbb E_W|\det M|^2
       =\sum_{I,J:\ |I|=|J|}|\det A_{I,J}|^2
              \prod_{a\notin I}u_a\prod_{b\notin J}u_b=D .
$$
记按 $D/\prod_i(d_i!)^2$ 归一化的 $d,A$ 期望为 $\mathbb E_D$。上式在删去相同行列所对应的两份槽后仍成立。更一般地，对于任意 $p,q$，**不要求两侧总数相同**，有
$$
  \boxed{\quad
    \Big\langle\prod_i z_i^{p_i-q_i}\Big\rangle
       =\mathbb E_D\sum_{R_+,R_-}^{p,q}\det B_{R_+\cup R_-,R_+\cup R_-}.
  \quad}                                                           \tag{4}
$$
此处 $R_+\subset L,R_-\subset R$ 各在对应的槽副本中选。删除这些槽得到的主子式仍按普通部分双射展开，因为非对角块允许为矩形，选出的普通两侧子集必须等势。再取 $A$ 的期望，重复 (2) 的计数，并用主子式互补恒等式即可。特别地
$$
 \begin{aligned}
       \langle z_i\rangle
          &=\mathbb E_D\sum_{a\in L:i(a)=i} X_{aa},\\
       \langle z_i\bar z_j\rangle
          &=\mathbb E_D\sum_{a\in L:i(a)=i,\ b\in R:i(b)=j}
                                      (X_{aa}Y_{bb}+|T_{ab}|^2).
 \end{aligned}
$$
(1)–(4) 的未归一化删槽形式在零场也成立。若场降到零，应保留奇异样本的互补子式贡献，不能直接以零场的可逆部分承载全部插入。

## 场角的两项响应

沿用[两槽删除](minor.md)的代数，令 $\mathcal U=\operatorname{diag}(U,U)$，$\sigma$ 为左正右负，$\lambda_a=\lambda_{i(a)}$，并置
$$
      R_0=\mathcal U^{1/2} B\mathcal U^{1/2},\qquad
      \Pi=\tfrac12[I+\operatorname{diag}(\sigma)(2R_0-I)] .
$$
逐样本有 $\Pi^*=\Pi^2=\Pi$。将左、右对角参数分别换为 $u_a e^{t\lambda_a},u_a e^{-t\lambda_a}$。对数行列式的一阶和二阶导数依次为
$$
        J=\sum_{a\in L\cup R}\sigma_a\lambda_a u_a B_{aa},
        \qquad \tfrac12\sum_{a,b\in L\cup R}|\Pi_{ab}|^2(\lambda_a-\lambda_b)^2 .
$$
这里二阶公式由 $\partial_{u_b}B_{aa}=-B_{ab}B_{ba}$ 和 $B\mathcal U B^*=(B+B^*)/2$ 直接得到，各槽导数在合并同点参数前计算。角积分的一阶为零，由整体旋转 $\sum_j h_j\langle Y_iY_j\rangle=\langle X_i\rangle$。比较对数配分二阶导数，得
$$
 \boxed{\quad
     \tfrac12\sum_{i,j} h_i h_j\langle Y_iY_j\rangle(\lambda_i-\lambda_j)^2
         =\mathbb E_D J^2
          +\tfrac12\mathbb E_D\sum_{a,b}|\Pi_{ab}|^2(\lambda_a-\lambda_b)^2 .
 \quad}                                                            \tag{5}
$$
该式没有预设底图二部性。有限参数下可逐项微分，因为非负部分双射展开可在略大的场上控制任意固定次数场导数。这里保留了 $J$ 的外层方差，单独估计交换子只能控制右边的第二项。
