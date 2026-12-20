# 任意多端角读数的场强比较

## 定理

给定有限零场铁磁单位球面图，$N\ge2$。取非负实列 $U$ 与任意实列 $f$。给每个点加场
$$
         t U_i\big(X_i\cos(\theta f_i)+Y_i\sin(\theta f_i)\big),
$$
其中 $X,Y$ 为同一正交平面的两坐标。记 $-\log Z$ 在 $\theta=0$ 的二阶导数为 $\mathcal E_t(f)$。则
$$
      \boxed{\qquad
          0\le\frac{\mathcal E_t(f)}{t^2}
                      \le\frac{\mathcal E_s(f)}{s^2}
                   \quad (0<s\le t).
           \qquad}                                                   \tag{1}
$$
分母在此不可省去。$s\downarrow0$ 的右端为
$$
           \sum_{i<j}\mathbb E_0[X_i X_j]\,U_iU_j(f_i-f_j)^2.
$$
一个点可有任意多条独立场腿，赋予各自的速度，结论不变。因而 (1) 是端角二次型的半正定次序。若只取两个速度值，[两窗的二阶 Stieltjes 表示](pencil-angle.md)还给出更高阶导数的符号。以下证明用[反演两种荷源的前缀比较](../../infrared/sharpness/root-prefix.md#齐次反演)，在任意正场强处同时平移两种方向。

## 物理量与代数记号

写 $z=t^2/2$，$V_i=U_i f_i,\ W_i=U_i f_i^2$，以角度零时的律定义
$$
   g_W(z)=\mathbb E_t X_W/t,\qquad T_V(z)=\mathbb E_t Y_V^2,\qquad
                 D(z)=g_W(z)-T_V(z).
$$
直接求导有 $\mathcal E_t(f)=t^2 D(z)$。由平面共同旋转，
$g_W=\mathbb E_t Y_U Y_W$，故 $D$ 亦为权
$U_iU_j\mathbb E_t(Y_iY_j)$ 的离散能量。各权非负，可条件于其它坐标及 $Y_i$ 的模后对 Ising 符号作展开。

令 $Z_i=(X_i+\mathrm iY_i)/\sqrt2$，
$$
              F(p,q)=\mathbb E_0 e^{p\cdot Z+q\cdot\bar Z}.
$$
在 $(p,q)=(xU,U)$，取
$$
  B(x)=-\partial_{p,V}^2\log F,\qquad
  C(x)=\partial_{p,V}\partial_{q,V}\log F,\qquad
  g_W(x)=\partial_{p,W}\log F,\qquad A(x)=-g_W'(x).
$$
$T_V(x)=C(x)+x B(x)$，这是将两组荷源按相反比例缩放到 $\sqrt x U$ 后作微分所得。又 $0\le B(x)\le A(x)$。确实，固定 $q=U$ 时，第一组负对数 Hessian 半正定且逐项非负，见[普通实稳定性](charge-pole.md#平面荷与普通实稳定性)。它在 $(V,V)$ 上取值 $B$，在 $(U,W)$ 上取值 $A$，二者之差为非负离散能量。

以下先在[平衡荷源多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中计算。将 $B,C,g_W,A,T_V,D$ 全部按上述代数表达式定义。$B\le A$ 的论证逐个逼近成立。暂时每个点只放一条场腿且 $U_i>0$。取该文单点次数为 $m_i$ 的逼近。各点两类源次数分别至多为 $m_i$，而总次数最高的项是正数乘 $\prod_i(p_iq_i)^{m_i}$，因为作用中的微分只会降低总次数。


## 两个方向和共同根

把 $U_i$ 吸入每个点的两组变量，等价于令 $U=\mathbf1,\ V=f,\ W=f^2$，其中平方逐项取。令
$$
       P(p,r)=\prod_i r_i^{m_i}\, F(p,1/r) .
$$
这是实稳定齐次多项式，次数 $\sum m_i$，逆变量逐项取。写
$$
 \begin{aligned}
        P(x\mathbf1+a f,\mathbf1+b f)
                  &=c\prod_\nu(x+s_\nu(a,b)),\\
       J(x)&=-\partial_b^2\log P(x\mathbf1,\mathbf1+b f)|_{b=0}.
 \end{aligned}
$$
首项系数 $c>0$ 与 $a,b$ 无关，因 $p$ 总次数最高的项是未微分的顶次项。根参数在 $a=b=0$ 时都严格正；附近的实参数对应实根。直接求两变量负对数 Hessian，在 $a=b=0$ 处得到
$$
       \begin{pmatrix} B&C\\C&J\end{pmatrix},\qquad
       J(x)=\sum_i m_i f_i^2-2x g_W(x)+x^2 B(x).
                                                                         \tag{2}
$$
因为 $\partial_{q,W}\log F=xg_W$，$\partial_{q,V}^2\log F=-x^2 B$，而逆变量的二阶导数为 $2f^2$。

将参数相同的根并成一簇，记为 $s_\ell$，重数 $l_\ell$。定义 $\sigma_\ell$ 为该簇根参数和在原点的 $a$ 导数除以重数。该簇的 $b$ 导数平均则为 $s_\ell \sigma_\ell$。这是在
$$
    \partial_b\log P=\sum_i m_i f_i-x\,\partial_a\log P
$$
中比较一阶极点所得。于是有矩阵分解
$$
 \begin{pmatrix}B&C\\C&J\end{pmatrix}
   =\sum_\ell\frac{l_\ell \sigma_\ell^2}{(x+s_\ell)^2}
            \begin{pmatrix}1&s_\ell\\s_\ell&s_\ell^2\end{pmatrix}
          +\int\frac{d\mathcal M(s)}{(x+s)^2},                          \tag{3}
$$
$\mathcal M$ 为半正定矩阵值测度。具体地，在参数 $(a,b)$ 的任意直线上用[最小根和的凹性](charge-pole.md#有限多项式)。按[重根的二阶余项](charge-pole.md#重根与二阶余项)，簇内根偏移的平方和减去平均偏移的相应平方，给出半正定原子。各簇根参数和的负二阶导数，按前缀和相加，给出相邻根区间上的半正定密度。这里 $P$ 沿 $x$ 双曲，因为 $r$ 可用实特化，$x$ 的最高次系数不变。全体根参数之和是 $a,b$ 的仿射函数，由齐次性即可看出。


## 在正场强处平移

固定 $z\ge0$，在 (3) 中将第二个方向加上第一个方向的 $z$ 倍。在求 $x$ 导数时保持 $z$ 不动。新的两个读数是
$$
 \begin{aligned}
      C_z(x)&=C(x)+z B(x)=T_V(x)-(x-z)B(x),\\
      J_z(x)&=J(x)+2z C(x)+z^2B(x)\\
             &=\sum_i m_i f_i^2-2x g_W(x)+2zT_V(x)+(x-z)^2 B(x).
 \end{aligned}
$$
令 $P_0=\sum_\ell l_\ell \sigma_\ell^2/(z+s_\ell)^2$，对
$B(z),-C_z'(z),J_z''(z)/2$，(3) 中显式原子分别贡献 $P_0,2P_0,3P_0$。积分项按新方向记测度为 $\mathcal M_z$，则分别贡献
$$
       \int\frac{d\mathcal M_{z,11}}{(z+s)^2},\quad
       2\int\frac{d\mathcal M_{z,12}}{(z+s)^3},\quad
       3\int\frac{d\mathcal M_{z,22}}{(z+s)^4}.
$$
故由带权 Cauchy 不等式，
$$
   [-C_z'(z)-2P_0]^2
            \le\tfrac43(B(z)-P_0)\big[J_z''(z)/2-3P_0\big].
$$
置 $h=B(z)-P_0,\ b=A(z)-P_0$，则 $0\le h\le b$。由 $D=g_W-T_V$ 得
$$
        -C_z'(z)=B(z)+A(z)+D'(z),\qquad
        J_z''(z)/2=B(z)+2A(z)-z D''(z).
$$
代入即有
$$
 \boxed{\quad
    3(h+b+D')^2\le4h(h+2b-zD'').
     \quad}                                                          \tag{4}
$$
与只在原点比较三个阶次相比，这里的平移让一阶导数与二阶导数同时出现。

展开 (4) 为
$$
       4h zD''+6(h+b)D'+3(D')^2+(b-h)(3b+h)\le0 .
$$
在零处立得 $D'(0)\le0$。若有 $D'>0$ 的开区间，则其上必须 $h>0$ 且 $D''<0$。取这样的一个连通分支，从左端起 $D'$ 便严格下降，矛盾。因此所有 $D'(z)\le0$，证明 (1) 的比较部分。由复紧逼近取极限后恢复物理量，允许 $U_i\downarrow0$。

若同一点有多条腿，令 $U_i$ 为各强度之和，$f_i$ 为强度加权平均速度。与合并后相比，原来 $\mathcal E_t/t^2$ 只多出
$\sum_i U_i \operatorname{Var}_i(f)\,g_{\mathbf e_i}(t^2/2)$，其中方差在同一点的腿之间按强度加权。每个 $g_{\mathbf e_i}$ 不增，由[非负残数](charge-pole.md#结论)即得。因此多腿情形也成立。

## 非零角度及零处的定量式

记 $Z_t(f)$ 为取 $\theta=1$ 时的配分。由[整数流的二次下界 (3)](../angle-current.md#结论)与 (1) 得
$$
   0\le\log\frac{Z_t(0)}{Z_t(f)}
        \le\frac12\mathcal E_t(f)
        \le\frac{t^2}2\sum_{i<j}
                      \mathbb E_0[X_iX_j]U_iU_j(f_i-f_j)^2 .
$$
这里场腿也可纳入同一流展开，给定平面振幅后，在 XY 模型附一个公共端点，用整体转动将其方向固定即可。角速度允许相差任意多个周期。

另有以下四点加强。令 $G_{ij}=\mathbb E_0 X_i X_j$，以下期望均在零场，置
$$
 \begin{aligned}
   P_{ij}&=G_{ij}\mathbb E X_U^2-\mathbb E[Y_i Y_j X_U^2],\\
   Q_{ij}&=\mathbb E[X_i X_U]\mathbb E[X_j X_U]
                                  -\tfrac12\mathbb E[Z_i Z_j\bar Z_U^2].
 \end{aligned}
$$
则
$$
       \sum_{i<j} U_iU_j P_{ij}(f_i-f_j)^2
            \ge\tfrac13\sum_{i<j} U_iU_j Q_{ij}(f_i-f_j)^2\ge0.        \tag{5}
$$
事实上 (4) 在 $z=0$ 直接给
$$
          -D'\ge h+b-\sqrt{4h(h+2b)/3}\ge(b-h)/3
$$
因为两边移项平方后的差为 $4(b-h)^2/9$。这一步可在有限逼近物上做完再取极限，$b-h=A-B$ 不涉及分根信息。左侧按 $z=t^2/2$ 展开就是 (5) 左端，$A-B$ 则由[同荷的四点式](charge-pole.md#四点亏损与一个离散方差恒等式)给出右端的和。

对 $f_i$ 取实 Hilbert 空间中的向量，分别对每个坐标求和，差平方改为距离平方后，(1) 与 (5) 的离散能量比较仍成立。这一结论只需要有限个向量的线性张成空间。
