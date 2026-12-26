# 旧实场下平均逆阵的软障碍和硬端点

**研究推导，待复核。** [两处剂量](../fock/two.md#第一份报告的逆响应)对第一份高斯读数先取逆再平均，所得上界可接入[固定方向的单点消元](soft.md#结论)。下面说明加到第二份读数时，平均逆阵的加强版在只有一条边的图上已经失败。用同一张图做硬删除，平均逆阵却满足所需上界，甚至有一项显式节省。

取整数 $N\ge3$，两个单位球面自旋 $s_v,s_y$，边作用 $J s_v\cdot s_y$，只有 $v$ 有实场 $h b$，$|b|=1$，$h,J>0$。这也可以由一张零场链先固定最左端的方向得到。以单个实分量为单位，对 $a\perp b$ 定义
$$
 K_{ij}=\mathbb E(s_i\cdot a)(s_j\cdot a),\qquad i,j\in\{v,y\}.
$$
$K$ 是[软剂量的核](soft.md)的一半。记 $e_j$ 为位置坐标向量。

## 软读数

给出 $Y=\sqrt{2t}\,s_y+\xi$，$\xi$ 是独立标准 $N$ 维高斯。令 $K_Y$ 为给定 $Y$ 的同一二点矩阵，轴取为同时垂直于 $b,Y$ 的任一实单位向量。对每个 $N$，先取 $h$ 充分大，再取 $J$ 充分小，则对所有充分小的 $t>0$ 有
$$
 \boxed{\quad
       (\mathbb E K_Y^{-1})_{vv}>(K^{-1})_{vv}.
       \quad}                                                       \tag{1}
$$
因此 $\mathbb E K_Y^{-1}\preceq K^{-1}+2t e_y e_y^\top$ 不成立。右边在 $y$ 的对角增量换成任意数也无济于事。

记 $x_i=s_i\cdot a$，$x'_i=s_i\cdot a'$，$a'$ 为垂直于 $b,a$ 的单位向量。置
$$
 T_{ij}=\mathbb E x_i x_y x'_j x'_y,\qquad
 D=\left.\partial_c K\right|_{c=0}
$$
其中 $c$ 给 $y$ 增加实场 $c b$。在 $t=0$ 有
$$
 \left.\partial_t\mathbb E K_Y^{-1}\right|_0
         =2K^{-1}(T+D K^{-1}D)K^{-1}.                              \tag{2}
$$
确实，给定读数时 $y$ 的新场是 $w=\sqrt{2t}\,Y$。平均 $K_Y$ 得在 $y$ 削弱开路时间的核之一半，照[两份读数的配分抵消](../fock/two.md#先观察再加势)计算即可，旧场留在后验配分内，空轴桥不接场腿。故 $\partial_t\mathbb E K_Y|_0=-2T$。这里一访积分在 $z_i=x_i+\mathrm i x_i'$ 的单位下等于 $\mathbb E z_i z_j\bar z_y^2/2=4T_{ij}$，由[一访的两种配对](../traceaxis/active.md#一访的矩阵)或在路径的一次停留中插入 $y$ 即得，末个等式用空轴平面旋转。另一方面
$$
          K_Y-K=(b\cdot w)D+O(|w|^2)
$$
在原点附近一致成立。把 $w$ 的正交部分转到固定 $a'$ 方向，取 $a$ 为测量轴，对该部分反射使线性项消失。故逆阵展开到二阶给 (2)。截断到 $|w|\le1$ 的误差比任意 $t$ 的正幂小，因为有场密度相对此前的密度至少 $e^{-2|w|}$，给出 $\|K_Y^{-1}\|\le e^{2|w|}\|K^{-1}\|$。

## 一条弱边

写
$$
 L(h)=\int_{S^{N-1}}e^{h b\cdot s}d\sigma(s),\quad m=L'/L,
 \quad d=m(h)/h,\qquad d_2=(1-Nd)/h^2.
$$
$\sigma$ 为均匀概率。$s_v$ 的边缘只受 $h b$ 倾斜，因而 $\mathbb E x_v^2=d$，$\mathbb E x_v^2(x'_v)^2=d_2$，$d'=h(d_2-d^2)$。可对 $L(|h b+u a+u'a'|)$ 求导并用 $L''+(N-1)L'/h=L$。

令 $f=e_v-(K_{vy}/K_{yy})e_y$。则 $K f$ 是 $e_v$ 的严格正倍数。由给定 $v$ 时 $s_y$ 的均值为 $m(J)s_v$，有
$$
 \frac{K_{vy}}{K_{yy}}=Jd+O(J^3),\qquad
 T(f,f)=\frac{J^2}{N(N+2)}(d_2-d^2)+O(J^4),\qquad
 D(f,v)=\frac{J}{N}d'+O(J^3).
$$
具体地，$\mathbb E[x_y x_y'\mid s_v]=(1-Nm(J)/J)x_v x_v'$，系数为 $J^2/(N(N+2))+O(J^4)$。$T_{vy}=J d/(N(N+2))+O(J^3)$，$T_{yy}=1/(N(N+2))+O(J^2)$，由均匀球面四次矩。对 $D_{vv}$ 在给定 $v$ 后求条件均值得 $m(J)d'$，又 $D_{yv}=O(J^2)$，在零处为零且是 $J$ 的偶函数。

结合 $K_{vv}=d$，
$$
 (T+D K^{-1}D)(f,f)
 \ge \frac{J^2(d^2-d_2)}{N(N+2)}
      \left[\frac{N+2}N\left(1-\frac{h m'(h)}{m(h)}\right)-1\right]
       +O(J^4).
$$
当 $h$ 充分大时 $m(h)\to1$、$m'(h)=O(h^{-2})$，由[球面倾斜的 Gamma 极限](../fock/leaf.md#一条固定长度的链已经足够)即得。因此 $d'<0$，方括号为正，(2) 推出 (1)。

## 硬删除仍可先取逆

直接给出 $s_y$，删去它的行列，只留剩余空轴响应 $K_{s_y}=d(|h b+J s_y|)$，这里 $d(r)=m(r)/r$。对一切 $h,J>0$，
$$
 \boxed{\quad
   \mathbb E K_{s_y}^{-1}\le d(h)^{-1}+Jm(J)
                     \le (K^{-1})_{vv}.
       \quad}                                                       \tag{3}
$$
第二步将 $q=m(J)$、$a_J=q/J$ 代入
$$
  (K^{-1})_{vv}=d(h)^{-1}
         +\frac{q^2}{a_J+(1-Na_J-q^2)d(h)} .
$$
分母为正，$1-Na_J-q^2=m'(J)-a_J\le0$，用[单点径向单调](../fock/two.md#第一份报告的逆响应)。

第一步用一个径向平均。取 $F(r)=1/d(r)$，$p(r)=r m(r)$，$\eta=N+p-F$，按连续性取原点值。对于 $\mathbb R^N$ 上的
$\mathcal A=\Delta+2\nabla\log L\cdot\nabla$，有
$$
 \mathcal A p=2,\qquad
 \mathcal A d=-2d_2,\qquad
 \mathcal A F=\frac{2}{d^2}\left(d_2+\frac{(d')^2}d\right)
             =2+\frac{2d'm'}{r d^3}\le2 .
$$
前两式分别将 $\Delta-1$ 作用在 $r L'$、$L'/r$ 后除以 $L$，末步用 $m'\ge0$、$d'\le0$。因此 $(\Delta-1)(L\eta)\ge0$，而 $(\Delta-1)L=0$。把
$L(\eta-\eta(h))$ 在球心 $h b$、半径 $r$ 的球面上取均匀平均，记为 $U(r)$。径向方程给出
$$
   (r^{N-1}L(r)^2 (U(r)/L(r))')'\ge0,\quad U(0)=U'(0)=0 .
$$
故 $U(J)\ge0$。由 $s_y$ 的边缘正比于 $L(|h b+J s_y|)d\sigma(s_y)$ 得
$\mathbb E\eta(|h b+J s_y|)\ge\eta(h)$。又
$$
    \mathbb E p(|h b+J s_y|)
       =\mathbb E[(h b+J s_y)\cdot s_v]=p(h)+p(J).
$$
相减即得 (3)。

(1) 针对固定旧实场后先取逆的方案。平均核本身仍满足[单点软剂量](soft.md#结论)。这里也没有给出多点整体 Schur 比较的反例。
