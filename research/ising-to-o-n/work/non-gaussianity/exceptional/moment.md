# 历史矩和磁密度具有同一个首项

**研究推导，待复核。** 取[删除历史](history.md)的条件和记号。设
$$
      m=N-d+1,\qquad D(Y)=\frac{d\nu_u}{d\mathcal G_u}(Y),
              \qquad 1\le d\le N-2,\quad 0<u<c .
$$
则对 $1\le r\le m-1$，
$$
  \boxed{\quad
     \mathbb E[L^r\mid Y]-\mathbb E L^r
       =(-1)^r r!\frac{\binom N{m-r}\binom{m-1}r}{\binom Nm}
                         \frac{D(Y)-1}{u^r}
                       +O_v(u^{m+1-r}) .
       \quad}                                                        \tag{1}
$$
误差为本质上确界，常数与磁窗及读数无关。例如
$$
          \mathbb E[L\mid Y]-\mathbb E L
             = -\frac{m(m-1)}d\,\frac{D(Y)-1}u+O_v(u^m) .
$$
因 $D=1+O_v(u^m)$，在单轴磁场下，总删量条件均值与无条件均值的差至多为 $O_v(u^{N-1})$。在牛顿平台和非零 $v$ 下，$\mathbb E L$ 本身为正的一阶量。事实上用[指定删除圈 (3)](history.md#指定已删除的圈)取一枚、$b_1(x)=x$，再用二次项控制 Taylor 余项，有
$$
   \mathbb E L = \tfrac N2\,u \lim_R\int\ell(\tau)^2\,
                         \frac{B(\mathbf1-\tau)}{B(\mathbf1)}
                               \mathcal L(d\tau)+O_v(u^2)
               =\tfrac N2\,u\,\mathbb E D_{11-22}(v)^2+O_v(u^2) .
$$
末式用两色真空展开，正性也见[高斯平方部分](../frequency/residual.md#等式)。

## 对历史权补齐特征值

取复数 $|z|\le u$，置
$$
    J(z;F)=\mathbb E[e^{zL}F(Y)],\qquad
    P_n=N\big(z^n-(z-u)^n+(-u)^n\big),\quad n\ge1 .
$$
在[历史权公式 (4)](history.md#指定已删除的圈)中，其单圈权恰为
$\Psi(x)=\tfrac12\sum_{n\ge2}P_n x^n/n!$，且 $P_1=0$。
引入
$$
 \begin{aligned}
     H(t)&=(1+ut)^{-d}
                \exp\left(-\sum_{n\ge1}\frac{P_n t^n}n\right)
        =(1+ut)^{m-1}
                    \left(\frac{1-zt}{1+(u-z)t}\right)^N,\\
     C(z,u)&=[t^m]H(t)
         =\sum_{r=0}^{m-1}(-1)^{m-r}
                    \binom N{m-r}\binom{m-1}r u^{m-r}z^r .
 \end{aligned}                                                       \tag{2}
$$
最后的展开可先将括号写成 $1-ut/(1+ut-zt)$。选择分子 $ut$ 共 $j$ 次，再从分母选 $z^r$。若 $j+r\le m-1$，余下 $(1+ut)^{m-1-j-r}$ 的次数不够，只剩 $j+r=m$。

取前 $d$ 个特征值都是 $-u$ 的对角矩阵 $T$，令后 $m-1$ 个特征值 $\lambda_i$ 满足
$$
                  \prod_i(1-\lambda_i t)
                         =\sum_{j=0}^{m-1}t^j[t^j]H(t) .
$$
允许补零。由 $|z|\le u$ 及齐次性，全部 $\lambda_i=O_N(u)$。比较 $\log\det(I-tT)$ 与上式得
$$
      \operatorname{tr}T^n=P_n\quad(n<m),\qquad
                   P_m-\operatorname{tr}T^m=-m C(z,u).
$$
特别 $T$ 无迹。这里用复张量只在有绝对上界的极限级数中做比较，不需要把它当作删除历史的概率倾斜。

## 只剩一圈一次不匹配

对固定 $F=P^2$、$P$ 实磁多项式，沿共同聚点令
$$
          A_u(F)=\lim_R\frac1{2m!}\int \ell(\tau)^m
                   \frac{B(p)}{B(\mathbf1)}\,
                     \nu_{R,u}^p(F)\mathcal L(d\tau),\qquad
                                      p=\mathbf1-\tau .
$$
将 $J(z;F)$ 与[同势张量](density.md#先读被动圈)的展开相减，有
$$
       J(z;F)-M(T)\mathcal G_u(F)
          = -m C(z,u) A_u(F) + O_v(u^{m+1})\mathcal G_u(F).          \tag{3}
$$
确实两个展开在给定圈表后使用完全相同的 $\nu_{R,u}^p(F)\ge0$。空表相消，一圈取 $m$ 次给主项。其余的差中被动圈次数之和至少为 $m+1$，绝对系数逐圈用 $\tfrac{C_N}2(C_N u)^n/n!$ 上控即可。具体可先将 $u$ 提高到固定小数 $b_1$，整体拿出 $(u/b_1)^{m+1}$。取 $C_N b_1$ 远小于[正对照张量](density.md#两份同势张量)的 $b$，按相邻偶次比较，每圈的上界至多是 $\psi_{T_+}$，因为每圈至少二次。此时 $T_+$ 的活跃系数**仍是 $-u$**。所有非空表求和的上界不超过 $M(T_+)\mathcal G_u(F)$，给出 (3)，常数与 $P$ 无关。同样有 $0\le A_u(F)\le C_v\mathcal G_u(F)$。

将 (3) 减去 $F=1$ 时的式子乘上 $\mathcal G_u(F)$，未知的 $M(T)$ 消去。再与 $z=0$ 时的式子合用，因 $C(0,u)=(-1)^m\binom Nm u^m$，得到
$$
       J(z;F)-J(z;1)\mathcal G_u(F)
         =\frac{C(z,u)}{C(0,u)}
                 \big(\nu_u(F)-\mathcal G_u(F)\big)
                         + O_v(u^{m+1})\mathcal G_u(F).              \tag{4}
$$
式中两边的显式项均解析，不需把选择的根作解析编号。对圆 $|z|=u$ 用 Cauchy，逐阶取 $r$ 次导数。误差变成常数乘 $u^{m+1-r}\mathcal G_u(F)$，故由[条件指数矩](history.md#在给定磁场后估计总量)和多项式稠密性，式子可换到任意磁事件。关于 $\mathcal G_u$ 写密度，左边就变为 $D\,\mathbb E[L^r\mid Y]-\mathbb E L^r$，右边用 (2)。再用 $D-1=O_v(u^m)$ 及 $\mathbb E L^r=O_v(u)$，得到 (1)。

这里并未把所有历史矩都延到该精度。$r=m-1$ 时主项已可能与无条件矩同阶，补齐特征值并没有消去这项。
