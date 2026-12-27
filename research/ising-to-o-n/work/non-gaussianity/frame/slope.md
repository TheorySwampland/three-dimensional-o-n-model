# 两种荷源的斜率给局部亏损的三分之二次幂

**研究推导，待复核。** 在零场有限铁磁球面图上，任意固定整数 $N\ge3$，可有确定半径。沿用[两个不同窗](product.md#有限图不等式)的 $z=X+\mathrm iY$、$B$ 和 $L=G(f,w)>0$，取非负窗 $f,w$。置 $V=G(f,f)$，$d=B(f,w;w,w)/L$，$M=B(f,f;w,w)$。

## 结论

令 $r$ 是 $s\mapsto\langle\exp(s z_f+\bar z_w)\rangle$ 的最大根模倒数，无根时为零。则
$$
    \boxed{\qquad M^{3/2}\le 32 V L d,\qquad M^2\le32 V L d\,r. \qquad}                     \tag{1}
$$
不需两个轴所属的色块负关联。因此对所有 $j\ge2$，
$$
     0\le 1-\frac{\langle z_f^j\bar z_w^j\rangle}{j! L^j}
               \le \binom j2 (32Vd/L^2)^{2/3}.                     \tag{2}
$$
这里用[独立抽取的无碰撞概率](../duplicate/interpolate.md#同一对窗的无碰撞概率)。[实场定向](orient.md)对一批不同的窗还有联合分布结论。同窗的相对误差由 (2) 加强。在三、四分量，[两次 Cauchy](product.md#先换配对方向再作两次-cauchy)另保留了 $f$ 自身的亏损。

证明有两步。实场中同号二阶导数过大会迫使单腿均值显著低于上界。另一方面，这个同号导数的平方根从零场的相应值掉下来，也要消耗同一份单腿差。

## 一元留数的两次用法

写
$$
       F(p,q)=\log\langle e^{z_p+\bar z_q}\rangle .
$$
下标 $p_f$ 表在第一组源沿 $f$ 求导，其余同理。对 $p,q\ge0$，有
$$
 \begin{aligned}
   0\le F_{p_f p_f p_w}
     &\le 2\sqrt{-F_{p_f p_f}}\ (-F_{p_f p_w}),                    \tag{3}\\
   F_{p_f}(p,q+u f)-F_{p_f}(p,q)
     &\ge \frac{u F_{p_f q_f}(p,q)}{1+u\sqrt{-F_{q_f q_f}(p,q)}}
                                             \qquad(u\ge0).         \tag{4}
 \end{aligned}
$$
先在[两荷多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)上计算。取对数前的多项式 $P$ 在原源变量上系数非负，开上半平面的第一组源和开下半平面的第二组源同时代入时无零点。确实 $P(-\mathrm i x,-\mathrm i y)$ 稳定，取 $x=p,\ y=-q$，总荷配平消去因子。也可交换两组的半平面。实特化和非负方向代入均用极限，非负实基点的值严格正。

给定基点，$P(p+s f,q)/P(p,q)=\prod_l(1+s a_l)$，$a_l>0$，因为有限根都在严格负实轴。故 $\max_l a_l\le\sqrt{-F_{p_f p_f}}$。沿 $s$ 看 $F_{p_w}(p+s f,q)$，开上半平面内虚部非正。改为沿 $q+s f$ 看 $F_{p_f}(p,q+s f)$，开上半平面内虚部非负。两者都只须把对数导数写成对一枚新变量的各根的倒距离和，第二种情形新变量在下半平面无根。

因此前一种有理函数可写成常数加 $\sum_l r_l/(s+1/a_l)$，$r_l\ge0$。后一种可写成常数加 $b s-\sum_l r'_l/(s+1/a'_l)$，$b,r'_l\ge0$，其中 $a'_l$ 来自 $q+s f$。事实上在极点及无穷远绕半圆，虚部的符号排除二次及以上的主部，给出各项符号。前一种在正半轴非负，故线性项斜率只能是零。第一种在零点二阶导数至多是负一阶导数乘 $2\max a_l$。第二种从零到 $u$ 的增量至少是零点一阶导数乘 $u/(1+u\max a'_l)$。空表时相应最大值按零计。取逼近极限即得 (3)、(4)。

## 从单边源走到实际实场

固定 $t>0$，在 $p=v w,\ q=t w$ 取
$$
                 m(v)=F_{p_f},\qquad C(v)=-F_{p_f p_f} .
$$
两者均非负且不增，见[同号符号](../spur/field.md#一侧荷源)和 (3)。配平立即给
$$
   m(0)=tL,\quad -m'(0)=t^2 Ld,\quad C(0)=t^2 M .
$$
(3) 换 $f,w$ 给 $m''\ge0$，所以对于 $e=tL-m(t)$，
$$
         0\le e\le t^3 Ld,\qquad
                  t\sqrt M-\sqrt{C(t)}\le e .                      \tag{5}
$$
第二式由 (3) 给 $-C'(v)\le 2\sqrt{C(v)}(-m'(v))$ 后积分即可，开根时先在 $C$ 上加一小正数。

到 $p=q=t w$，真实场为 $2tX_w$。记 $A=\sqrt{C(t)}$。此时 $-F_{q_f q_f}=A^2$，且
$$
                   F_{p_f q_f}-A^2=2\operatorname{Var}_{2tX_w}X_f
                                         \ge0 .
$$
(4) 与[同号一阶上界](../spur/field.md#一侧荷源)给
$$
        \frac{u A^2}{1+u A}
           \le F_{p_f}(tw,tw+uf)-m(t)
           \le G(f,tw+uf)-m(t)=e+uV .                             \tag{6}
$$
取 $u=1/A$ 得 $A^2/2\le A e+V$。当 $A=0$ 时此式也成立。

设 $M>0$。若 $d=0$，由 (5)、(6) 得所有 $t$ 均有 $t^2 M\le 2V$，不可能。否则取 $t^2=\sqrt M/(6Ld)$。于是
$$
        e\le t\sqrt M/6,\qquad A\ge5t\sqrt M/6,\qquad e\le A/5.
$$
所以 $A^2\le (10/3)V$。这给出 $M^{3/2}\le (144/5) VLd\le29 VLd$。

## 保留最大倒根

若沿 $p=v w,\ q=t w$ 读 $p+s f$ 的最大倒根，则它至多为 $t r$。为证，固定任一上述稳定逼近。对每个正整数 $k$，该条线上全部倒根的 $k$ 次幂和为
$$
            \frac{(-1)^{k-1}}{(k-1)!} F_{p_f^{[k]}}(v w,t w).
$$
关于 $v$ 求导，取前述 $F_{p_w}(p+s f,q)$ 的第 $k$ 阶导数即知非增。开 $k$ 次根后送 $k\to\infty$，再用 $v=0$ 时总荷配平。过逼近极限只需最近根的收敛，这是紧集一致逼近及 Hurwitz 的推论。原函数在零点非零，若无根则相应最大倒根趋零。

于是 (3) 右侧的平方根可以换成 $t r$，(4) 在 $p=q=t w$ 时也同样，后者用实场处的正负号对称。因此
$$
           t^2 M-A^2\le 2 t r e,\qquad
              A^2/2\le V+t r e .
$$
第二步在 (6) 的分母改用 $1+u t r$，取 $u=1/(t r)$。$M>0$ 时必有 $r>0$，因为多项式逼近的倒根平方和至多是最大倒根乘一次和，过极限给 $M\le r L$。合并得
$$
         t^2 M\le 2V+4 t^4 r Ld.
$$
取 $t^2=M/(8rLd)$ 得 $M^2\le32 V r Ld$。这蕴含 (1) 第一式，因为 $r\le\sqrt M$。保留两份证明是为说明不用跟踪根也能得到三分之二次幂。

特别若 $\delta=1-\langle z_f^2\bar z_w^2\rangle/(2L^2)$，$\omega=r/L$，则
$$
         \boxed{\qquad
                \delta\le\omega\le\sqrt\delta,\qquad
          \delta^2\le32\omega\, Vd/L^2 .
              \qquad}                                               \tag{7}
$$
所以在 $\omega\lesssim\delta$ 时，亏损的相对界对 $Vd/L^2$ 是线性的。有限支撑可按[同号比较](../spur/field.md#一侧荷源)及局部收敛取热力学极限。
