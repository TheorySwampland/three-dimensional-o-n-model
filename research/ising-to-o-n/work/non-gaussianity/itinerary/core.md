# 两头的指数时间和面端之间的中段

**研究推导，待复核。** 采用[最后一段](excursion.md)的条件和记号。普通桥两端为 $h,h$，只保留真实步列触面。在任一时空占用聚点，这个条件等价于 $m_U\ne0$。事实上未触面时每个 $U$ 内紧支测试的读数均为零，反向由[横越低尾](../scalar/sweep.md#结论)依次取定势、格距与场极限、再增加势得到。仍允许先给任意固定普通桥表 $\Gamma$ 并作随格距而变的 $[0,1]$ 筛选。写
$$
    b_-=\inf\operatorname{supp}m_U,\qquad b_+=\sup\operatorname{supp}m_U,
    \qquad
    A=L_{0,b_-}(a),\quad M=L_{b_-,b_+}(a),\quad B=L_{b_+,T_0}(a).
$$
这些量只在触面部分使用。$M$ 计入两次分界之间在 $D$ 所用的 $a$ 时间，并不计入 $U$ 的时间。

## 结论

用 $\mathbb E_*$ 表这份未归一触面极限。对任意 $w\in C_c^\infty(U)$ 非负，$\rho,\lambda\ge0$，有
$$
  \boxed{\qquad
       \mathbb E_*e^{-\lambda(A+B)-\rho M-L(w)}
          =\frac1{(1+\lambda)^2}
             \lim\int F_{\rho a+w}^q(e_\epsilon,e_\epsilon)
                                      \,d\Pi_\Gamma^{\rm 筛选}.
             \qquad}                                                 \tag{1}
$$
故两头的 $a$ 时间和为两个独立单位指数之和的分布，且与 $(M,L|_U)$ 独立。中段的这两份读数等于用两面端开的整桥的相应读数。在 $N\ge4$ 时有更强的
$$
   \boxed{\qquad
     \mathbb E_*e^{-\lambda A-\mu B-\rho M-L(w)}
          =\frac{\mathbb E_* e^{-\rho M-L(w)}}
                            {(1+\lambda)(1+\mu)}\qquad(\lambda,\mu\ge0).
             \qquad}                                                 \tag{2}
$$
在 $N=3$ 时下面的两横色法只能取相同的外段参数；空表下两头时间本身的联合律另可从[两头首离](pair.md)得到。本页不把中段在 $U$ 的时间或轨迹直接认成布朗律。

## 一枚内势留在中间

给任意非负光滑紧支 $V$，$\lambda\ge0$。以下用 $\eta(ds,a)=\int a(x)\eta(ds,dx)$，记 $H_s=L_{0,s}(a)$，$H=H_{T_0}$。有
$$
 \begin{aligned}
 &(1+\lambda)^2\mathbb E_*
        \int_{s<b_-,\,r>b_+}
            e^{-\lambda(H_s+H-H_r)-L_{s,r}(V)}
                               \eta(ds,a)\eta(dr,a)\\
 &\hspace{35mm}
       =\mathbb E_*e^{-L(V)} .                                      \tag{3}
 \end{aligned}
$$
在 $N\ge4$ 时可将 $H-H_r$ 的系数改为 $\mu$ 并把外因子改成 $(1+\lambda)(1+\mu)$。

先用[两次切换 (6)](../scalar/renewal.md#两次切换只用两根横色)，两枚时间测试都取 $a$，外段用 $W=u_n+\lambda a$，中段用 $V$。两次序相等。在该式右边反读路径，再用[一次切换 (4)](../scalar/renewal.md#一次切换的有限势计算)，把最后一段和末窗 $f_\epsilon+\alpha p_\epsilon W$ 合并消去。于是左端的桥首末都用 $f_\epsilon+\alpha p_\epsilon W$ 时，右端为 $\alpha^2 F_V^q(pa,pa)=F_V^q(h,h)$，误差按约定趋零。这里先用 $p_\epsilon$，它在 $a$ 的支撑上一致趋于 $p$。该处使用变动端窗所需的矩界均由[面窗能量和固定标签](../scalar/damped.md#绝对矩的半径)一致控制。

去掉两头的 $e_\epsilon$ 时，只能压低相应一段。因此补充一次平方估计。对非负端 $d,e$，记 $Z^q_{de}(W,V)$ 为不带外因子的上述两切口积分，切口有固定次序。在两横色删圈后
$$
    \mathcal E^q_{W,V}\big[Y_dY_e D_{YZ}(a)^2\big]
                     \ \ge\ 2 Z^q_{de}(W,V).
$$
这里 $Y$ 用 $W$，$Z$ 用 $V$。两枚切口连接成独立圈时是非负的另一项；其余两种配对各恰给上述积分。$d=e_\epsilon$ 时，$Y_d$ 的二阶积分由[双面端压低 (3)](excursion.md#面端的衰减)趋零。$Y_e D_{YZ}(a)^2$ 的二阶积分可删去全部衰减，按同一固定阶横色矩控制，即使 $e=e_\epsilon$ 也一致有界。对每张 $q$ 先用 Cauchy，再对表积分。因此这一项消失。反读处理另一端。$L^1$ 趋零的体窗误差如[一次切换](excursion.md#一次切换后只压后段)处理。由此可将两端都换成 $(1+\lambda)h$。

传到聚点后送 $n\to\infty$。两头的 $u_n$ 因子恰保留 $s$ 前、$r$ 后都无 $U$ 占用。为单独留下触面，用中段势 $V$ 和 $V+u_j$ 的两式作差，再送 $j\to\infty$。未触面部分相消，触面时剩下的 $U$ 质量全部在中间，故正好得到 (3)。

## 用第三根横色把两头分开

在 $N\ge4$ 另取横色 $P$。外段两份势分别为 $W_-=u_n+\lambda a$、$W_+=u_n+\mu a$，中间仍用 $V$。用
$$
     Y_g D_{YZ}(a)D_{ZP}(a)
        \left(t^{-1}D_{XP}(W_+)-\alpha P_{p_\epsilon W_+}\right)
$$
在三种横色各按相应势删圈后的联合平均中读。对最后的括号用[带势平方相消](../scalar/damped.md#负轴)；其余张量和磁端的平方去掉横向衰减后以固定高矩控制。于是平均趋零，仍按表取绝对误差。$g$ 允许取 $f_\epsilon+\alpha p_\epsilon W_-$，用有界能量的非负包络。

三种横色各有两根腿，只有规定次序。$P$ 段上积分 $W_+$ 的标记，贡献 $1-e^{-L_{r,T_0}(W_+)}$。余下后段无势且终窗为 $f_\epsilon$ 的两切口项，用
$Y_gD_{YZ}(a)(t^{-1}D_{XZ}(a)-\alpha Z_{p_\epsilon a})$
的同一估计。故得到两切口左端末窗 $f_\epsilon+\alpha p_\epsilon W_+$，右端为一切口、末窗 $\alpha p_\epsilon a$。反读并从 $g$ 消去 $W_-$，即得上节固定 $V$ 的结论。去掉面窗时用
$\mathcal E^q[Y_d D_{YZ}(a) D_{ZP}(a)P_e]$
的唯一配对和同一平方估计。因此 (3) 确有两个独立参数。

## 读出中段

取 $V=\rho a+w$。记 $J(x,y,z)=\mathbb E_*e^{-xA-yM-zB-L(w)}$。在 (3) 中令两头参数为 $\lambda,\mu$，三分量时令其相同。先都与 $\rho$ 不同，按相应的 $a$ 时间积分左边，得
$$
 \begin{aligned}
  &J(\rho,\rho,\rho)-J(\lambda,\rho,\rho)-J(\rho,\rho,\mu)
                                     +J(\lambda,\rho,\mu)\\
       &\qquad=\frac{(\lambda-\rho)(\mu-\rho)}
                         {(1+\lambda)(1+\mu)}J(\rho,\rho,\rho).
 \end{aligned}
$$
由[最后一段 (1)](excursion.md#只由占用确定的分段)和反读，
$$
  J(\lambda,\rho,\rho)=\frac{1+\rho}{1+\lambda}J(\rho,\rho,\rho),
   \qquad
  J(\rho,\rho,\mu)=\frac{1+\rho}{1+\mu}J(\rho,\rho,\rho).
$$
代入再用[两面端 (7)](excursion.md#把末端移到面)，即得 (1)、(2)，相等的参数取连续极限即可。任意多个 $U$ 窗联合检验仍只需对其正线性组合作上述计算。
