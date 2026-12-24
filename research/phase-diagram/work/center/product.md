# 同一强平面中的两点二次谐波

**研究推导，待复核。** 取有限球面图，两根轴 $X,W$ 共用铁磁强度，外场在该平面内为 $h_i X_i$，$h_i\ge0$。其余方向允许实场、单点凹二次势和受该平面支配的耦合，详见[方向荷逼近 (2)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)。记 $m_i=\langle X_i\rangle$，$K_{ij}=\langle W_iW_j\rangle$。则
$$
    \boxed{\qquad
         \langle X_i W_i X_j W_j\rangle
               \le m_i m_j K_{ij}+K_{ij}^2 .
    \qquad}                                                        \tag{1}
$$
允许 $i=j$。以下对同号和异号两种混合阶乘矩分别估计。

## 二元行列式

置 $z_i=X_i+\mathrm i W_i$。对 $\sigma=\pm1$ 依次考虑
$$
  F_\sigma(x,y)=\left\langle e^{x z_i+y z_j^\sigma}\right\rangle,
       \qquad z_j^+=z_j,\qquad z_j^-=\bar z_j.
$$
由[同一逼近的平衡性](../../../ising-to-o-n/work/continuity/cone-source.md#平面荷的逼近系数)，可取 $F_\sigma$ 的实系数、非负系数多项式逼近，常数项一，使在 $y$ 上代入 $\sigma y$ 后为实稳定多项式。具体地，正荷变量的虚部为正、负荷变量的虚部为负时，分别乘 $-\mathrm i,\mathrm i$ 不改多项式值，所有荷实部均为正。其它实背景用特化。这里是对原来的实非负荷加上 $x,y$。所有固定阶导数在紧集上收敛。

对每个逼近，按[二元实稳定的行列式表示](../../../ising-to-o-n/work/walsh/finite/pencil.md#对称行列式与收缩)，先将代入 $\sigma y$ 的多项式写成
$\det(C+xA+yB)/\det C$，其中 $A,B$ 半正定实对称，$C$ 可逆实对称。将 $y$ 换回 $\sigma y$，由 $\det(I+AB)=\det(I+BA)$ 得到原逼近的表示
$$
    \det\begin{pmatrix} I+xR & xT\\ \sigma y T^{\mathsf T}& I+yS\end{pmatrix},
 \qquad
 \begin{aligned}
  R&=A^{1/2}C^{-1}A^{1/2},\\
  S&=\sigma B^{1/2}C^{-1} B^{1/2},\\
  T&=A^{1/2}C^{-1}B^{1/2}.
 \end{aligned}
$$
$R,S$ 都是半正定的，因为两份一元多项式 $\det(I+xR),\det(I+yS)$ 的系数非负且常数项严格正，不可能有正实根。

## 读取四阶项

暂记该多项式为 $P$。在零处有 $P_x=\operatorname{tr}R$，$P_y=\operatorname{tr}S$，$-\sigma(\log P)_{xy}=\|T\|_{\rm HS}^2$。对 $R,S$ 分别作正交对角化，在每个取两行左、两行右的主子式里保留零、二、四个跨块元，得到
$$
  \frac{P_{xxyy}-P_{xx}P_{yy}}4
      =-\sigma\operatorname{tr}\big[
             (\operatorname{tr}(R)I-R)T(\operatorname{tr}(S)I-S)T^{\mathsf T}
                            \big]+\|\wedge^2 T\|_{\rm HS}^2 .
$$
迹在零与 $P_x P_y\|T\|_{\rm HS}^2$ 之间。末项是全部二阶子式的平方和，至多 $\|T\|_{\rm HS}^4/2$。

两种符号下 $\|T\|_{\rm HS}^2$ 分别趋于
$$
       D=m_i m_j-\langle X_iX_j\rangle+K_{ij},\qquad
       U=\langle X_iX_j\rangle+K_{ij}-m_i m_j .
$$
二者均非负且 $D+U=2K_{ij}$。用负号的四阶上界减去正号的四阶下界，两份 $P_{xx}P_{yy}$ 的极限相同。左边的四阶矩差为 $8\langle X_iW_i X_jW_j\rangle$，由共同反号 $W\mapsto-W$ 即得。因此
$$
       8\langle X_iW_i X_jW_j\rangle
           \le 4m_i m_j(D+U)+2U^2 .
$$
这就给出 (1)。

## 易平面下不受场的读数

在[酉伸缩的后验估计](dilate.md#后验均值)的原均匀模型，单点项为 $hX+s(X^2+W^2)$，$h,s\ge0$，$Y$ 在平面外。此时还可把 (1) 左端的两处 $W$ 换成 $Y$。事实上给定全部绝对值后 $X,Y,W$ 的符号条件相互独立，所有场非负，故左端在替换前后都非负。再只固定 $X$ 的绝对值、其余轴及 $Y,W$ 平面半径。给定这些量，$X$ 符号仍有非负二点，而 $W,Y$ 方向为零场圆周并有 $s W^2$ 项。共同反号及非负 Fourier 展开给 $\langle W_i W_j-Y_i Y_j\rangle\ge0$，因为读数是半径乘积乘和角余弦。故
$$
           0\le\mu(X_iY_i X_jY_j)\le M^2 K_{ij}+K_{ij}^2 .
$$

## 后验的交叉项

用[酉伸缩](dilate.md#后验均值)的密度 $p$ 抽样 $Y$，记 $\widehat F_i=\mu(X_iY_i\mid S,U_S)$，$V$ 为偶立方环面体积。对任意 $0<r\le1$ 有
$$
       \boxed{\qquad
        \mathbb E|\widehat F_i|^2
          \le C\left[p/r^2+M^2 r+r^2\right]+o_V(1).
       \qquad}                                                       \tag{2}
$$
这里 $h,r$ 在各自的正紧区间内时余项一致趋零。

取以 $i$ 为角、边长 $\lceil1/r\rceil$ 的立方块 $B$，体积足够大。由[梯度的熵估计](dilate.md#后验均值)及逐坐标格路上的 Cauchy，$\widehat F_i$ 与其块平均之差的二次矩至多 $C p/r^2$。块平均本身用条件 Jensen 与上一节上界，至多支付
$$
                 |B|^{-2}\sum_{j,k\in B}(M^2 K_{jk}+K_{jk}^2).
$$
记 $K(x)=K_{0x}$，离散 Fourier 变换在非零频率满足 $0\le\widehat K(k)\le C/|k|^2$，由[线性读数](dilate.md#结论)。在零点则有 $\widehat K(0)=M/h$。因此块平均第一项至多 $C M^2(r+M/(hV))$，低频用壳求和，高频用谱上界乘块平均权的平方和。对第二项把 $K$ 分成 $|k|\le r$ 的部分及其余部分。前一部分逐点模至多 $C(r+M/(hV))$；后一部分的全空间模平方和至多 $C/r$，由 Parseval 及高频谱平方和。对每个 $j$ 取 $k\in B$ 的平均时，后一个全空间界只需乘 $1/|B|$。故第二项至多 $C(r^2+1/(hV)^2)$，证得 (2)。
