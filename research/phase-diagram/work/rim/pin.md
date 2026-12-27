# 四分量的本点实场导数只付真实二阶响应

研究推导，待复核。有限各向同性球面铁磁图，长度 $\sqrt{q_i}\in(0,1]$，作用 $\sum J_{ij}s_i\cdot s_j+\sum h_i X_i$，$J,h$ 非负。取 $N=4$，$F=X_f=\sum f_jX_j$，$f_j\ge0$，只要求 $h_i+\sum_jJ_{ij}\le B$。取任一横轴 $Y$。则
$$
 \boxed{\qquad
       h_i\operatorname{Cov}(F,X_i)+f_i E X_i
          \le C_B\operatorname{Cov}(F,X_i^2-Y_i^2)/q_i .
       \qquad}                                                     \tag{1}
$$
即[三分量整星](../turn/mono.md)的两个单点项在四分量也成立。这里不含键项。另有对本点任意有界轴对称测试的比较 (5)。

## 钉一根绝对坐标

令 $x=X_i/\sqrt{q_i}$，$a=x^2$，$u=\sqrt a$，$\sigma=\operatorname{sgn}x$。记
$$
    g(a)=E[F\mid a],\qquad b(a)=E[F\mid a,\sigma=+1],\qquad
    s(a)=E[\sigma\mid a],\qquad l(a)=\operatorname{Cov}(F,\sigma\mid a).
$$
则 $g,b,s$ 都不减，$s,l\ge0$，且
$$
                  l=(1+s)(b-g),\qquad l+2g\text{ 不减}.             \tag{2}
$$
事实上利用绕 $X$ 轴的旋转，给定 $a$ 时可取 $i$ 点为
$$
                \sqrt{q_i}\,(\sigma\sqrt a,0,\sqrt{1-a},0)
$$
而给 $\sigma$ 两个等先验。其它点分前后两个圆周，给定其前块平方长度表后独立。第一圆周在 $i$ 只有硬钉的两个角 $0,\pi$，可先加 $t\cos 2\theta_i$ 再令 $t\to\infty$ 得到，故圆周 Ginibre 仍成立。固定正号时则是硬钉零角。后块在 $i$ 直接钉成零角。两块对数配分对各自长度有非负的异点二阶偏导，第一块上的 $F,\sigma$ 条件均值非负不减，条件协方差非负。每一份钉法的其余长度表都有格条件，增加 $a$ 使之按似然比序增大，因为前块本点长度增加而后块本点长度减少。由此得到所列符号和单调性，参考[给定本点两块长度](../turn/pin.md#固定本点两块长度)的计算。两值符号给 (2) 第一式，对 $a'>a$，由于 $b-g\ge0$，
$$
               l(a')-l(a)\ge-2(g(a')-g(a)).
$$

## 一次纵向响应的曲率

对 $a$ 的边缘记 $\nu$，它与 $\operatorname{Beta}(1/2,3/2)$ 有一致上下密度比，只用 $B$。写
$$
 C_k=\operatorname{Cov}(F,x^k),\qquad d=C_2=\operatorname{Cov}_\nu(g,a).
$$
阈值分解给
$$
    \nu|g-\nu g|\le C_B d,\qquad
     0\le C_1-\nu(u l)=\operatorname{Cov}_\nu(g,u s)\le C_B d .
                                                                    \tag{3}
$$
确实每个阈值上下两侧的 $a$ 条件均值相差有统一正底，故第一式成立。令 $d\nu_u=u\,d\nu/\nu u$，则 $\nu_u a-\nu a\ge c_B>0$，因 $\operatorname{Cov}_\nu(u,a)$ 有统一正底。由 (2)–(3)，
$$
             \operatorname{Cov}_{\nu_u}(a,l)
                   \ge -2\operatorname{Cov}_{\nu_u}(a,g)
                   \ge -C_B d .
$$
所以
$$
 \begin{aligned}
  C_3-(\nu a)C_1
       &=\nu[(a-\nu a)u l]
                     +\operatorname{Cov}_\nu(g,(a-\nu a)u s)\\
       &\ge c_B\nu(u l)-C_Bd
        \ \ge\ c_B C_1-C_B d .
 \end{aligned}
$$

仅改变 $\tau=\sqrt{q_i}h_i$，记配分为 $Z$。令 $A=Z^2 C_1$，则直接求导得到
$$
       A'=Z^2 d,\qquad
       A''=Z^2(C_3-(\nu a) C_1+2 E[x] d),\qquad
       A''+C_B A'\ge c_B A .                                       \tag{4}
$$
$A,A'$ 在整个区间非负，且 $A$ 关于 $\tau$ 有非负幂级数，用[两块圆周的双副本](../anisotropy/replica.md#逐点展开)对两个一次差及普通本点场逐项展开即可。故 $A'$ 也不减。乘 $e^{C_B\tau}$ 对 (4) 从零积分得 $A'(\tau)\ge c_B'\tau A(0)$，又 $A(\tau)\le A(0)+\tau A'(\tau)$。合得 $\tau C_1\le C_B d$。

另有 $d\ge f_i\operatorname{Cov}(X_i,a)$，由 $g$ 对任意非负窗都不减。$\operatorname{Cov}(X_i,a)\ge c_B E X_i$，因为给定 $a$ 后 $E[X_i\mid a]=\sqrt{q_i}u s$，再用 $s$ 非负不减及上面的 $\nu_u a-\nu a$ 下界。最后 $d=3\operatorname{Cov}(F,X_i^2-Y_i^2)/(4q_i)$ 由横向等价，证 (1)。

## 任意本点测试

(3) 还给
$$
   \sup_{|\psi|\le1}|\operatorname{Cov}(F,\psi(x))|
                \le C_B(C_1+d).                                    \tag{5}
$$
将 $\psi$ 在 $\pm u$ 处写成偶部与 $\sigma$ 乘奇部，给定 $a$ 后的协方差绝对值至多 $l$，另付 $\nu|g-\nu g|$。要估 $\nu l$，(2) 给 $\operatorname{Cov}_\nu(l,u)\ge-C_Bd$，由 $\nu u$ 有正底及 (3) 即得。对实际自旋在本点的任意有界测试，先绕 $X$ 轴平均就回到 (5)。

因而单独把本点场加上任一总模不超过 $L$ 的纵向改动，在新图的单点响应 $C_1+d$ 至多为旧图的 $C_{B,L}(C_1+d)$。确实两点读数都只要在原协方差中放入新旧局部密度比乘中心化的测试，密度比有统一上界。若新场仍非负，也可反向比较。
