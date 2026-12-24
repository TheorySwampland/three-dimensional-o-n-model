# 四点对边与一条一次边

研究推导，待复核。固定 $n=N\ge2$，两份独立球面先验。每对点记 $x,y$ 为两份内积，$S=x+y$，$A=x-y$。在四点 $1,2,3,4$ 考察
$$
         I=\mathbb E_0\left[A_{13} A_{24} S_{12}
                            B_{23} C_{34} D_{41}\right].
$$
其中 $B,C,D$ 分别为作用于该对端点的普通双副本核。下文证明 $I\ge0$，允许这三条边各自取以下任意项及其任意有限次串联和非负和。

* 任意非负整数幂 $S^m$。
* 任意有限零场铁磁两端图的两份乘积 $K(x)K(y)$，内点只属于该段。

四点上的两条标记为对边。若普通三段各为非零幂，这张展开图含完整的 $K_4$，不在[两端串并联](jack.md)之内。这里允许其中任意多份因子的次数无界，但对第 $12$ 段仍要求一次。若其它三段已按实际耦合求和，该结论给双副本未归一化两负号积分对第 $12$ 条耦合在零处的一阶系数。它不直接给出添加这条边后任意强度上的整个正性，[原单元的四点定理](../../../ising-to-o-n/work/dimer-hit/cubic/tetrahedron.md)则已处理了四条交叉边均为普通物理单边的情形。

## 低阶读数的两个条件

记 $H_{ij}=\int H(x,y)P_i^{(n)}(x)P_j^{(n)}(y)\,d\omega_n(x)d\omega_n(y)$。它们关于 $i,j$ 对称。只取 $n\ge3$，将用到下列两个条件。

* 偶次部分，$x_H=H_{20}/H_{00},\ y_H=H_{11}/H_{00}$ 满足
  $$
                  0\le x_H\le y_H\le\psi(x_H),\qquad
                \psi(x)=\frac{2\sqrt x+(n-2)x}n .                   \tag{1}
  $$
* 奇次部分，$t_H=H_{30}/H_{10},\ u_H=H_{21}/H_{10}$ 满足
  $$
          0\le u_H\le1,\quad t_H\ge0,\quad
          t_H\ge f(u_H),\qquad
          f(u)=u-\frac2n(1-u)+\frac{n+2}{n^2}(1-u)^2 .               \tag{2}
  $$

只在相应分母正时要求，分母为零的部分涉及的读数全零。

对 $K(x)K(y)$，使用[任意图上的二次球谐下界](harmonic.md)的记号，$x_H=q,\ y_H=g^2$，故 (1) 成立。$u_H=q,\ t_H=h_3/g$。先取单幂 $K=(1+x)^k,\ k\ge1$，则
$$
         h_1=\frac{k}{k+n-1},\qquad
         \frac{h_2}{h_1}=\frac{k-1}{k+n},\qquad
         \frac{h_3}{h_1}=\frac{(k-1)(k-2)}{(k+n)(k+n+1)}
