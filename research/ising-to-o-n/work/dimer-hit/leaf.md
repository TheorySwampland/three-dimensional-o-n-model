# 在独立小根旁接一条弱边

本页把[首根切向正性](orthogonal.md)与任意位置的一条三阶微分不等式联系起来。若首根切向正性普遍成立，它还会给出两条球面键协方差的定量下界。下文证明的是等价条件及推论，**未证明普遍正性**。

[有限环反例](cubic/xy-cycle.md)及[热核环极限](cycle-limit.md)说明，下列等价条件在 $N=2$ 时不能普遍成立，因为它们将推出式 (5) 的有符号列比较。以下推导对各 $N$ 均保持条件式的含义。

## 一条边的一阶作用

取整数 $N=2\alpha\ge2$，沿用[谱余项](flow.md)的正实平移变量
$z=|y|^2/2$。设 $A$ 实对称正定，逆矩阵 $D$ 的非对角元非正且 $D\mathbf1\ge0$。给定一列 $a$，按各行的 $y_k=y$ 改为 $y_k=y+a_k v$ 对 $v$ 微分，记作 $\nabla_a$。$F(z)$ 是所有行均标记时的平移配分，定义
$$
     \nabla_a\log F=y\,g_a(z),\qquad
     (\nabla_a\nabla_V\log F)y=L_{a,V}(z)y .
$$
第二项用纵向 Hessian 的特征值。共同正交不变性保证这些定义，最初取 $z>0$，然后用 $z$ 的有理函数延拓。取任意实列 $V$，以 $\partial_{VV^{\mathsf T}}$ 表示固定 $a,V$ 对 $A$ 的协方差导数。对 $0\le x<r_1$ 置
$$
          K_{x,a}[V]=
             L_{a,V}(-x)\,g_V(-x)-\partial_{VV^{\mathsf T}}g_a(-x).
                                                                        \tag{1}
$$
$r_1$ 为 $F$ 的最小正根参数，即 $F(-r_1)=0$。

当 $0<x<r_1$，在 $A$ 前加一行
$$
             A_t=\begin{pmatrix}
                x/\alpha&t a^{\mathsf T}\\t a&A
                         \end{pmatrix},
               \qquad \widehat V=(0,V).
$$
先取 $F$ 全部单根。新行在 $t=0$ 产生一个严格最小的根参数 $x$。则
$$
               \boxed{\quad
                 \left.\frac d{dt}E_1(A_t)[\widehat V]\right|_{t=0}
                      = 2x K_{x,a}[V] .
               \quad}                                                \tag{2}
$$
事实上，写 $\widehat F$ 为新配分。微分时保留新行的位移 $y_0$ 独立，正好有
$$
       \left.\partial_t\log\widehat F\right|_{t=0}
             =\frac{y_0\cdot\nabla_a\log F}{|y_0|^2/2+x}.
$$
令 $y_0=y$ 得 $2z g_a(z)/(z+x)$，因此在 $-x$ 处的留数，即新首根参数的速度，为 $-2x g_a(-x)$。再对旧块的协方差沿 $VV^{\mathsf T}$ 求导，得到新 $h_1[\widehat V]$ 的速度为 $-2x\partial_{VV^{\mathsf T}}g_a(-x)$。

