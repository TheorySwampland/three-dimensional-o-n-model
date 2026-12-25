# 两次读数的纠缠与行列估计

**研究推导，待复核。** 以下给出在两个方向切开同一低能交换式的平方迹时所用的算子引理。两次读数可以各为任意纠缠算子。辅助指标的长度不进入常数。

## 乘积引理

在有限维矩阵代数 $E$ 上设双线性型 $f$ 满足
$$
 \left|\sum_i f(R_i,C_i)\right|\le M,\qquad
 \sum_iR_iR_i^*\le1,\quad \sum_iC_i^*C_i\le1.                         \tag{1}
$$
任意有限长度均用同一个 $M$。在另一矩阵代数 $F$ 上设 $g$ 满足同样条件，常数为 $N$。按
$$
 (f\boxtimes g)(r\otimes s,c\otimes d)=f(r,c)g(s,d)
$$
定义 $E\otimes F$ 上的形式。则
$$
                |(f\boxtimes g)(Y_1,Y_2)|\le MN\|Y_1\|\|Y_2\|.         \tag{2}
$$
这里的范数取通常的 Hilbert 空间张量积算子范数。给 $Y_1,Y_2$ 分别求展开系数绝对和会损失矩阵维数，(2) 避免了这种损失。

**证明。** 可设 $M=N=1$。存在两个状态 $p,q$ 使
$$
          |f(r,c)|\le p(rr^*)^{1/2}q(c^*c)^{1/2}.                       \tag{3}
$$
事实上先同时要求 $2\Re f(r,c)\le p(rr^*)+q(c^*c)$。若一组有限约束不能满足，将状态对在各约束余量上的紧凸像与非负正交锥分离。以分离系数的平方根吸入 $r_i,c_i$，即得
$$
 2\Re\sum_i f(r_i,c_i)>
      \left\|\sum_i r_i r_i^*\right\|+\left\|\sum_i c_i^* c_i\right\|,
$$
与 (1) 和算术几何均值不等式矛盾。紧性给全部约束。调整相位并作 $(r,c)\mapsto(ur,c/u)$、$u>0$ 得 (3)。

在 $p,q$ 的循环表示中，(3) 正是存在收缩 $D$ 使
$$
    f(r,c)=\langle \Omega_p,\pi_p(r)D\pi_q(c)\Omega_q\rangle .
$$
确实，先在 $\pi_p(r)^*\Omega_p,\pi_q(c)\Omega_q$ 上定义有界配对即可。将两套表示取张量积即得 (2)。同一表示还给 $f\boxtimes g$ 的 (1)。若 $E,F$ 是可分 Hilbert 空间上的全算子代数而最终读数对每一槽分别正规，可先在两侧有限秩角落一致证明，再以强收敛去掉投影。无需令中间的状态选择随角落相容。

## 热隙与指标平方和

以下记 $T\ge0$ 为范数一的紧算子，$\operatorname{Tr}T^{2h}<\infty$。若一族板核对任意标量系数满足
$$
 \left\|\sum_{i,j} z_{ij}D_{ij}\right\|\le K\|z\|_2,
 \qquad \|z\|_2^2=\sum_{i,j}|z_{ij}|^2 ,
$$
则
$$
     \sum_{i,j}\|T^hD_{ij}T^h\|_{\mathrm{HS}}^2
                \le K^2(\operatorname{Tr}T^{2h})^2 .                  \tag{4}
$$
在 $T$ 的本征基里逐矩阵元用欧氏对偶，再求和即得。因而一圈相联的板核，若每个指标连接两块不同的板，且每板带两个指标，则把每份核的 Hilbert–Schmidt 范数排列成非负矩阵后，每个圈的收缩至多各矩阵的 Hilbert–Schmidt 范数之积。长度二的圈也是如此。这里排除单块自环，因其要取一个矩阵的迹。

有两种常用的 $K$ 的来源。若 $R_i$ 为行收缩、$C_j$ 为列收缩，在同一切口的相离位置有
$$
   \left\|\sum_{i,j} z_{ij}R_i\otimes C_j\right\|
           \le\|z\|_{\mathrm{op}}\le\|z\|_2 .                         \tag{5}
$$
这是行、标量矩阵和列的乘积。若两位置在同法向的不同切口上，相隔的正收缩 $S$ 给出
$$
   \left\|\sum_{i,j} z_{ij}R_i S C_j\right\|\le\|z\|_{\mathrm{op}}.   \tag{6}
$$
在闭合迹中可循环选择从行一侧开始。在反射后用独立指标的复共轭副本时，$R_i\otimes\overline{R_{i'}}$ 仍是行收缩，$C_j\otimes\overline{C_{j'}}$ 仍是列收缩，标量矩阵变为 $z\otimes\bar z$。这里的反射必须保持所读切口的法向朝向，或使两份翻转一致并同时改换行列的顺序。
