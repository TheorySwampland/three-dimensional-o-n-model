# 两键混合矩阵在割点处的精确拼接

取整数 $N\ge2$ 和有限连通零场铁磁单位球面图。用 $C_{ij}=s_i\cdot s_j,\ g_{ij}=\langle C_{ij}\rangle$。连通只看正强度边，故 $g_{ij}>0$。取互异的 $p,q$，不要求它们原来相邻。定义
$$
 \begin{gathered}
     g=g_{pq},\qquad
     T_{pq}(i,j)=
         \frac{g_{pi}g_{qj}+g_{pj}g_{qi}
                       -N\operatorname{Cov}(C_{pq},C_{ij})}{g},\\
     \delta_p(i)=T_{pq}(p,i)-2g_{pi},\qquad
     \delta_q(i)=T_{pq}(q,i)-2g_{qi},\qquad
     e=\delta_p(q)=\delta_q(p),\\
     \kappa=g-\frac{e}{N-1},\qquad
        \lambda=e/2-\kappa,\qquad
        r=\frac{2(N-1)}{N+1}.
 \end{gathered}                                                        \tag{1}
$$
以矩阵 $T_{pq}$ 作 Gram 矩阵，并添加两个向量，它们与原向量的内积分列为 $\delta_p,\delta_q$，其自身的 Gram 矩阵规定为
$$
           r\begin{pmatrix}1&\lambda\\\lambda&1\end{pmatrix}.
$$
称得到的实对称矩阵为 $\widehat T_{pq}$。这些规定都是矩阵元定义，不预设 Gram 实现存在。由定义 $T_{pq}(p,p)=T_{pq}(q,q)=2$，$\delta_p(p)=\delta_q(q)=0$。

[有限环反例](cubic/xy-cycle.md)说明 $N=2$ 时即使未增广正性也不能在所有图上成立。本页的拼接及化约不以全图正性为前提。

## 结论

1. 对每个指定点对要求 $\widehat T_{pq}\succeq0$ 的图类在单点粘合下封闭。
2. 任意正强度的单边、以及[充分弱的任意有限图](direct.md)满足这一条件。因此每个块各自充分弱，桥边强度任意的有限图也满足。块间的拼接次数不影响各块自己的小量阈值。
3. 若只假设所有有限图的 $T_{pq}\succeq0$，就已能推出所有有限图的 $\widehat T_{pq}\succeq0$。实际上对于一个指定点对，只须在该图上给两端各接一条任意强的悬边，对新端点用未增广条件。