若先施行 $\nabla_V$ 再令 $y_0=y$，得到
$y L_{a,V}(z)/(z+x)$。所以新首根处 $b_1[\widehat V]$ 从零出发，速度为 $L_{a,V}(-x)$。由[余项定义 (1)](flow.md#记号及条件)，余项导数中还须减去
$$
        2xL_{a,V}(-x)\sum_j\frac{b_j[V]}{x-r_j}
                  =-2xL_{a,V}(-x)g_V(-x)
$$
其中和遍历旧块的各根。即得 (2)。

## 等价条件

固定 $N$，以下三项等价，量词均遍历上面允许的任意有限阶 $A$ 及任意实列 $V$。

1. 当根全单时 $E_1[V]\ge0$。
2. 对每个 $a$ 满足 $Da\ge0$，以及每个 $0\le x<r_1$，有 $K_{x,a}[V]\ge0$。
3. 若根全单且 $b_1[V]=0$，只要求
$$
               \liminf_{x\uparrow r_1}(r_1-x)^2 K_{x,\mathbf1}[V]\ge0 .
$$

**第一项推出第二项。** 先设 $D$ 的非对角元严格负、行和严格正、根全单。取 $\ell=Da\ge0$。记 $\sigma=x/\alpha-t^2 a^{\mathsf T}D a$，则
$$
           A_t^{-1}=
              \begin{pmatrix}
                1/\sigma&-t\ell^{\mathsf T}/\sigma\\
                -t\ell/\sigma&D+t^2\ell\ell^{\mathsf T}/\sigma
              \end{pmatrix}.
$$
对每个固定 $0<x<r_1$，充分小的正 $t$ 保留全部前提。在 $t=0$，直和公式给 $E_1[\widehat V]=0$，故由 (2) 得 $K_{x,a}[V]\ge0$。式 (1) 在不穿根的参数上连续，故 $x=0$ 也成立。一般参数先以严格参数逼近，保持 $\ell$ 固定，用相应的 $a=A\ell$。单根的稠密性由判别式非恒零即可，互异方差的独立行给出非零例子。

**第二项推出第三项** 直接取 $a=\mathbf1$。

**第三项推出第一项。** 此时 $g_{\mathbf1}=F'/F$，
$L_{\mathbf1,V}=g_V+2z g_V'$，后式由共同位移微分得到。$b_1[V]=0$ 时，$g_V$ 及 $g_V'$ 在 $-r_1$ 正则。又
$$
       -\partial_{VV^{\mathsf T}}g_{\mathbf1}(z)
            =\sum_j\frac{h_j[V]}{(z+r_j)^2} .
$$
故第三项的极限即 $h_1[V]=E_1[V]$。对一般 $V$ 减去 $b_1[V]\mathbf1$，余项不变。第一项与首根切向比较等价，见[公共高斯流的两条结论](flow.md#两条结论)。

## 零处的一个后果

记 $p(A)=\operatorname{per}_\alpha A$，$M=\nabla\log p(A)$，按有向元独立微分后取对称值。此处的 $M$ 是矩阵。记
$$
            Q_A(V)=\frac{(M V)(M V)^{\mathsf T}}\alpha
                            -\partial_{VV^{\mathsf T}} M .
$$
则
$$
                 \boxed{\qquad
                  \alpha K_{0,a}[V]=a^{\mathsf T}Q_A(V)\mathbf1 .
                 \qquad}                                             \tag{3}
$$
事实上在零位移处，以高斯分部或 Wick 配对可得
$g_a(0)=a^{\mathsf T}M\mathbf1/\alpha$ 和 $L_{a,V}(0)=a^{\mathsf T} M V/\alpha$。直接代入 (1) 即证。

因此若上述等价条件成立，则对任意实对称正定逆 $M$ 矩阵 $A$、任意 $u,v\ge0$ 和任意**有符号**的 $V$，都有
$$
                          (Au)^{\mathsf T} Q_A(V)(Av)\ge0 .           \tag{4}
$$
这里已不要求 $A^{-1}\mathbf1\ge0$。先取 $u>0$，对 $A$ 作正对角合同 $A\mapsto T A T$ 使 $T Au=\mathbf1$，同时取 $a=T A v$ 和方向 $T V$。因积和式在合同下只乘固定正常数，(3) 的右侧即 (4) 的左侧。最后由连续性取 $u\ge0$。这一必要条件比两个非负方向取相同列时的[有符号径向上界](../infrared/radial-sign.md#积和式的逆导数)还多一个混合选择。

## 对两键下界的含义

若 (4) 普遍成立，则对所有有限零场铁磁球面图、任意非负权 $u,v$ 和实权 $w$，有
$$
   \operatorname{Cov}(s_u\cdot s_v,|s_w|^2)
          \le\frac{2}{N}\langle s_u\cdot s_w\rangle
                           \langle s_v\cdot s_w\rangle ,
          \qquad s_u=\sum u_i s_i .                                  \tag{5}
$$
事实上在[积和式余子式 (2)](cubic/minor.md#抵消自由高斯项)中，将两个相同方向的余量按 $\frac14$ 的平方差公式极化。等式部分对任意实权成立，右侧变为 $(Au)^{\mathsf T}Q_A(Aw)(Av)$，而左侧是重权高斯版 (5) 右端减左端再除以四。由 (4)，余量非负。每点的重复标记用[克隆和固定半径极限](cubic/minor.md#固定半径极限)处理即可。

记 $C_{ij}=s_i\cdot s_j,\ g_{ij}=\langle C_{ij}\rangle$。按 $w$ 作二次型，(5) 给出
$$
       \left(
         \frac{g_{ai}g_{bj}+g_{aj}g_{bi}}N
                        -\operatorname{Cov}(C_{ab},C_{ij})
       \right)_{ij}\succeq0 .
$$
由于 $C_{ii}=1$，取 $c,d$ 两点的二阶主子式，得到
$$
 \boxed{\quad
    \frac{(\sqrt{g_{ac}g_{bd}}-\sqrt{g_{ad}g_{bc}})^2}{N}
        \le\operatorname{Cov}(C_{ab},C_{cd})
        \le\frac{(\sqrt{g_{ac}g_{bd}}+\sqrt{g_{ad}g_{bc}})^2}{N}.
 \quad}                                                              \tag{6}
$$
故首根切向半正定若为真，其推论还包括两键全图正关联。这个加强的下端结论用到了任意图上加入一枚独立小根后的切向判据，仅对一张特定协方差矩阵证明 $E_1\succeq0$ 不足以推出 (6)。

## 虚场下的等价读法

取 $x>0$。把窗口 $\mathbf1$ 改为 $U=\mathbf1+s a$，仍以 $z=|y|^2/2$，即第 $k$ 行位移为 $U_k y$。所有式中按固定 $U$ 对 $A$ 求导。在 $z=-x$ 处定义
$$
             T_U(V;x)=\partial_{VV^{\mathsf T}}\log F_U
                                       +x\,g_{U,V}^2 .
$$
其中 $\nabla_V\log F_U=y g_{U,V}$，记号的第二个下标是加在位移上的方向。则
$$
          \left.\frac{d}{ds} T_{\mathbf1+s a}(V;x)\right|_{s=0}
                      =2x K_{x,a}[V] .                               \tag{7}
$$
因为 $\partial_s\log F_U|_0=2z g_a$，$\partial_s g_{U,V}|_0=L_{a,V}$。同样由高斯协方差微分，
$$
       T_U(V;x)=\left.\tfrac12\operatorname{tr}
                                 \nabla_V^2\log F_U\right|_{z=-x}.
$$
确实 $\nabla_V\log F_U$ 的双线性模平方为 $2z g_{U,V}^2$。将 $U=Au,\ V=Aw$，给标记高斯加外场 $\mathrm i\sqrt{2x}\,u$。完成平方后，$T_U$ 等于 $X_w$ 的协方差迹减去自由高斯的同一迹，再除以二。因而第二项等价条件正是在首根之前给虚场方向增加非负实权时，任意有符号读数的协方差迹一阶不减。这里的协方差用双线性延拓，未预设该复权下存在概率律。

对于 $a=\mathbf1$，还有全区间公式
$$
 K_{x,\mathbf1}[V]=
   \sum_i\frac{(\alpha+1)r_i-(\alpha-1)x}{(r_i-x)^3}b_i[V]^2
             +\sum_i\frac{E_i[V]}{(r_i-x)^2}.                         \tag{8}
$$
事实上 $K_{x,\mathbf1}=\partial_x T_{\mathbf1}$。用[谱分式 (2)](../infrared/spectral-residue.md#一阶极点)化为
$$
 T_{\mathbf1}(V;x)=
     \sum_i\left(\frac{\alpha}{r_i-x}
                +\frac{x}{(r_i-x)^2}\right)b_i[V]^2
                    +\sum_i\frac{E_i[V]}{r_i-x}
$$
后微分即可。故[树形协方差](flow.md)和[弱相互作用](path-flow.md)的全部前缀正性，都给出 $K_{x,\mathbf1}\succeq0$ 于整个首根前区间。对一般 $a$，(8) 未给出符号。
