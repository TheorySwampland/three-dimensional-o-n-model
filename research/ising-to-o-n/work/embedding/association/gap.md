# 正磁化点的严格纵横差

令 $N\ge4$，$d=N-1$，在任意有限铁磁图上取单位球面自旋和逐点非负场 $h_i X_i$。$Y,Z$ 为两个正交横向分量。写
$$
 m_i=\langle X_i\rangle,\qquad
 H_{ij}=\operatorname{Cov}(X_i,X_j),\qquad
 G_{ij}=\langle Y_iY_j\rangle .
$$
允许 $i=j$。由[球面协方差支配](../../ising-ii/lorentz.md#任意分量数的协方差支配)有 $|H_{ij}|\le G_{ij}$。这里证明更强的逐项上界
$$
 \boxed{\qquad H_{ij}\le\min\{\theta_d(m_i),\theta_d(m_j)\} G_{ij},\qquad
 \theta_d(m)=\frac{\sqrt{(d-1)^2u^2+4du}-(d-1)u}{2},
 \quad u=1-m^2 .\qquad}                                         \tag{1}
$$
当 $0<m\le1$ 时 $\theta_d(m)<1$。没有在左侧取绝对值，也没有断言带系数 $\theta_d$ 的矩阵序比较。

## 一个仿射权的两个分量

固定 $i,j$，简写 $G=G_{ij},H=H_{ij},m=m_i$，令
$$
 A=\operatorname{Cov}(Y_iY_j,X_i),\quad
 B=\operatorname{Cov}(Y_i^2,X_j),\quad
 C=\operatorname{Cov}((X_i-m)^2,X_j).
$$
由[三点半正定核](response.md)的 $Q_j(\delta_i)\ge0$ 有 $A\le0$。球面约束和横向对称性给
$$
 C=-dB-2mH,\qquad H_{ii}+dG_{ii}=1-m^2.                           \tag{2}
$$

取 $-1/(1-m)<t<0$，再取充分小的非零实数 $\epsilon$。只在点 $i$ 乘权
$$
 w=1+t(X_i-m+d\epsilon Y_i).
$$
这是严格正的仿射权，在整个投影单位球上对数凹，且 $\langle w\rangle=1$。倾斜后保留至少两个未受场方向，可对两端同取投影 $\epsilon X+Y$ 用球面协方差支配。于是
$$
 \operatorname{Cov}_{w}(\epsilon X_i+Y_i,\epsilon X_j+Y_j)
    \le (1+\epsilon^2)\langle Z_iZ_j\rangle_w
    =(1+\epsilon^2)(G+tA).
$$
左侧按原律中心化后再减均值改变量的乘积，恰等于
$$
 G+tA+\epsilon^2\big[H+tC+td(A+B)
             -t^2(H_{ii}+dG_{ii})(H+dG)\big].
$$
其中两端均值的改变量分别为 $t\epsilon(H_{ii}+dG_{ii})$ 与 $t\epsilon(H+dG)$。约去常数项和 $\epsilon^2$，用 (2)，得到
$$
 0\le G-H+t\big(2mH-(d-1)A\big)+t^2(1-m^2)(H+dG).                \tag{3}
$$
这里选择 $d\epsilon$ 恰好消掉了未知的跨点标量 $B$。

只需处理 $H>0$。在 (3) 中取
$$
 t=-\sqrt{\frac{G-H}{(1-m^2)(H+dG)}}.
$$
其绝对值至多 $1/\sqrt{d(1-m^2)}<1/(1-m)$。若 $G=H$ 则先除以 $|t|$ 再令 $t\uparrow0$。因此
$$
 \boxed{\qquad
 0\le mH\le mH-\tfrac{d-1}{2}A
       \le\sqrt{(1-m^2)(G-H)(H+dG)} .\qquad}                      \tag{4}
$$
除以 $G$ 并平方，$z=H/G$ 满足 $z^2+(d-1)(1-m^2)z-d(1-m^2)\le0$。取非负根，再交换两点，得到 (1)。这个二次式在 $z=1$ 的值正是 $m^2$。

## 三维有序态

对三维最近邻零场铁磁的平移遍历 Gibbs 态，设磁化为 $m e_X$，$m>0$。由[球面分类](../../continuity/sphere.md)及[正场逼近](../../continuity/face.md)，可对固定两点取上述非负同轴场图的局部极限。故有 $H_{ij}\le\theta_d(m)G_{ij}$。取相同的非负测试窗，对两端分别求和后用[联合长波定理](../polynomial.md)，得到
$$
 \|[X]\|^2\le\theta_d(m)\|[Y]\|^2<\|[Y]\|^2.
$$
最后的严格性还用到了[旋转给出的下界](../../continuity/ergodic.md) $\beta\|[Y]\|^2\ge m^2$。式 (1) 只给出了统一的比例差，尚不蕴含 $\|[X]\|=0$。

## 增加一组正场

对任意固定 $b\ge0$，加场 $t b$，写 $k(t)=G_{ib}(t)$，$m(t)=m_i(t)$。在原场逐点非负时，令 $m_0=m(0)>0,\ k_0=k(0)>0$。则
$$
 k(t)\le
 \frac{k_0}{1+m_0^3 k_0 t/(16N^2)}
 \qquad \left(0\le t\le\frac{m_0}{2k_0}\right).                \tag{5}
$$
事实上，(1) 的二次式从非负根到一的导数至多 $d+1=N$，故 $1-\theta_d(m)\ge m^2/N$。用 $b\ge0$ 求和，再用[三点半正定核](response.md)，在 $m(t)>0$ 时得到
$$
 -k'(t)\ge m(t)^3 k(t)^2/(2N^2).
$$
原本已有 $k(t)$ 非负不增，且 $|m'(t)|=|H_{ib}(t)|\le k_0$。所以在所列区间上 $m(t)\ge m_0/2$，积分即得 (5)。这里无须单独假设磁化关于所加场逐点单调。对正场可逼近的极限态及有限支撑 $b$，同样由有限图极限得到 (5)，区间端点用连续性处理。

还有不要求 $m_0>0$ 的全参数版本。全局旋转给
$m(t)=\sum_j(h_j+t b_j)G_{ij}(t)\ge t k(t)$，从而
$$
 \boxed{\qquad
 k(t)\le \frac{k_0}{\left(1+(t k_0)^4/(2N^2)\right)^{1/4}}
 \quad(t\ge0).\qquad}                                             \tag{6}
$$
确实在 $t>0,\ k(t)>0$ 时有 $(k^{-4})'\ge2t^3/N^2$。若 $k(t)$ 为零，非增性处理其后全部参数。当原场为零时还有 $m(t)=t k(t)$，所以 (6) 直接限制了磁化相对线性响应的损失下界。用此式在零点展开只给四阶相对修正的尺度，不能单凭它推出严格的四阶累积量缺口。
