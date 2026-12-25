# 固定边重数的关联矩阵与正交补

研究推导，待复核。[各阶两份行列式](frame.md)及[任一点的降阶](compress.md)都有只用有限张矩阵的直接形式，且对每一组固定边重数分别成立。这里完全省去高斯大幂极限，并把升阶所用的全部随机性写成一张零场矩阵外加标准高斯行。

仍取
$$
   (N,\mathbb F,\delta)=(3,\mathbb H,4),(4,\mathbb C,2),(6,\mathbb R,1),
       \qquad \alpha=N/2=1+2/\delta .
$$
令 $H$ 为有限无自环多重图，边有编号，$t$ 条边。各点自旋独立均匀的期望记为 $\mathbb E_0$，令
$$
 W_H=\prod_{e=ij\in H}(1+s_i\cdot s_j),\qquad
 Z_H=\mathbb E_0 W_H,\qquad
 \mu_H=W_H\,d\mathbb P_0/Z_H,\qquad z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2 .
$$
以下允许图中有孤点、平行边。普通铁磁指数可按 $1+s_i\cdot s_j$ 作非负展开。

## 每条边给一列

给点 $i$ 放 $d_i\ge0$ 行，给每条边放一列，定义 $\mathbb F$ 矩阵 $X$。若某行所在点是该列边的端点，此处放一个独立标准高斯，$\delta$ 个实坐标各有方差 $1/\delta$。其余矩阵元为零。以 $D_p$ 表示在点 $i$ 的全部行上取 $p_i$ 的对角阵。记
$$
   H_X(p)= [\prod_{e\in H} a_e]\det(D_p+X\operatorname{diag}(a)X^*).
$$
则每阶 $r\ge0$ 有
$$
 \boxed{\quad
 \mathbb E_0\!\left[ W_H
              \frac{z(p)^r\bar z(q)^r}{(r!)^2}\right]
    =2^{-t-r}\!
         \sum_{\sum_i d_i=t+r}
          \frac{\mathbb E_X H_X(p)H_X(q)}
                     {\prod_i d_i!(\alpha)_{d_i}} .
       \quad}                                                       \tag{1}
