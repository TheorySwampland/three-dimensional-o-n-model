# 第三象限的零点控制正背景中的真实横向穿越

**有限图推导，待复核。** 任意有限铁磁 XY 图，第一色 $X$、第二色 $Y$。取任意非负场 $w,u,v$，允许支撑重合。设
$$
   Z_\pm=Z(w\cdot X+u\cdot Y\ \pm v\cdot Y),\qquad
   \delta=\frac{Z_+-Z_-}{Z_++Z_-},
   \qquad T=u^{\mathsf T}K_{w+u+v}v ,
$$
$K$ 是全部场**转到第一色并对齐后**的第二色二点。则
$$
      \boxed{\qquad
                      \tanh T\ \le\ \delta\ \le\ 4T .
                         \qquad}                                   \tag{1}
$$
两端与纵场贴近时仍用指定的混合项 $T$，不付 $(u+v)^{\mathsf T}K_{w+u+v}w$ 的费用。允许两端为互离的两组硬钉，固定强度纵场可留在端点上。结论直接比较横向两轴同号和异号，不要求[正交模型中的端间开路数](../smoothing/orthogonal.md#测度比较)的一阶矩有同样上盖。

## 三枚独立角标签

置
$$
            F(\theta)=Z\big(w\cdot X+u\cdot Y
                                      +v\cdot(X\cos\theta+Y\sin\theta)\big).
$$
有有限逼近 $F_m$，在实圈连同一阶导数一致逼近，且每份可写为
$$
          F_m(\theta)=C_m\prod_j
                        (1+c_j\cos\theta+d_j\sin\theta),\qquad
          c_j,d_j\ge0,\quad c_j^2+d_j^2<1 .                        \tag{2}
$$
此处 $c_j,d_j$ 可依赖 $m$。

具体地，按[多标签稳定逼近](../../walsh/finite/site.md#单点条件角的正分式)，将三组场各接到一枚独立标签。每条普通边及场边的权用
$$
             \left(1+\frac{J}{2m}\frac{z_i}{z_j}\right)^m
             \left(1+\frac{J}{2m}\frac{z_j}{z_i}\right)^m
$$
逼近，$m$ 足够大使 $J/(2m)<1$。清掉单项式分母后是正线性形式的积。在普通点作角积分即提取指定系数，保留上半平面稳定性和齐次性，且结果在全部标签为一时正。因此只要三枚非零标签变量可经同一旋转进入开上半平面，所得 Laurent 多项式非零。

固定 $z_w=1,z_u=\mathrm i$，只变 $z=z_v$。有限非零根只能满足
$$
                         \pi\le\arg z\le3\pi/2
                                   \quad(\bmod 2\pi).
$$
事实上其余射线方向都可与 $1,\mathrm i$ 一起置于同一个开半平面。单位圆上逼近配分为正实数，Laurent 系数有共轭反序对称，所以根成对为 $-r e^{\mathrm i\alpha}$ 和 $-r^{-1}e^{\mathrm i\alpha}$，其中 $r>0,\ r\ne1,\ 0\le\alpha\le\pi/2$。每对对应一枚实圈因子
$$
                      1+\frac{2}{r+r^{-1}}\cos(\theta-\alpha).
$$
系数的反序对称也保证提取全部非零根后只剩正常数，故 (2) 成立。若 $v$ 的实际变量消失，空积亦可。有限图上逼近及一阶导数收敛直接来自逐边逼近。

## 只在正方向取一次导数

写 $M=(\log F)'(0)$。按 (2)，
$$
       M_m=(\log F_m)'(0)=\sum_j\frac{d_j}{1+c_j},\qquad
       \delta_m=\frac{F_m(\pi/2)-F_m(-\pi/2)}
                        {F_m(\pi/2)+F_m(-\pi/2)}
                             =\tanh\Big(\sum_j\operatorname{arctanh}d_j\Big).
$$
$\operatorname{arctanh} d\ge d$，而 $\tanh$ 在非负半轴次可加。因此
$$
          \tanh M_m\le\delta_m\le\sum_j d_j\le2M_m .                 \tag{3}
$$
送 $m\to\infty$ 即可。

下面核对 $T\le M\le 2T$。让 $v$ 的方向为零，改用角 $\alpha$ 转动 $u$。对 $v$ 的角求一阶对数导数，在 $\alpha=\pi/2$ 恰是 $M$。按[带标记的角因子 (4)](../../walsh/finite/release.md#一条带标记的角因子)，在同类稳定逼近中它有形式
$$
                \sin\alpha\sum_k
                      \frac{b_k}{1-s_k+s_k\cos\alpha},
           \qquad b_k\ge0,\quad 0\le s_k\le1/2 .
$$
所以在 $\pi/2$ 的值介于它在零处对 $\alpha$ 的导数与该导数的两倍之间。逼近的混合导数也收敛。在真实图零处混合导数就是 $u^{\mathsf T}K_{w+u+v}v$，因两组角参数分开，无同一作用项的二次导数。代入 (3) 得 (1)。硬极限时可先将各自钉点的角变量转回，把角导数移到原边和残余场上，除掉各端共同的零阶 Bessel 因子后送极限。

## 横向 FK 路

在仅有 $w$ 的图中用第二色普通边，两端点集为 $A,B$。则
$$
      \boxed{\qquad
                 \Pr_w(A\mathrel{\stackrel{Y}{\longleftrightarrow}}B)
                      \le \delta_w(A,B)\le4T(A,B\mid w).
                    \qquad}                                        \tag{4}
$$
$\delta_w$ 取 (1) 中 $u,v$ 分别在 $A,B$ 上的硬极限，$T(A,B\mid w)$ 保留同一纵场。没有将 $A,B$ 改成独立的小点源。

给全部第二色振幅后，第二色符号是零场 Ising。把 $A,B$ 各自的符号合为一枚自由号而不合在一起，FK 连接率只增。相应两枚号的符号二点随各第二色振幅递增。振幅平均时先按两组等号倾斜，改权逐点递增，故由振幅格条件平均只增。再把两端的第二色振幅固定为一，仍是同一方向。所得平均是两枚硬端自由号的相关，即 $\delta_w$。配对的对称性是 $Y\mapsto-Y$，不受 $w$ 影响。这给出首个不等式，第二个已由 (1) 证明。

[保留带外记录的版本 (2)](../smoothing/mass.md#给定外表后仍有小穿越概率)同样可直接使用 (1)。例如在盒 $V$ 内取 $A$ 为内盒，$B$ 为 $V$ 的外沿，保留任意内部纵场。给外部振幅和第二色外外开闭后，盒内第二色由 $A$ 到 $B$ 的开路条件概率至多 $4T_V(A,B\mid w)$。此时曲率在诱导子图上算，保留内部纵场。证明只需先把外沿的第二色符号全合并，比较时第一色外接及多余正场只降低第二色振幅。这里没有断言带场的 $T$ 对任意图的删点仍有单调性。
