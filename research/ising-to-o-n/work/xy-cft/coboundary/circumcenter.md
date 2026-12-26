# 三点留在单位球面，只移动第四点

**条件定理，研究推导待复核。** 取三维互异四点上欧氏不变的实解析函数 $F$，其标号对称群在四个标号上传递。例子是 $\beta_\chi$ 三维最近邻自由 XY 的一份[聚点或聚点混合](../average.md#核的共同控制)上的普通实分量表 $1221$，或平衡复荷表。写
$$
              F_i(s,\omega)=
       F(\omega_1,\ldots,e^s\omega_i,\ldots,\omega_4)
                 \quad(\omega_j\in\mathbb S^2\ \text{互异}).
$$
只在任意小开片或正测度集上要求
$$
                         \boxed{\quad
                  F_1(s,\omega)=e^{-q s}F_1(-s,\omega).
                         \quad}                                     \tag{1}
$$
那么 $F$ 在全部尺度、位置上有每腿维数 $q/2$ 的共形律。反向显然。特别不先要求伸缩律。这个判据比[一扇径向窗](sphere.md)少了球面以外三枚磁腿的全部径向变化。单场版本还可免去候选指数，见文末。

## 球面值给出局部共形模板

互异方向的有序构形域连通，故 (1) 已在全部实 $s$ 和全部互异方向成立。标号对称性给出任一 $i$ 的式子。先在非共面四点的六个对数边长 $l_{ij}=\log|x_i-x_j|$ 上工作。它们是模欧氏运动的实解析坐标，因固定一个顶点后其余三个位置向量的 Gram 矩阵正定且由各边平方线性给出。记
$$
          D_i=\sum_{j\ne i}\partial_{l_{ij}},\qquad
          \Delta=q/2,\qquad
          V_v\omega_i=v-(v\cdot\omega_i)\omega_i .
$$
$V_v$ 同时作用于全部球面方向。$s=0$ 时，单动一腿使其三条边的对数导数均为 $1/2$；故微分 (1) 得
$$
                    (D_i+q)F=0\qquad(1\le i\le4)                    \tag{2}
$$
在外接球半径为一的构形上。沿 $V_v$ 则有
$$
       V_v l_{ij}=-\tfrac12 v\cdot(\omega_i+\omega_j),\qquad
               V_v F=\Delta\sum_i(v\cdot\omega_i) F .                \tag{3}
$$

置
$$
        L_1=l_{12}+l_{34},\quad L_2=l_{13}+l_{24},\quad
        L_3=l_{14}+l_{23},\qquad
                B=(L_2-L_1,L_3-L_1).
$$
四个 $D_i$ 独立，张成 $dB$ 的核。外接球半径一是正则超曲面，共同伸缩方向横截它且在此核内。因此 $B$ 限到面上仍有秩二，面内核维数三。由 (3)，$V_v$ 在边长上的像位于此核内，且因非共面而关于 $v$ 单射。所以由 (2)，$e^{qL_1}F$ 在面上局部只依赖 $B$。在一个小片选实解析函数 $b$，以
$$
                         F_*=e^{-q L_1}b(B)
$$
延至附近的所有四点。它本身满足 (1)，因为 $s,-s$ 两张表的三条活动边之比均为 $e^s$，其余三边不变。现要证明 $F-F_*$ 不能只在外接球半径一时消失。

## 外接球半径的二次项

记 $R$ 为外接球半径，$r=R^2-1$。在单位球面的非共面表，写四个重心坐标为
$$
       \lambda_i+u_i\cdot x,\qquad
        \lambda_i+u_i\cdot\omega_j=\mathbf1_{i=j}.
$$
于是
$$
  \sum_i\lambda_i=1,\quad \sum_i\lambda_i\omega_i=0,\quad
                 \sum_i \omega_i u_i^t=I .
$$
先在四个 $\lambda_i$ 都非零的小片取表。只把 $\omega_i$ 变成 $e^s\omega_i$ 后，新球心为 $t u_i$，由等距解出
$$
          t=\frac{\sinh s}{1-\lambda_i+\lambda_i e^{-s}}
                           =s+\lambda_i s^2+O(s^3).
$$
从另外三个顶点中取任意一个计算半径，得
$$
       r=2\lambda_i t+|u_i|^2 t^2
        =2\lambda_i s+(2\lambda_i^2+|u_i|^2)s^2+O(s^3).             \tag{4}
$$

若 $F-F_*$ 不恒零，缩小开片，使其写成 $r^m A$，$m\ge1$，$A$ 实解析且在面上不为零。这里先取沿正则法向展开的第一个不恒零系数，再取系数非零的片。由 (1)，$e^{\Delta s}r^m A$ 关于 $s$ 为偶。故 $m$ 偶，且 $m+1$ 次系数为零。按 (4)，
$$
          \tfrac12 D_i\log|A|
                    =-\Delta-m\left(\lambda_i+
                                  \frac{|u_i|^2}{2\lambda_i}\right).
$$
用 (3) 的边长变化，令 $L_i'=|u_i|^2/\lambda_i$、$S=\sum_i L_i'\omega_i$，得到面上方程
$$
       V_v\log|A|=\Delta\sum_i v\cdot\omega_i+\tfrac m2 v\cdot S .    \tag{5}
$$

## 两个球面方向的交换子

$[V_v,V_w]$ 是共同转动，故湮灭 $\log|A|$。式 (5) 第一项再微分后关于 $v,w$ 对称。对重心坐标的定义式求导，
$$
         V_v\lambda_i=(v\cdot\omega_i)\lambda_i-u_i\cdot v,
        \qquad V_v u_i=(v\cdot\omega_i)u_i-\lambda_i v .
$$
所以
$$
      V_v S=\sum_i L_i' v+
                    \sum_i \left(\frac{|u_i|^2}{\lambda_i^2}-2\right)
                                              \omega_i(u_i\cdot v).
$$
由 (5) 必有 $w\cdot V_v S=v\cdot V_w S$。利用 $\sum\omega_i u_i^t=I$ 消去常数项，便要求
$$
             \sum_i\frac{|u_i|^2}{\lambda_i^2}\omega_i\wedge u_i=0.
                                                                    \tag{6}
$$
但可从一开始就在 (6) 不成立的开片工作。取前三个点为坐标单位向量，第四点为 $-a$，$a$ 是各分量严格正且不全相等的单位向量。记 $\mathbf1=(1,1,1)^t$，则
$$
    \lambda_4=(1+\sum_{i=1}^3 a_i)^{-1},\quad
    \lambda_i=a_i\lambda_4,\quad
         u_4=-\lambda_4\mathbf1,\quad u_i=e_i-\lambda_i\mathbf1
                                               \quad(i\le3).
$$
式 (6) 的左端为
$-\sum_{i=1}^3\lambda_i^{-1} e_i\wedge\mathbf1$，严格非零。故这个开片上不存在这样的 $m$，$F=F_*$ 在六维开片成立。

模板的伸缩和特殊共形微分式因而在开片成立。由实解析性延至全体互异四点，再按[从微分式到反演](../../ising-ii/mesh.md#第三步从一条-ward-缺损到全部相似变换和反演)即得结论。没有把一个球面上的解析等式直接延到全维空间。

## 一份场只要比值与方向无关

设 $P$ 为分离二点非零的单一聚点，$F$ 取普通 $1221$。可将 (1) 换成以下不含 $q$ 的条件，同样只需正测度集，
$$
         F_1(s,\omega)F_1(-s,\eta)
             =F_1(-s,\omega)F_1(s,\eta).                            \tag{7}
$$
解析性给全部参数。记 $k(r)$ 为该份场的单实分量二点。令 $\eta_3$ 趋于 $\eta_2$，与另外两腿保持正距。两边除以 $k(|\eta_2-\eta_3|)$，该分母由非零的[正 Yukawa 叠加](../../non-gaussianity/spectrum/rank.md)至少按距离倒数发散。由[两条跨边](../../os/cluster.md#结论)，余下
$$
                  F_1(s,\omega) k(t)=F_1(-s,\omega) k(e^s t),
                       \qquad t=|e^{-s}\eta_1-\eta_4|.
$$
每个 $s$ 都可选两侧严格正的 $\omega$，只须同样令一对第二色靠近。$t$ 遍历一个开区间，故由二点解析性，$k(e^s t)/k(t)$ 在所有正 $t$ 上为常数。连续乘法方程给 $k(t)=k(1)t^{-q}$，$1\le q<3$。这正给出 (1)。若用严格非高斯复返场，已有无接触及 $1<q<2$，配合[自旋二系数严格正](../mirror/scalar.md)即可传至全阶及格点应力。

## 两格距的四点读数

写 $G_R(t)=\langle s_0^1 s_{[Rt e_1]}^1\rangle$。在格距 $1/R$ 上只读
$$
 U_R(s,\omega)=
       \frac{\langle s^1_{[Re^s\omega_1]}s^2_{[R\omega_2]}
                      s^2_{[R\omega_3]}s^1_{[R\omega_4]}\rangle}
                            {G_R(e^{s/2})G_R(1)} .
$$
在角向任一互离小开片及 $s$ 关于零对称的小区间上均匀取样。若
$$
      \lim_{\delta\downarrow0}\liminf_{R,S\to\infty}
           \Pr\{U_R(s,\omega)+\delta\ge U_S(-s,\omega)\}
                                                        >\tfrac12,   \tag{8}
$$
则体窗单位的全格距二点至四点收敛，均有共同的无接触共形律，$1/2<\Delta<3/4$。

确实按[一条二点作分母](bare.md#非零分离核之间的比较)，对任意两份可见聚点，互换格距及 $s$ 符号先给正测度的等号。各自与自己比较即给 (7)，故二点纯幂、四点共形。两份比较再用 $s=0$、第二色一对相碰，迫使两份的指数相同。于是其以 $k(1)$ 作单位的普通四点在所有 $s,\omega$ 都相同。这些位置表在六边长中含开片，因为 (4) 在一般片上横截外接球半径一的超曲面。故此单位的完整分离四点相同。最后用[共同二点指数排除不可见点](bare.md#从一个无接触聚点排除所有不可见聚点)，再用配对上盖及内部旋转完成。
