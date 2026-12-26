# 散度范数排除独立的平移余项

**条件推导，待复核。** 采用[通量余项的各向同性 (1)](isotropic.md)的设定，只在二、四点假定共形，四点应力系数严格正。设 $q=2\Delta\in(1,2)$。则在任何合用平面的反射空间里存在标量族 $S=E/\Delta$，使
$$
           \boxed{\quad D_i=\partial_i S,\qquad
           \langle S(0)S(x)\rangle=c_S |x|^{-q},\quad c_S\ge0.\quad}   \tag{1}
$$
这里固定一种实磁分量，$D,E$ 分别是[平移、伸缩通量余项](flux.md#正交余项)。这些是局部点位的平面向量与分隔配对，未要求先有一个在任意态上作用的 $S$ 算子。关键在于对数尺度微分项可以消去，不需要高阶场律在伸缩下协变。

## 两点与各向同性

写 $x=r e$，$|e|=1$，先用以下记号：
$$
 \begin{split}
    \langle E(0) E(x)\rangle &=H(r),\qquad
           \langle D_i(0) E(x)\rangle=C(r)e_i,\\
    \langle D_i(0)D_j(x)\rangle
             &=B_D(r)\delta_{ij}-(A_D(r)+B_D(r))e_i e_j .
 \end{split}
$$
由[跨平面配对](rotation.md#两端合成向量的跨平面配对)，这些核定义与坐标对称性都成立。在中垂面反射下，$A_D$、$B_D$ 是法向和切向的反射平方，均非负。交换两端时 $\langle E(0)D_j(x)\rangle=-C(r)e_j$。由[各向同性](isotropic.md)，比较该处矩阵的法向与切向值得
$$
                       A_D-B_D=4C/r-4H/r^2.                          \tag{2}
$$

取
$$
       V_i=D_i-\tfrac2q\partial_i E,\qquad
       \langle V_i(0)E(x)\rangle=C_V(r)e_i .
$$
以 $A,B$ 记 $V$ 的两种反射平方。它们与 $H$ 都是实解析函数。由[半空间界 (4)](four.md#尺度界与通量余项)，
$$
                   H\le C_0 r^{-q},\qquad A+B\le C_0 r^{-q-2}.
$$
对 $\partial E$ 的界可从半距离处开始，留出 $r/4$ 的热隙，时间与空间导数各付 $O(r^{-1})$，因为真实空间有前向谱锥。另有 $C_V^2\le A H$。

直接对上式中的核求位置导数。$D,\partial E$ 的交叉项的法切之差为 $-C'-C/r$，$\partial E$ 自身的差为 $H''+H'/r$，并且 $C_V=C+2H'/q$。因此
$$
          A-B=\frac{4C}{r}-\frac{4H}{r^2}
                  +\frac4q(C'+C/r)+\frac4{q^2}(H''+H'/r).
$$
置 $t=\log r$，$s=q+2$，用点表示对 $t$ 求导，令
$$
          a=r^s A,\quad b=r^s B,\quad h=r^q H,\quad w=r^{q+1}C_V .
$$
则
$$
                  a-b=\frac4q\dot w-\frac4{q^2}\ddot h,\qquad
                           |w|^2\le a h .                           \tag{3}
$$
特别地，$a,b,h$ 是非负有界函数。等式 (3) 只含导数是后面去掉尺度截断的原因。

## 正散度平方

分隔配对下，$\operatorname{div}V$ 为标量，故其两点是中垂面反射平方，非负。这里也可直接对平面上的向量作位置差商，因为时间反射对法向分量与法向导数都给同一负号。代入极向量的二点分解得
$$
       0\le-\partial_i\partial_j
             [B\delta_{ij}-(A+B)e_i e_j]
          = A''+(4A'+2B')/r+2(A+B)/r^2.
$$
乘 $r^{s+2}$，取 $\mathcal D=\partial_t$，等于
$$
       (\mathcal D-s+1)(\mathcal D-s+4)a
                       -2(\mathcal D-s+1)(a-b).                     \tag{4}
$$
第一个算子的常数项 $(s-1)(s-4)$ 严格为负。若 $a,b$ 恒定且相等，这已立即迫使 $a=0$。一般情形把 (3) 代入对数尺度积分类似地得到零。

具体取实光滑紧支 $\eta$ 在 $[-1,1]$ 上为一，$\chi_L(t)=\eta(t/L)^2$，$L\ge1$，并记 $I_L=\int \chi_L a$。以 $\chi_L$ 测 (4)，将所有导数移至截断。除常数项外，含 $a$ 或 $w$ 的一阶截断项至多为 $C\sqrt{I_L/L}$，因为 $a,h$ 有界，$|w|\le C\sqrt a$，且 $|\chi_L'|\le 2|\eta(t/L)\eta'(t/L)|/L$。所有二阶以上的截断项绝对值之和至多 $C/L$，只用 $a,w,h$ 有界。因此
$$
                   (s-1)(4-s)I_L
                      \le C\sqrt{I_L/L}+C/L .
$$
得 $I_L\le C'/L$，从而 $a=0$。法向反射平方恒为零时，切向亦为零，由[向量的谱锥不等式](rotation.md#一个自旋一的二阶不等式)的第一条即可。这给出所有位置及分隔面上的 $V=0$。再由 (3) 有 $\ddot h=0$，有界性迫使 $h$ 为常数。遂得 (1)。
