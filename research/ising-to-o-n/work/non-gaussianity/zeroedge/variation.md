# 时间势下四阶亏损的漂移与单色协方差

**研究推导，待复核。** 用[删根时的两色耦合](color.md)的 $P,Z,\psi,\nu_P,T,V,D$。这里只问沿[时间势过程](../interior/damping.md)把 $D\to0$ 传播到随机改图，所需条件可比逐图首根单调弱。设当前图上所有可能删迹的速率测度为
$$
    N_P(dL)=\sum_x v_x R_x(dL)\frac{Z(P-L)}{Z(P)},\qquad v_x\ge0 ,
$$
其中 $R_x$ 为[步列与停留时间](color.md#卷积证明)的测度。记生成元为 $\mathcal A$。定义
$$
     \delta_P(L)=V(P)-V(P-L)\ge0,\qquad
     b(P)=\int\delta_P\,dN_P,\quad
     q(P)=\int\delta_P^2\,dN_P.
$$
则
$$
 \boxed{\quad
   0\le 3q(P)-\mathcal A D(P)
          \le6\sqrt{2D(P)/3}\ b(P).
 \quad}                                                            \tag{1}
$$
特别是若在一列图上 $D(P^0)\to0$，则固定 $t$ 时 $\int_0^t\mathbb E q(P_s)\,ds\to0$ 足以推出 $\mathbb E D(P_t)\to0$。若还有 $b(P^0)$ 一致有界，那么在整个区间都有 $\mathbb E D(P_s)\to0$ 也反推此积分趋零，因为 $b$ 随削弱不增，且 $D\le 3 V(P^0)^2$，此处可假设 $V(P^0)$ 一致有界。

## 磁矩的生成元

写 $M=\sum_j f_jp_j z_j$，$U=\Re M$。对实数 $s$ 有
$$
           \mathcal A\langle e^{sU}\rangle_P
               =-\sum_x v_x\langle P_x z_x^2 e^{sU}\rangle_P .        \tag{2}
$$
确实，将两边乘 $Z(P)$，对 $P$ 作 Laplace 变换。以 $R=(S-K)^{-1}$ 表示[卷积证明](color.md#卷积证明)中的逆矩阵。左边在使用生成元以前，带磁源的未归一配分变换为
$$
               W=\det(R)\exp(s^2 f^\mathsf T R f/4).
$$
这是分别积分两组实高斯。生成元的第 $x$ 项变成 $v_x(R_{xx}W+\partial_{S_{xx}} W)=-v_x s^2(R f)_x^2 W/4$。右边作同一变换时，复自旋在两实轴上的中心化方差抵消，留下同一平方均值项。由 Laplace 变换唯一性及连续性得 (2)。也可取复 $s$ 作解析延拓。

令 $B_x=\langle P_x z_x^2\bar M^2\rangle_P$，$C_x=\langle P_x z_x^2\bar M^2|M|^2\rangle_P$。取两次和四次导数，用共同转动得到
$$
          b(P)=-\mathcal A V(P)=\tfrac14\sum_x v_x B_x,\qquad
          -\mathcal A\langle U^4\rangle_P=\tfrac14\sum_x v_x C_x .
$$
$B_x$ 的非负性及随削弱不增由 Ginibre 给出。因 $D=3V^2-\langle U^4\rangle_P$，有
$$
         3q-\mathcal A D=\tfrac14\sum_x v_x(6VB_x-C_x).
$$
代入[同号两腿的相对估计 (2)](../../large-charge/uniformtilt.md)，其中未归一方差为 $\langle |M|^2\rangle_P=2V$，归一四阶亏损为 $D/(3V^2)$，即得 (1)。零磁窗按连续性处理。

## 二次跳变是单色测试

给定当前 $P$，在非负幅度 $B\le P$ 定义
$$
   W_P(B)=\frac1{2\psi(B)}
       \sum_x v_x\int_{L\le B} \delta_P(L)\psi(B-L)\,R_x(dL).
$$
这是给**一色**按它自己的平方幅度删迹，以全图的方差损失作为读数；在零测集上可任取定义。则对 $A\sim\nu_P$，
$$
 \boxed{\qquad
     q(P)=-2\operatorname{Cov}_{\nu_P}\big(T(A), W_P(P-A)\big).
 \qquad}                                                           \tag{3}
$$
确实将 $\nu_P$ 的两个 $\psi$ 因子写出，先给定 $L$ 再积分 $A$，便有
$$
 \nu_P W_P(P-A)=\tfrac12 b(P),\quad
 \nu_P\big[T(A)W_P(P-A)\big]
        =\tfrac12\int \delta_P(L)V(P-L)\,N_P(dL).
$$
而[条件幅度公式](../../embedding/gram.md#条件符号)给
$D(P)=-3\operatorname{Cov}_{\nu_P}(T(A),T(P-A))$。
所以若在所需随机图上平均有
$$
 -\mathbb E \operatorname{Cov}_{\nu_{P_s}}(T(A),W_{P_s}(P_s-A))
         \le C\,\mathbb E D(P_s)+r(s),
 \qquad \int_0^t |r(s)|\,ds=o(1),
$$
其中 $C$ 可取与图无关的常数，便由 (1)、(3) 和 Grönwall 推出 $\mathbb E D(P_t)\to0$。在另有混合磁四点 Wick 性时可再用[两色耦合 (4)](color.md#条件首根与方差)前后的方差恒等式。这里尚未证明这项单色协方差比较；$W_P$ 含有随整条迹变化的配分比，不能只用 $\delta_P\ge0$ 将其视作幅度递增函数。