$$
特别地 $r=0$ 时，$H_X=\det(X^*X)$。取 (1) 的 $p=q=\mathbf1$ 作归一，并按[核上压缩](frame.md#完全正协方差的多项式)选矩阵 $M_i$，得到 $\mu_H$ 也满足所引的同号荷结论。若图与数域取定后再添更多自旋轴，固定这些轴后每条边权变成 $c_{ij}+b_i b_j s'_i\cdot s'_j$。其中 $b_i$ 为保留半径，$c_{ij}=1+s_i^{\rm 余}\cdot s_j^{\rm 余}\ge b_i b_j$，故仍可用常数和保留球面上的 $1+s'_i\cdot s'_j$ 作非负展开。

### 证明

给各边独立标准 $N$ 维实高斯 $g_e$。对形式变量 $a_e\ge0$，在期望里把各点的向量场增加 $Y_i=\sum_{e\ni i}\sqrt{a_e}g_e$，则平均后正好乘上
$$
             \prod_{e=ij}\exp(a_e(1+s_i\cdot s_j)).
$$
另加确定性荷源场 $h_i$，满足 $h_i\cdot s_i=p_i z_i+q_i\bar z_i$。先逐点积分，用
$$
         \int \exp(u\cdot s)\,d\omega(s)
                  =\sum_{d\ge0}\frac{(|u|^2/4)^d}{d!(\alpha)_d},
$$
平方按双线性。接着对 $\prod_i(|Y_i+h_i|^2/2)^{d_i}$ 作高斯积分。此处的协方差是
$$
  A=\sum_{e=ij}a_e (e_i+e_j)(e_i+e_j)^{\mathsf T},
$$
按 $d_i$ 重复行列。正好得到[部分置换的高斯式](chain.md#共同平移和开链)，即[两份行列式 (2)](frame.md#完全正协方差的多项式)左侧。因该多项式关于两组源对称，可不计 $p,q$ 交换。

取 $\prod_e a_e$ 的系数时，所引行列式展开中各边用一次且只用一次。每列的方差按 $\sqrt{a_e}$ 缩放，两份行列式各给 $\sqrt{a_e}$；列的 $t!$ 种排列与外部阶乘相消。余下每组源的齐次次数是 $\sum d_i-t$。各点从 $4$ 换成 $2$ 的因子共 $2^{-t-r}$，得到 (1)。取系数只用有限个次数，各积分也可在零附近按绝对收敛的展开操作。

## 指定一点后的全部阶数

固定点 $o$。令 $\mathcal E$ 为有编号边集，$P$ 为 $\mathbb F^{\mathcal E}$ 上只保留接触 $o$ 的边的正交投影。用下述同一份随机环境产生所有 $r$。先按 (1) 的零阶右侧取 $d$ 与 $X$，即以
$$
                     \frac{\det(X^*X)^2}
                          {2^t Z_H\prod_i d_i!(\alpha)_{d_i}}
$$
乘各项的高斯律。记 $Y$ 为去掉点 $o$ 的全部行后剩下的矩阵。几乎处处 $X$ 可逆。令
$$
  K=\ker Y,\qquad L=(\operatorname{im}P)\cap K^\perp,\qquad
  T=\Pi_L\,Y^*(YY^*)^{-1},\qquad
                B_j=T E_j T^*\quad(j\ne o),
$$
$E_j$ 是其它行中属 $j$ 的投影，$\Pi_L$ 是正交投影。若没有其它行则这些矩阵均为零。取独立的 $r\times t$ 标准 $\mathbb F$ 高斯表 $G$，令
$$
           A_o=I_r,\qquad A_j=G B_j G^*,\qquad
           A(p)=\sum_i p_i A_i .
$$
有
$$
  \boxed{\quad
        \frac{\mu_H[z(p)^r\bar z_o^r]}
                       {\mu_H[|z_o|^{2r}]}
                 =\mathbb E\det A(p).
       \quad}                                                       \tag{2}
$$
这里 $\mu_H[|z_o|^{2r}]=r!/[2^r(\alpha)_r]$。更一般地，
$$
  \frac{\mu_H[z(p)^r\bar z(q)^r]}{\mu_H[|z_o|^{2r}]}
      -\mathbb E[\det A(p)\det A(q)]                                 \tag{3}
$$
是若干实多项式在 $p,q$ 两处取值的乘积的非负组合，且各多项式系数非负。因此在 $q=e_o$ 或 $p=e_o$ 时余项为零。这里表述为有限组合也可用紧集取凸包得到。一般不能直接把 (3) 当成零，例如无边图取 $p=q=e_j$、$j\ne o$。

### 指定点的行积分

在 (1) 的 $r$ 阶右侧给权乘 $H_X(e_o)^2/H_X(\mathbf1)^2$，即以 $\det M_o^2$ 加权。对 $H_X(e_o)\ne0$ 的项必有点 $o$ 的行数至少 $r$，记为 $d_o+r$；其它行数记为 $d_j$，于是 $\sum d_i=t$。仍记其它行为 $Y$，点 $o$ 的行为 $R$。此时 $Y$ 满行秩，$K$ 维数 $d_o$，$R|_K$ 满列秩，且
$$
                    H_X(e_o)=\det(YY^*)\det((R|_K)^*(R|_K)).
$$
确实选择 $t$ 个行时必须用尽所有其它行。只在 $K\oplus K^\perp$ 上作列基变换，选中子阵对角块的行列式模方给出上式，最后对 $R|_K$ 所选的 $d_o$ 行求和。也可直接对 $D_{e_o}+uXX^*$ 在 $Y$ 行作 Schur 补、取 $u^t$ 的系数。

令 $Q$ 为 $P$ 在 $K$ 上的压缩。$R|_K$ 各行独立，协方差为 $Q$。故条件于 $Y$ 的两次行列式权平均等于
$$
   \mathbb E_R H_X(e_o)^2
       =\det(YY^*)^2\det Q^2\prod_{l=1}^{d_o}(r+l)(r+l+\alpha-1).
$$
这里按标准高斯各列依次正交化，剩余维数为 $r+l$ 的长度四次方均值为 $(r+l)(r+l+2/\delta)$。除以 $(d_o+r)!(\alpha)_{d_o+r}$ 后，剩下与 $r=0$ 相同的环境权乘 $1/[r!(\alpha)_r]$。这个权还没有包含 $2^{-r}$。因此所有阶都可以使用零阶的 $d,Y$。

### 从核上读出 $A_i$

在非零权上取 $U$ 为点 $o$ 行空间中 $(\operatorname{im}(R|_K))^\perp$ 的标准正交基。$\ker X^*$ 的列基可写作
$$
              \begin{pmatrix}U\\ -(YY^*)^{-1}Y R^*U\end{pmatrix}.
$$
这里把点 $o$ 排在最前面，因为 $R^*U$ 落在 $K^\perp$，所以确实在核内。虽未归一，在行列式比中基的 Gram 因子相消。由[核上压缩 (3)](frame.md#完全正协方差的多项式)，$H_X(p)/H_X(e_o)$ 是将 $D_p$ 压到这些列后的行列式。

给定 $R|_K$，$R$ 限于 $L$ 的部分仍是标准高斯，且 $\operatorname{im}P$ 分解成 $PK$ 与 $L$ 的正交直和。$U^* R$ 在 $PK$ 上为零，在 $L$ 上同律于 $G\Pi_L$。代入即得 $\det A(p)$。两组源都保留便得到 (3) 的第二项。其余样本正是 $H_X(e_o)=0$ 的部分，这些样本给出 (3) 所述的非负组合，证明 (2)–(3)。

上述推导还说明，以 $\det M_o^2$ 加权并归一后，将矩阵表按 $M_o^{-1/2}$ 合同到点 $o$ 的矩阵为 $I_r$，再任选共同均匀酉基，即得到 $(A_i)$ 的联合律。压去一个标准高斯方向时，新表正是把 $G$ 换成少一行。这给出了[指定一点的降阶](compress.md#同一压缩关系)中压缩后的相容性。
