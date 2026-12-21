# 双调和磁源仍然足以阻止单臂下降

**研究稿，待复核。** 在[调和零方向判据](null.md)中，保留该页 (1)，把 (2) 换成
$$
 \boxed{\quad
   \frac{b_{\lfloor cR\rfloor}}{p_R}
     \left(\frac{R^8}{g_R}
        \max_{cR\le |z|_\infty\le CR}
                       |\Delta_{\rm lat}^4 G_{\rm lat}(z)|\right)^{1/2}
                         \longrightarrow0
             \quad(0<c<C<\infty).
 \quad}                                                              \tag{1}
$$
同样有该页 (3)，特别 $\liminf t_{2R}/t_R\ge1$。对质量 $m/R$ 的格点基本解，(1) 中的平方根付 $m^4$，而调和版本付 $m^2$。两者在未知的一般磁二点上没有直接比较。仍不要求 W。

## 分离偏方程

采用该页的 $J_R,J,h$。同一反射论证中测试 $R^4\Delta_{\rm lat}^2\bar z_u$，有
$$
             \Delta_x^2J=\Delta_y^2J=0\qquad(x,y,0\text{ 互异}).
                                                                    \tag{2}
$$
延拓时对 $y$ 的调和分布换成双调和分布即可，后者也实解析。保留 $J$ 关于两变量的对称性，在整个 $U\times U$ 局部有界，$U=\mathbb R^3\setminus\{0\}$，并有
$$
      0\le J(x,y)\le1/|x|_2+1/|y|_2
                       \quad (|x|_\infty,|y|_\infty>1).              \tag{3}
$$
固定 $y$ 在 $U$ 的紧集，$|x|\to\infty$ 时也有局部一致上界，由该页的单臂三角式和 $P$ 轴向不增可知。

## 从两侧消掉碰撞项

双调和的有界孤立奇性不能直接去掉，例如 $|x-y|_2$。令 $D=\Delta_x^2 J$ 为 $U\times U$ 上的分布。它支撑在对角，且若测试函数 $\Phi$ 和其关于 $x$ 的一阶导数在对角上均为零，则 $D(\Phi)=0$。确实将 $\Phi$ 乘 $\chi((x-y)/\epsilon)$，$\chi$ 光滑紧支撑且在零附近恒一。将 $\Delta_x^2$ 打在该乘积上，点值为 $O_\Phi(\epsilon^{-2})$，支撑体积 $O_\Phi(\epsilon^3)$，由局部有界性得结论。于是有 $U$ 上分布 $a,b_i$，使
$$
    D(f\otimes h)=\langle a, f h\rangle
                       +\sum_i \langle b_i,(\partial_i f)h\rangle .
$$
用 $\Phi(y,y)$ 和 $(x_i-y_i)(\partial_{x_i}\Phi)(y,y)$ 各乘一个在对角附近为一的截断即给出该表示，截断可局部选取。

由对称性，$\Delta_y^2J$ 是 $D$ 的转置。两个算子可交换，故
$$
                    D(f\otimes\Delta^2 h)=D(h\otimes\Delta^2 f).
$$
对任意实 $\xi\ne0$ 取 $f=e^{{\rm i}s\xi\cdot x}\varphi$，$h=e^{-{\rm i}s\xi\cdot x}\psi$，其中 $\varphi,\psi$ 光滑紧支撑于 $U$。两侧之差是 $s$ 的多项式，五次系数为
$2{\rm i}|\xi|_2^4\sum_i\xi_i\langle b_i,\varphi\psi\rangle$。所以 $b_i=0$。剩下 $\Delta^2(af)=a\Delta^2 f$ 对所有 $f$ 成立。取同一 $f$，消去指数，三次项为 $-4{\rm i}|\xi|_2^2\varphi\,\xi\cdot\nabla a$。故 $a$ 是常数。

取非零实光滑 $\varphi$ 支撑于 $2<|x|_\infty<3$，$f=h=\varphi(\cdot/T)$。由 (3)，
$$
                |a|\, T^3 \int\varphi^2
                =|D(f\otimes h)|\lesssim T^{-4}T^{-1}T^6 .
$$
令 $T\to\infty$ 得 $a=0$。这证明 (2) 在全部 $U\times U$ 按分布成立，联合椭圆算子 $\Delta_x^2+\Delta_y^2$ 给出光滑性。

## 在一条腿上独立取立方平均

固定 $y$，$J$ 关于 $x$ 的球面平均是 $1/r,1,r,r^2$ 的线性组合，$r=|x|_2$。由无穷远有界只剩 $1/r,1$。由于 $J$ 非负，每个固定阶球谐系数也为 $O_y(1+1/r)$。球谐阶数 $l$ 的径向双调和解由
$$
                      r^l,\quad r^{-l-1},\quad r^{l+2},\quad r^{1-l}
$$
张成，直接对 $r^s$ 用两次径向方程即得。因此 $l\ge3$ 时全部消失。$l=1,2$ 在带符号坐标置换群的平均下为零，因一次齐次式和二次无迹齐次式都没有该群的不变向量。

对 $x,y$ **独立**作这种群平均。每次平均均保留另一变量的方程及非负性，得
$$
       J_{\rm av}(x,y)=\frac{A}{|x|_2 |y|_2}
                    +B\left(\frac1{|x|_2}+\frac1{|y|_2}\right)
$$
其中常数项用 (3) 去掉。不要求原核对两变量独立旋转不变。在[单臂比例的均值比较](null.md#单臂比例的斜率)中只取各自立方对称的光滑窗，这时恰好使用 $J_{\rm av}$。由于 $t$ 本身立方对称，任一单臂窗可先对称化，不改变其均值和半径均值，格点小格取以格点为心。故逐点夹逼不变，得到所述结论。

同样可将 (1) 换成[光滑磁源版本 (5)](null.md#只测光滑磁源的版本)，将两处 $\Delta\varphi$ 都换成 $\Delta^2\varphi$。该页末尾正质量混合例子的误差随之改成 $O_\varphi(\epsilon_R^8+E_R+R^{-1})$。
