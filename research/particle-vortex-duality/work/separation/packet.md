# 空间分离的两枚实时间磁点的真空低能谱

**原格引理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b\le\beta_\chi$，$g(l)=\langle s_0\cdot s_{le_0}\rangle$，补 $g(0)=1$。以第零轴为时间，取时间零的角乘子
$$
                 A=e^{i\theta_0},\qquad B=e^{-i\theta_{D e_1}},
                              \quad D\in\mathbb N .
$$
取 $\alpha_u=\operatorname{Ad}e^{iuD H}$，其中 $H$ 是格步转移 Hamiltonian。用标准差 $a=B_b/\sqrt D$ 的实时间高斯 $\rho_a$ 作平滑 $V^\circ=\int\rho_a(u)\alpha_u(V)\,du$。对任意固定 $B_b>0$，令
$$
            \xi=A^\circ B^\circ\Omega
            \quad\text{或}\quad
            \xi=(B^\circ)^*(A^\circ)^*\Omega .
$$
则对任意 $u\ge0$、充分大的 $D$，
$$
    \boxed{\qquad
          \|\mathbf1_{[0,u]}(DH)\xi\|
                \le C g\!\left(\left\lfloor
                          \frac{c D}{1+u}\right\rfloor\right)
                            +O(D^{-\infty}) .
            \qquad}                                                        \tag{1}
$$
此外，若 $B_b$ 足够大，
$$
            \Re\langle\Omega,A^\circ B^\circ\Omega\rangle
                                      \ge g(D)-C e^{-c'D}.                \tag{2}
$$
没有柱、质量或轴值倍增条件。此处两种排列各自从外向内按式子给定，**没有**在无能带限制下交换两个实时间磁点。

## 两枚外点的共同复位移

借用[正方形四点的横向估计](../realpacket/side.md#两枚外点的共同复移)，这里须处理原格及趋零的内隙。设 $1\le h\le D/8$ 为整数，取 $q=\lceil aD\rceil$。对
$$
                    |v|\le a\log^{2/3}D
$$
有
$$
       \left\|e^{-hH} A e^{-(q+i vD)H}B\Omega\right\|
                                  \le C g(2h)+O(D^{-\infty}).             \tag{3}
$$
确实取复变元 $w$，写
$$
   F(w)=\langle\Omega,B^*e^{-(q-w)H}A^*e^{-2hH}
                                         A e^{-(q+w)H}B\Omega\rangle .
$$
这是 $|\Re w|<q$ 上模至多一的解析函数，$F(ivD)$ 就是 (3) 左边的平方。对于 $|w|<q$ 的实整数，四点中第一空间坐标零处的一对原时间是 $-h,h$，第一空间坐标 $D$ 处的一对是
$$
                         -(h+q)+w,\qquad h+q+w .
$$
二者**同号移位**，所以可沿第一空间轴读转移，把 $w$ 只作为整个右侧词的切向平移。两侧各留 $h$ 步作反射范数，尚余 $D-2h$ 步。由[格点联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，该读法给出 $|\Im w|\le c_0 D$ 上的解析函数 $Z(w)$，模至多两端反射范数之积。每端反射平方都是一张矩形的四磁点，顶点互距至少 $2h$。由[复配对](../../../ising-to-o-n/work/loop/overlap.md)及[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，
$$
                             |Z(w)|\le C g(2h)^2 .
$$

给出从实格到虚移的误差。在 $|w|\le q/2$ 两份函数一致有界，且 $F-Z$ 在 $|w|\le q/16$ 的全部整数为零。圆盘 Blaschke 因子估计给 $|F-Z|\le C e^{-c_1 q}$ 于 $|w|\le q/16$。再沿虚轴以步长 $q/32$ 作三圆，半径 $q/16,q/8,q/4$。所需步数至多 $C(1+\log^{2/3}D)$，最末的大盘仍在共同域内。故
$$
                 |F(ivD)-Z(ivD)|
                 \le C\exp[-c_2 q e^{-C_3\log^{2/3}D}]
                      =O(D^{-\infty}).
$$
此界对 $h$ 一致。取平方根即得 (3)。

## 高斯移线

先展开 $\xi=A^\circ B^\circ\Omega$，第一枚的实时间记 $t$，第二枚的记 $s$，被积向量为
$$
                     e^{itD H} A e^{i(s-t)D H} B\Omega .
$$
保持 $t$ 不动，将 $s$ 移至 $s+i q/D$。向量在上半平面有界全纯，移线后 $\rho_a$ 的模只多 $e^{q^2/(2a^2D^2)}\le C$。舍去 $|s-t|>a\log^{2/3}D$ 的新线段，尾部按两个实高斯为 $O(D^{-\infty})$。在前面加 $e^{-hH}$，其余逐项用 (3)，得
$$
                       \|e^{-hH}\xi\|\le C g(2h)+O(D^{-\infty}).
$$
另一种 $\xi$ 交换空间两端和荷号即得。取 $h=\lfloor D/(8(1+u))\rfloor$，若 $h\ge1$，撤去热隙在 $DH\le u$ 上只付常数，$2h\ge D/(8(1+u))$。否则用 $\|\xi\|\le1$。得 (1)。

(2) 直接按[固定距移线的两片比较](contour.md#允许任意大的物理间距)，空间两端互为反射后的共轭，横向谱为正。该处用磁质量的部分只是另给未平滑点积下界，这里保留 $g(D)$ 本身即可。
