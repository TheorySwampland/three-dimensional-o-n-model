# 三角配对的双侧误差

**研究推导，待复核。** 取[三角的单侧界](triangle.md#结论)的有限零场单位球面图，非负耦合，固定有限 $N\ge3$。沿用该文 $P,q,U,W,H=U+W,D=W-U,\gamma,X=S_P(D,D)$ 的全部假设及规范。不要求 $V(P,P),V(W,W)$ 有界。结合[四枚零方向的实根多项式](../replica/pencil.md#有限图的降次)，可将单侧界加强为绝对值。

## 结论

有
$$
   \boxed{\qquad
      |\Pi(P,D;\ P,q;\ q,D)|
                      \le C\big(\gamma+\sqrt{\gamma X}\big).
            \qquad}                                                 \tag{1}
$$
$C$ 只依赖 $C_0,N$。对**两个不同近窗** $f,g\ge0$，若 $f+g$ 满足 $q$ 的假设，且 $V(f,D)^2+V(g,D)^2\le\gamma$，则
$$
        |\Pi(P,D;\ P,f;\ g,D)|
                              \le C\big(\gamma+\sqrt{\gamma X}\big).
                                                                    \tag{2}
$$
(2) 只须将 (1) 用于 $f,g,f+g$ 得到两个次序的和，再用[反对称部分 (5)](direct.md#两个有号外端的反对称部分)控制差。这里 $S_f(H,H),S(P,f;H,H)$ 等按非负窗逐项比较。

以下只证 (1) 的上界，负侧已由[正交轴的实场](triangle.md#正交轴上的磁场不会在二阶多出大量正值)取得。先假设 $V(q,q)\ge1$ 以及
$$
                   X\ge L\gamma,\qquad 0<\gamma<1 ,
$$
$L$ 为充分大的固定常数。简记 $e=\sqrt\gamma,\ \sigma=\sqrt{X+\gamma}$。由已知二点上界 $\sigma\lesssim1$，且 $e/\sigma$ 可随 $L$ 取得充分小。

## 四条全部接到外端

令 $F=tD+yq$，定义
$$
       A(F)=\frac1{4!}\langle z_P^2 z_q^2\bar z_F^4\rangle
                    =\sum_{j=0}^4 a_j t^j y^{4-j}.
$$
则
$$
   \boxed{\quad
      |a_4|\lesssim e^2\sigma^2,\qquad
      |a_3|\lesssim e\sigma^2,\qquad
      a_2=-X V(q,q)^2+O(e\sigma).
    \quad}                                                         \tag{3}
$$

取 $G=\alpha P+\beta q$，其中 $0\le\alpha\le e/\sigma,\ 0\le\beta\le1$，写
$$
      \mathcal L_G(F)=\log\langle e^{z_G+\bar z_F}\rangle .
$$
在 $F=0$ 作形式展开。按[固定正源的实极点界](../summable/branch.md#任意固定阶的有号积分)及极化，$k\ge2$ 次齐次项内任一 $t^j y^{k-j}$ 系数的模至多
$$
       C_k S_G(D,D)^{j/2} S_G(q,q)^{(k-j)/2}
                              \lesssim_k e^j(e/\sigma)^{k-j}.
$$
确实
$$
 \begin{aligned}
   S_G(D,D)&=\alpha^2 X+2\alpha\beta S(P,q;D,D)+\beta^2 S_q(D,D)
                                                            \lesssim e^2,\\
   S_G(q,q)&=S_q(G,G)\lesssim\alpha^2+\beta^2 e^2
                                                            \lesssim e^2/\sigma^2 .
 \end{aligned}
$$
首式使用 $S(P,q;D,D),S_q(D,D)\lesssim e^2$，由单侧界的输入假设及末两腿的半范数三角。一次项 $tV(G,D)+y V(G,q)$ 的两个系数分别为 $O(e),O(1)$。

在指数化的四次项中，$t^j y^{4-j}$ 系数因此至多 $C e^j$。对 $\alpha,\beta$ 插值取 $\alpha^2\beta^2$ 项再乘四，就是 $A(F)$ 的对应系数。这里因 $\alpha$ 区间缩短，插值至多多付 $C(\sigma/e)^2$。这给出 $a_4,a_3$。对 $a_2$，只要有一枚 $y$ 来自二次以上的对数系数，便多得 $e/\sigma$，代价至多 $C e\sigma$。其余只剩
$$
             \tfrac14 \big(V(G,D)^2-S_G(D,D)\big)V(G,q)^2 .
$$
直接展开后取 $\alpha^2\beta^2$ 乘四，含 $V(G,D)^2$ 的项和含 $S(P,q;D,D),S_q(D,D)$ 的项都是 $O(e^2)$，余下的是 (3) 末式。

## 留一条内线

用二次型
$$
          J(F)=\Pi(P,F;\ P,q;\ q,F)
                  =j_2 t^2+j_1ty+j_0 y^2
$$
记配对，左式中 $F=tD+yq$。有 $j_0\ge0$，以及
$$
                             |j_1|\lesssim\sigma .                   \tag{4}
$$
为证 (4)，在[保留两枚真根的公式 (2)](direct.md#任意固定数目的普通腿)中只需允许 $Z_j$ 中一枚为 $\bar z_U$ 或 $\bar z_W$，其余皆为 $q$ 的普通颜色。原证明中 $\bar z_U$ 或 $\bar z_W$ 的位置不改，另一枚外腿换成普通近窗 $\bar z_q$，故每一个所用的四阶比较与 (1) 费用都保持。没有在同号外端变量上先作正窗相加。由 (2) 及指定接法的相减，得到
$$
        j_1
         =V(q,q)\,\frac{\langle z_P^2\bar z_D\bar z_q\rangle}2
             +V(q,D)\,\frac{\langle z_P^2\bar z_q^2\rangle}2
             +O(e).
$$
这里按 $D=W-U$ 分别计算后相减。第一份四点除以二是
$V(P,D)V(P,q)-S_P(D,q)$，由 $S_P$ 的 Cauchy 及 $S_P(q,q)\lesssim1$，其模至多 $C\sigma$。得到 (4)。

## 实根迫使二次项受控

取 $\omega=e_1+\mathrm i e_3$，各位置都用同一 $\omega$，记 $s_F=\sum_i F_i s_i$。给定实 $t$，关于 $y$ 的多项式
$$
 \begin{aligned}
    R(y)&=\left\langle z_P^2\bar z_q^2
                          \exp(-2\mathrm i\,\omega\cdot s_F)\right\rangle\\
        &=A(F)-4J(F)+\langle z_P^2\bar z_q^2\rangle
 \end{aligned}                                                       \tag{5}
$$
只有实根或恒零。确实按[共用纵向的稳定性](../replica/hit.md#三个共用纵向的零方向)，先给 $U,W,q$ 各自独立的上半平面参数，再把 $U,W$ 参数分别取实值 $-t,t$。有号 $D$ 不作上半平面源。核对系数，$2\omega\cdot s_F$ 不能和自身相接，与任意一种固定标签相接的颜色因子都和 $z,\bar z$ 相接相同。四枚固定标签全对外时，把 $\bar z_q$ 也换成 $z_q$ 即给 $A(F)$。只保留一条内线时必须在两枚 $P$ 中及两枚 $q$ 中各选一枚相接，故有四次 $J(F)$，两枚外端源带负号。

取 $t^2=1/(e\sigma)$，记 $c_l=[y^l]R(y)$。由 (3)、(4) 和 $j_0\ge0$，
$$
 \begin{aligned}
    c_2&=t^2 a_2-4j_0\le -c\,t^2\sigma^2,\\
    |c_1|&\le t^3|a_3|+4t|j_1|\lesssim t\sigma,\\
    c_0&=-4t^2 J(D)+O(1).
 \end{aligned}
$$
首式用 $V(q,q)\ge1$ 并取 $L$ 充分大，末式因 $t^4e^2\sigma^2=1$。实根给 $2c_0 c_2\le c_1^2$，只须在零处取对数二阶导数或按根展开。因 $c_2<0$，可知 $c_0\ge-C$，即 $J(D)\lesssim e\sigma$。

## 两个辅助条件可以撤去

若 $V(q,q)<1$，在图外增添 $n$ 个彼此独立且与原图无边的新点，只使 $q$ 在这些点有相同的非负权，并使方差增量为一。因独立，$S_q(q,q)$ 的增量为 $O_N(1/n)$，取 $n$ 足够大使之不超过 $\gamma$。其它各输入不变。尤其 $J(D)$ 不变，因为每枚 $q$ 都必须接回原图。由此只须在 $\gamma$ 上容许固定倍数。

为去掉 $X\ge L\gamma$，在另两个独立新点各给 $P$ 单位权，$q$ 取零，分别给 $W,U$ 各一枚权重 $\ell$，从而 $D$ 在这两点为 $\ell,-\ell$。$V(P,D)$ 不变，$V(P,H)$ 只增加 $4\ell/N$，且 $X$ 增加 $2\ell^2 S_{\delta_0}(\delta_0,\delta_0)$，最后一个单点常数为 $8/[N^2(N+2)]>0$。取 $\ell$ 使 $X$ 增加 $L\gamma$。先按放宽后的二点上界 $C_0+2$ 选择 $L$，再限 $\gamma$ 充分小，使增加的二点不超过一。两枚 $q$ 仍须接回原图，若剩余 $P,D$ 自成独立桥，其新加的二点为零。因此 $J(D)$ 不变。增大后的 $X$ 至多 $X+C\gamma$，故上界对原量仍成立。$\gamma$ 有固定正下界时只需逐对抽取。这样完成 (1)。