$$
由[单幂球谐积分](../../../ising-to-o-n/work/continuity/series.md#球谐商的另一侧比较)得到。直接代入，
$$
    \frac{2+nt_H}{n+2}-u_H-\frac{(1-u_H)^2}{n}
       =\frac{n(2k+n-1)((n-3)k+(n-1)^2)}
                    {(k+n)^2(k+n-1)^2(k+n+1)}\ge0 .
$$
左边非负即 $t_H\ge f(u_H)$。取 $k=0$ 时令 $h_3/h_1$ 暂赋值为零，仍不小于 $f(0)$。对一般 $K$，按[两端权在负一处的展开](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)混合各幂，权经过归一化使 $g,q,h_3$ 分别为相应读数的平均。由于单幂的 $g,q$ 均随 $k$ 不减，且 $f$ 在 $[0,1]$ 不减、凸，有
$$
   \mathbb E h_{3,k}\ge\mathbb E[g_k f(q_k)]
                 \ge(\mathbb E g_k)f(\mathbb E q_k).
$$
因而 (2) 成立。

对 $S^m$ 用[幂核的读数 (2)](jack.md#卷积的有限格点)。$m$ 为偶数时，
$$
    y_H=\frac m{m+2n-2},\qquad
    x_H=y_H\frac{m+n-2}{m+n},\qquad
    4x_H-(ny_H-(n-2)x_H)^2
                =\frac{4mn(n-2)}{(m+n)^2(m+2n-2)}\ge0.
$$
$m$ 为奇数时，
$$
       u_H=\frac{m-1}{m+2n-1},\qquad
       t_H=u_H\frac{m+n-3}{m+n+1},\qquad
       \frac{2+nt_H}{n+2}-u_H-\frac{(1-u_H)^2}{n}
              =\frac{4n(n-2)}{(m+n+1)(m+2n-1)^2}\ge0 .
$$
另一奇偶性的读数均零。

非负和保持这两个条件，因为 $\psi$ 凹、$f$ 凸。串联时各读数相乘，$\psi(xy)\ge\psi(x)\psi(y)$ 是对两项同序平均的一维比较。对 $0\le x,y\le1$，
$$
      f(x)f(y)-f(xy)=\frac{(n-2)(n+2)}{n^4}
          (1-x)(1-y)\,[n(1-xy)-(1-x)(1-y)]\ge0 .
$$
若 $f(x)$ 或 $f(y)$ 非正，则 $f(xy)\le0$，其余情形直接相乘即可。故串联保持 (2)。

## 积分掉一次边的两个端点

记 $x=x_B,\ y=y_B,\ z=x_D,\ w=y_D,\ t=t_C,\ u=u_C$。只需 $B_{00}D_{00}C_{10}>0$，若为零，下面的展开不除以这些量即给 $I=0$。置
$$
                  R(x,y)=1+(n-1)x-ny .
$$
则
$$
 \boxed{
 \begin{aligned}
 \frac{n^2 I}{2 B_{00}D_{00}C_{10}}
     ={}& R(x,y)R(z,w)\\
       &+n(n-1)\left[
          xz\!\left(\frac{2+nt}{n+2}-u\right)-(1-u)(y-x)(w-z)
                \right].
 \end{aligned}}                                                       \tag{3}
$$

给出计算。每点的两份方向记为 $s_i^\sigma$，$\sigma=\pm1$。固定第 $3,4$ 点，在第 $1$ 点乘 $D_{41}/D_{00}$ 积分。$s_1^\sigma(s_1^\tau)^{\mathsf T}$ 在 $\sigma=\tau$ 时给出 $(1-z)\operatorname{Id}/n+z s_4^\sigma(s_4^\sigma)^{\mathsf T}$，在 $\sigma\ne\tau$ 时给 $w s_4^\sigma(s_4^\tau)^{\mathsf T}$。这是把二阶张量分解成迹及无迹部分，或直接按旋转不变性求矩阵元。第 $2$ 点同理，将 $z,w,4$ 分别换成 $x,y,3$。

$A_{13},A_{24},S_{12}$ 的副本指标分别记为 $\sigma,\tau,\mu$。交换两份同时不改符号，故固定 $\sigma=+1$ 乘二。写 $p=s_3^+\cdot s_4^+,\ q=s_3^-\cdot s_4^-$。各个情形的结果为

| 指标 | 积分掉两点后的因子 |
|---|---|
| $\sigma=\tau=\mu$ | $p[(1-z)(1-x)/n^2+((1-z)x+(1-x)z)/n]+xz\,p^3$ |
| $\sigma=\tau\ne\mu$ | $yw\,p^2q$ |
| $\sigma=\mu\ne\tau$ | $-y[(1-z)q/n+z\,p^2q]$ |
| $\tau=\mu\ne\sigma$ | $-w[(1-x)p/n+x\,p q^2]$ |

乘 $C$ 后积分再除以 $C_{10}$，$p,q$ 均给一，$p^3$ 给 $(3+(n-1)t)/(n+2)$，$p^2q,pq^2$ 均给 $(1+(n-1)u)/n$。相加并整理即得 (3)。

## 两个正项的比较

由 (1)，$R(x,y)\ge0$，且
$$
               4x R(x,y)\ge n^2(y-x)^2 .
$$
这可由 $ny-(n-2)x\le2\sqrt x$ 平方得到。由 (2)，$\frac{2+nt}{n+2}-u\ge(1-u)^2/n$。所以 (3) 中的两个非负项之和至少为
$$
     2\sqrt{R(x,y)R(z,w)\,(n-1)xz}\,(1-u)
          \ge\frac{n^2\sqrt{n-1}}2 (y-x)(w-z)(1-u).
$$
由于 $n\ge2\sqrt{n-1}$，足以抵掉负项。

当 $n=2$ 时不使用 (1)、(2)。将各段展开到实际的普通边副本上，串联积分只增添内部顶点，物理权只增添非负线性组合。用[双角平方](jack.md#普通核和标记核)直接得到 $I\ge0$。
