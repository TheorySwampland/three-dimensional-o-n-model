# 有限能带下无需可见守恒流的全荷严格凸性

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[全格距非零磁场极限](../normalization.md)、全部分离磁核共形、磁场径向每个有界能带有限维。对每个整数 $k\ge1$，有
$$
          \boxed{\quad
              0<\delta_k=L_{k-1}+L_{k+1}-2L_k\le1 .
                \quad}                                             \tag{1}
$$
各荷最低层单重，余谱高度至少为 $\delta_k$。同号各最低层的融合系数都严格正。不要求非零的磁应力或内部流读数。有限维可取[正比例好柱尺度](../screen/trace.md#上界的前提)作充分条件。

特别，若第三项假设换成[整格中间正场压强](../wall.md)，则[所有真荷及同号树的全格距识别](tree.md)、[任意同号团的相对误差](align.md)都成立。因为正场检验由[撤去中间场](warm.md)给标准柱曲率，从而给磁能带有限维。不需另设磁分箱恢复。

## 二阶条件

下界非负由[凸性](../convex.md)，上界与余谱结论来自[差荷行列式 (3)](determinant.md)，同号融合由[中介磁表](positive.md)。若有线性等号，取第一个，必有 $k\ge2$，因为 $L_2>2h$，$h=L_1$。采用[实重叠](overlap.md)和[无迹二阶导数](second.md)的 $P,M,T,d,\mathcal N,D,Q,A_i,R_H$。在原点和无穷远之间记
$$
   F_j(z,w)=\langle j; Z(z)\bar Z(w);j\rangle,\qquad
   H(z,w)=\langle P; Z(z)Z(w);T\rangle
                       \qquad(j=P,M,T).
$$

下文 $H$ 仅记两位置的函数，无迹测试矩阵改记为 $B$。在两个副本上直接展开，按内部荷守恒，
$$
 \begin{aligned}
 K(z,w;u,v)&=\mathcal N(D(z,w)D(u,v))\\
   &=2F_M(z,v)F_M(u,w)-F_P(z,v)F_T(u,w)-F_T(z,v)F_P(u,w)\\
   &\hspace{12mm}-(|w||v|)^{-2d}H(z,u)H(w,v).
 \end{aligned}                                                       \tag{2}
$$
最后一项中，相反次序的同号矩为
$\langle T;\bar Z(w)\bar Z(v);P\rangle=(|w||v|)^{-2d}H(w,v)$，
由反演、两点交换和 $H$ 的齐次次数 $2d-2h$ 得出。每一项在 $z=w,\ u=v$ 附近光滑，只取两个共同位置非零且互异。

令 $K_u(z,w)=K(z,w;u,u)$。在 $z=w=x$ 处有
$$
             K_u=\partial_z K_u=\partial_w K_u=0
$$
由[任意实重叠 (1)](overlap.md)及共同求导。再沿对角求一次导数，有
$$
       \partial_z^2K_u=\partial_w^2K_u
                             =-\partial_z\partial_w K_u .
$$
由[无迹二阶导数 (1)](second.md)第一项，$(\partial_z-\partial_w)^{\otimes2}K_u$ 的无迹部为零，所以 $\partial_z^2 K_u$ 是标量阵。固定 $w$ 时，对 $z$ 绕 $u$ 轴旋转，(2) 每一项均不变。若 $x$ 与 $u$ 不平行，沿这条圆在 $z=x$ 二次求导且用一阶导为零，可知标量阵在一个非零方向上为零。因此它为零，平行位置由连续性得到。特别
$$
                    \partial_z\partial_w K_u(x,x)=0 .               \tag{3}
$$

## 四维双线性型的秩

固定 $|u|=1$，设 $\tau=\log |z|$，$b=z\cdot u/|z|$，只取 $-1<b<1$。记 $G(z,u)=|z-u|^{-2h}$，置
$$
     f_j=\frac{F_j(z,u)}{G(z,u)},\qquad
        U=\frac{f_P+f_T}{2},\qquad V=\frac{f_P-f_T}{2},\qquad
        A=\frac{H(z,u)}{\sqrt2\,G(z,u)|z|^d}.
$$
这些量仅依赖 $\tau,b$，且 $A$ 关于 $\tau$ 偶。写
$$
        X(\tau,b)=(f_M,U,V,e^{d\tau}A),\qquad
        Y(\tau,b)=X(-\tau,b),
$$
这里只用 $X,Y$ 表四维实向量，双线性型 $[\ ,\ ]$ 的矩阵为 $\operatorname{diag}(1,-1,1,-1)$。由 (2) 有
$$
       \frac{K_u(z,w)}{2G(z,u)G(w,u)}
                  =[X(\tau_z,b_z),Y(\tau_w,b_w)] .
$$
因此 (3) 连同对角一阶条件给
$$
        \operatorname{span}(X,X_\tau,X_b)\ \perp\
        \operatorname{span}(Y,Y_\tau,Y_b)                          \tag{4}
$$
在相同的 $(\tau,b)$ 处成立。归一化的分母已经分离成两变量各自的函数。

在 $\tau=0$ 两向量及 $b$ 导数相同。取 $b$ 充分接近一。按[短边的真空和同号主项](second.md#必有一个低于两倍二荷的中性标量)，当 $b\uparrow1$ 时，
$$
            f_M,U\to1,\qquad V\to0,\qquad
               0<A\asymp |z-u|^{L_2}\to0 .
$$

令 $X_0=X/(f_M+U)$，设 $r_\pm=(A\pm V)/(f_M+U)$，暂在 $\tau=0$ 取值。由 (4) 有
$$
 [X_0,X_0]=[\partial_b X_0,\partial_b X_0]=0,
\qquad
 \frac{f_M-U}{f_M+U}=r_+r_-,\qquad
                    r_+' r_-'=0 .
$$
最后一式因 $X_0$ 前两坐标之和为常数。实解析性及 $r_\pm\to0$ 给某个 $r_\pm$ 恒零。故对某个固定 $\sigma=\pm1$，
$$
                  f_M=U,\qquad V=\sigma A
                          \quad(\tau=0,\ b\text{ 靠近一}).          \tag{5}
$$

现在把 (5) 扩到一个二维邻域。取一处 $\tau=0$ 使 $X_0$ 的末坐标关于 $b$ 的导数非零，这由 $A$ 的极限和正性保证。两侧的张成在该处至少二维，在小邻域内也如此。由 (4) 及非退化性，两者均恰为二维。因此在该邻域对所有 $\tau$，$X_0$ 作为向量函数的微分秩至多一。确实 $X_0$ 及两个偏导在同一二维空间内，而偏导均落在前两坐标和为零的超平面。改取 $\tau$ 与 $X_0$ 的末坐标为局部坐标，固定末坐标时其它分量沿 $\tau$ 的导数只能为零。以 $\tau=0$ 的 (5) 为初值，恢复归一化，得
$$
                       f_M=U,\qquad V=\sigma e^{d\tau} A .
$$
故由实解析性和共同伸缩，
$$
     F_M(z,v)=\tfrac12(F_P(z,v)+F_T(z,v)),\qquad
     F_P(z,v)-F_T(z,v)=\sigma\sqrt2\, |v|^{-2d}H(z,v)              \tag{6}
$$
对全部分离非零点成立。

## 混合一阶和二阶

将 (6) 代回 (2)，得到
$$
      K(z,w;u,v)=(|w||v|)^{-2d}
         \big(H(z,v)H(w,u)-H(z,u)H(w,v)\big).                     \tag{7}
$$
括号反对称，外面的权对互换 $u,v$ 却有非零的一阶变化，这将与[无迹二阶导数 (1)](second.md)第二项矛盾。

取 $x,a$ 非零互异且 $H(x,a)>0$，定义 $\ell_i(x,a)=\partial_{x_i}\log H(x,a)$。固定 $w=x$，对 $z_i$ 求导后令 $z=x,\ u=a+b,\ v=a-b$。由 (7) 得
$$
  \begin{aligned}
    \partial_{z_i}K(x,x;a+b,a-b)
      ={}&(|x||a-b|)^{-2d}H(x,a+b)H(x,a-b)\\
         &\ \cdot\big(\ell_i(x,a-b)-\ell_i(x,a+b)\big).
  \end{aligned}
$$
在 $b=0$ 处，$b$ 的 Hessian 的无迹部必须为零，因为这正是用 $\mathcal N(A_i(x)R_B(a))$ 逐个无迹矩阵 $B$ 读取。另一方面两个 $H$ 的乘积为偶函数，最后括号为奇函数。二次齐次项等于
$$
       -4d\,(|x||a|)^{-2d} H(x,a)^2
                  \frac{(a\cdot b)(\nabla_a\ell_i(x,a)\cdot b)}{|a|^2}.
$$
一个非零线性型与另一个线性型的乘积若为 $|b|^2$ 的常数倍，常数只能是零，取第一项的非零核向量即知。因此 $d>0$ 迫使 $\nabla_a\ell_i(x,a)=0$，对每个 $i$ 都成立。

这说明在任一足够小的正开矩形里，$H(x,a)$ 是一份 $x$ 的函数乘一份 $a$ 的函数。故 $H$ 的全部二阶子式在开集消失，由互异非零四点构形的连通性及实解析性传到所有互离点。令一对交叉点合并。因 $L_2>2h$，同号短边给 $H(x,x)=0$ 的连续延拓，故
$$
                H(x,a)H(a,x)=H(x,x)H(a,a)=0 .
$$
这与 $H$ 的对称性和短边正主项矛盾。由此证明 (1)。