$T_{pq}\succeq0$ 等价于[逆二点函数的导数条件 (1)](direct.md#结论)，并推出该文的定量两键夹逼。因此本页把普遍的矩阵条件化约为只在没有割点的图上证明增广条件。一般无割点强耦合图仍然开放。

## 一个割点

设两图 $A,B$ 只交于 $x$，$p\in A\setminus\{x\},\ q\in B\setminus\{x\}$。分别以 $(p,x)$ 和 $(x,q)$ 为两边的指定点对，在相应量上加下标 $A,B$。同侧矩阵保持不变，
$$
             T_{pq}|_A=T_A,\qquad T_{pq}|_B=T_B .
$$
确实 $g=g_A g_B$，在给定左侧时 $s_q$ 的条件均值为 $g_B s_x$，左侧的协方差因此只乘 $g_B$。跨侧有
$$
 \boxed{\qquad
      T_{pq}(i,j)=\tfrac12 T_A(i,x)T_B(x,j)
                   -r^{-1}\delta_{A,x}(i)\delta_{B,x}(j)
       \qquad(i\in A,\ j\in B).
 \qquad}                                                            \tag{2}
$$

为证 (2)，把左侧自旋先替为 $v=s_i-g_{ix}s_x$，右侧替为 $w=s_j-g_{jx}s_x$，对 $T$ 按指标线性延拓。给定 $s_x=u$，两侧独立且 $v,w$ 的均值为零。按保持 $u$ 的正交对称性，
$$
  \mathbb E[s_p v^{\mathsf T}\mid s_x=u]
       =a_A uu^{\mathsf T}+b_A(I-uu^{\mathsf T})
$$
并在右侧类似定义 $a_B,b_B$。这些系数不依赖于 $u$。于是
$$
    T_A(v,x)=\frac{(N-1)(b_A-a_A)}{g_A},\qquad
    T_{pq}(v,w)=-\frac{(N-1)(b_A-a_A)(b_B-a_B)}{g_A g_B}.
$$
后一式用到
$\mathbb E[C_{pq}(v\cdot w)]=a_Aa_B+(N-1)b_A b_B$。
因 $T_A(v,x)=\delta_{A,x}(i)$，且 $1/r=1/2+1/(N-1)$，还原两个被减掉的分量即得 (2)。

## 附加向量的粘合

设两边的增广矩阵都有 Gram 实现。将两份代表 $x$ 的原向量认同，把 $x$ 的两份附加向量按**反号**认同。因为原向量和附加向量正交，模平方分别为 $2,r$，这两项要求可以同时满足。将两边其余的正交补放成互相正交。对任一跨侧向量对，其内积正是按这两个公共方向得到的配对。对原有顶点，由 (2) 配对正确。

保留 $p,q$ 的两根附加向量，分别记为 $Z_p,Z_q$。对 $i\in A$，新配对为
$$
    \langle i,Z_q\rangle=\tfrac12 T_A(i,x)e_B
                                            -\lambda_B\delta_{A,x}(i).
$$
这里 $i$ 代表原 Gram 向量。用
$\lambda_B=e_B/r-g_B$ 及 $T_B(x,q)=2g_B+e_B$，该式由 (2) 正是 $T_{pq}(i,q)-2g_{iq}$。另一侧同理。

为核对最后两根附加向量之间的内积，注意
$$
  g\kappa=\frac{N\langle C_{pq}^2\rangle-1}{N-1}.
$$
右侧沿割点相乘。事实上给定 $s_x=u$ 后，
$\mathbb E[s_p s_p^{\mathsf T}-I/N\mid u]=g_A\kappa_A (uu^{\mathsf T}-I/N)$，分量由与 $uu^{\mathsf T}$ 收缩得到，右侧同理，再用条件独立。因此 $\kappa=\kappa_A\kappa_B$。代入 (1) 可见
$$
               r\lambda=\tfrac12 e_A e_B-r\lambda_A\lambda_B ,
$$
恰为公共方向配对所得。

若 $p,q$ 同在 $A$，则附加的 $B$ 侧只需将点 $j$ 的向量取为 $g_{xj}$ 倍的 $x$ 向量。对跨侧项用条件均值，对 $B$ 内部的 $C_{ij}$ 用其给定 $x$ 的均值不依赖于方向，即得此结论。附加向量的读数也相应线性延拓。这包括指定点之一就是割点的情形。故单点粘合的封闭性得证。

## 单边

只取一条边，强度 $J>0$，令 $g=g(J)$。原 Gram 部分的非对角元为 $2g+e$，两根附加向量与原向量之间的交叉块为
$\left(\begin{smallmatrix}0&e\\ e&0\end{smallmatrix}\right)$。
按对称和反对称方向分解，两份二阶行列式分别为
$$
 r(1\pm\lambda)\big(2\pm(2g+e)\big)-e^2
                 =2r\big[1-g\kappa\ \pm N(g-\kappa)\big] .
$$
由球面边缘密度 $(1-t^2)^{(N-3)/2}e^{Jt}$ 对 $t=C_{pq}$ 分部，
$$
   g'=1-g^2-\frac{N-1}{J}g,\qquad
                   g\kappa=1-\frac{Ng}{J}.
$$
有
$$
             0<N g-J(1-g^2)<g^2 .                                   \tag{3}
$$
事实上 $g=J/N-J^3/(N^2(N+2))+O(J^5)$，故两边严格不等式在零附近成立。令 $A=J(1-g^2)-N g$。在 $A=0$ 处，$g'=g/J$，$A'=-2g^2<0$。在 $A+g^2=0$ 处，$g'=g(1-g)/J$，因而
$(A+g^2)'=(N+1)g(1-g)^2/(N-g)>0$。所以两个界都不能首次失效。

由 (3)，$0<N(g-\kappa)<1-g\kappa$。两行列式严格正，两矩阵在 $J\downarrow0$ 时均趋于正定，故任意有限正强度的单边均满足增广严格正定。

## 弱耦合块

按[弱耦合逆矩阵估计 (2)](direct.md#结论)，记 $I$ 为所有正权简单 $p$ 到 $q$ 路径的点并，$Y=Y^{pq}$。在 $I$ 上，
$$
      Y=\operatorname{diag}(\sqrt{t_i})\,(I_{\rm mat}+O(\epsilon))\,
                          \operatorname{diag}(\sqrt{t_i})
$$
其中 $I_{\rm mat}$ 为单位阵，误差按算子范数，图的阶数固定。$I$ 外的行列为零。另有
$$
           t_p=t_q=2g(1+O(\epsilon)).
$$
确实 $g$ 的每个非常数 Taylor 项必须含一条简单 $p$ 到 $q$ 路径，恰为该路的项系数为 $N^{-|\gamma|}$，其余项至少多一个因子。用前述弱耦合估计的绝对收敛论证即得相对误差。

设 $G=(g_{ij})$，则 $T=T_{pq}=G Y G/g$。$G_{\cdot p}$ 属于 $T$ 的值域，因为 $p\in I$，该值域恰为 $G$ 在 $I$ 上各列张成的空间。因此
$\delta_p=T_{\cdot p}-2G_{\cdot p}$ 也在该值域中。对 $T$ 的 Moore–Penrose 逆 $T^+$ 有
$$
       \delta_p^{\mathsf T} T^+\delta_p
                  =-2+4g\, (Y_{II}^{-1})_{pp}=O(\epsilon).
$$
第一步用 $T_{pp}=2$，并由 $G_{\cdot I}$ 的满列秩得
$G_{\cdot I}^{\mathsf T}T^+G_{\cdot I}=gY_{II}^{-1}$。$q$ 同样成立。于是 $e=O(\sqrt\epsilon)$，这是用 $\delta_p(q)$ 与 $T_{qq}=2$ 的 Cauchy 界。又 $g=O(\epsilon)$，从而 $\lambda=O(\sqrt\epsilon)$。增广矩阵对 $T$ 取广义 Schur 补，只从一块趋于 $rI_{\rm mat}$ 的二阶矩阵中减去 $O(\epsilon)$，故充分弱时成立。对有限个点对统一选取参数即可。

## 两条悬边恢复增广条件

给 $p,q$ 各接一条强度 $J$ 的新边，远端记为 $p',q'$。下标 $J$ 表示单边读数，记 $t_J=2g_J+e_J$，由 (3) 知 $e_J>0$。假定扩图在指定点对 $p',q'$ 上的**未增广**矩阵半正定，取其 Gram 实现。保留原图各点向量，再取两根向量
$$
        Z_p^{(J)}=-\frac r{e_J}\left(p'-\frac{t_J}{2}p\right),
        \qquad
        Z_q^{(J)}=-\frac r{e_J}\left(q'-\frac{t_J}{2}q\right).
$$
两次用 (2) 可见，原图各点间的矩阵正是 $T_{pq}$，它们与这两根向量的内积分列为 $\delta_p,\delta_q$。两根向量之间的内积恰为 $r\lambda$。具体地，先接 $p'$ 时有
$\delta^{\rm new}_q(p')=t_J e/2-\lambda e_J$，再接 $q'$ 时应用 (2) 即得。这里 $\delta_q^{\rm new}$ 用点对 $p',q$ 计算。

两根向量的模平方都是 $r^2(2-t_J^2/2)/e_J^2$，当 $J\to\infty$ 时趋于 $r$。事实上若 $h=1-g_J$，由单边密度可得
$$
      \operatorname{Var}(C)=\frac{2h^2}{N-1}+o(h^2),\qquad
      t_J=2-\frac{N+1}{N-1}h^2+o(h^2),\qquad e_J=2h+O(h^2).
$$
第一式只须将 $J(1-C)$ 的前两阶矩传到形状 $(N-1)/2$、率一的 Gamma 律。原积分在 $C<0$ 的贡献指数小，在 $C\ge0$ 换元后由 Gamma 密度乘常数支配。后两式由 $t_J=(1+g_J^2-N\operatorname{Var}(C))/g_J$ 得到。于是沿任意上述假设成立且 $J\to\infty$ 的序列取极限，就恢复原图的全部增广矩阵正性。

## 等价的二点端部修正

增广条件还等价于对[逆矩阵导数](direct.md#结论)的一个局部加强。令 $E=(e_p,e_q)$ 为两个坐标列合成的矩阵，则
$$
 \boxed{\qquad
   \widehat T_{pq}\succeq0\quad\Longleftrightarrow\quad
      Y^{pq}\succeq
       \frac{g(N+1)}{N^2-g^2}\,
                     E\begin{pmatrix}N&-g\\-g&N\end{pmatrix}E^{\mathsf T}.
 \qquad}                                                             \tag{7}
$$
事实上从两列附加向量各减去对应的原向量，按同样规则作行变换，增广矩阵成为
$$
       \begin{pmatrix}
         G Y^{pq}G/g & -2G E\\
         -2E^{\mathsf T}G &\dfrac4{N+1}\begin{pmatrix}N&g\\g&N\end{pmatrix}
       \end{pmatrix}.
$$
对右下角取 Schur 补并约去 $G$ 即得 (7)。由此也可以直接得到充分弱的情形，因为两个端点处 $Y^{pq}$ 的主项都是 $2g$，而 (7) 的相应对角主项为 $(1+1/N)g$。
