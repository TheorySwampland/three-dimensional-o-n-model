# 三分量较远中偏差的下尾常数

**研究推导，待复核。** 沿用[三阵比较](rate.md#结论)的三分量宽纪录、合格初表、联合聚点及以 $\chi(B)/m$ 加权的概率 $\mathbf P$。先固定所取合格壳数 $n$ 再过格距极限。令 $X=n-\ell$，$V=V_n$ 为[参考方差](variance.md#结论)，设 $V\gtrsim n$。

## 结论

对 $d/\sqrt n\to\infty$ 和 $d/n\to0$，
$$
   \boxed{\quad
     -\frac{\sqrt{768}+5}{\sqrt{768}-5}+o(1)
           \ \le\ \frac{2V}{d^2}\log\mathbf P\{X\ge d\}
           \ \le\ -\frac{743}{768}+o(1).
           \quad}                                                   \tag{1}
$$
在 $d=o(n^{2/3})$ 时已有[两侧精确值](window.md#结论) $-1+o(1)$。对更大的 $d$，下面通过同一二次项下改变行列式，证明带权尾部仍至少有参考的指数质量。

## 固定平方和改变首轴

对 $-2\le a\le2$ 取实对角阵
$$
     D(a)=\left(a,\frac{-a+\sqrt{12-3a^2}}2,
                   \frac{-a-\sqrt{12-3a^2}}2\right).
$$
它的两个不变量为 $\operatorname{tr}D(a)=0$ 和 $q_{D(a)}=\operatorname{tr}D(a)^2/6=1$，行列式为 $a^3-3a$。当 $-2\le a\le-1$ 时，对所有 $x\ge0$，
$$
             w_{D(a)}(x)\ge w_{D(-2)}(x),\qquad
                    w_D(x)=\tfrac13\operatorname{tr}e^{xD}.
                                                                    \tag{2}
$$
确实取多项式 $p(y)=y^3-3y-u$，在 $-2<u<2$ 有三个不同实根 $\lambda_i$。沿 $u$ 求导，
$$
        \frac{d}{du}\sum_i e^{x\lambda_i}
                      =x\sum_i\frac{e^{x\lambda_i}}{p'(\lambda_i)}
                      \ge0 .
$$
右边为凸函数 $y\mapsto e^{xy}$ 的二阶差商乘 $x$，端点用连续性。取 $u=a^3-3a$ 即证。

写 $J_D(z)$ 为[消去二次项](rate.md#在同一份余量上消去二次项)的整份圈和桥被积量，取 $t\to0$ 且 $nt^2\to\infty$。令
$$
             Z_t=e^{nt} J_{D(-2)}(t/2),\qquad
          d\widehat{\mathbf P}_t=Z_t\,d\mathbf P/\mathbf E Z_t .
$$
由[薄层公式 (3)](stripe.md#结论)与[参考方差 (1)](variance.md#结论)，
$$
        \log\mathbf E[e^{-n a t/2} J_{D(a)}(t/2)]
                         = V a^2 t^2/8+O(t+nt^3)
$$
在上述区间上一致。对 $0\le s\le t/2$，取 $a=-2+2s/t$。由 (2) 及二次修正相同，
$$
         e^{-sX} Z_t \le e^{-nat/2} J_{D(a)}(t/2).
$$
所以 $\log\widehat{\mathbf E}_t e^{-sX}\le -Vts+Vs^2/2+o(Vt^2)$。取 $s=\delta t$，固定 $0<\delta<1/2$，得到
$$
        \widehat{\mathbf P}_t\{X<(1-\delta)Vt\}
                    \le \exp\{-\delta^2 Vt^2/2+o(Vt^2)\}.           \tag{3}
$$

## 保留这份尾部再除权

令 $F=\{X\ge(1-\delta)Vt\}$。记 $D_1=(-2,2,0)$，由[三阵比较 (3)](rate.md#每圈的两个比较)，
$$
     \mathbf E[\mathbf1_F Z_t]
        \le \left(\mathbf E[\mathbf1_F e^{tX}]\right)^{1/4}
            \left(\mathbf E[e^{nt}J_{D_1}(t/2)]\right)^{3/4}.
$$
左边由 (3) 得对数为 $Vt^2/2+o(Vt^2)$。最后一个期望也有相同对数，因为首轴相同。于是
$$
                 \log\mathbf E[\mathbf1_F e^{tX}]
                             \ge Vt^2/2+o(Vt^2).
$$
写 $A=768/743$。再由[负轴上界 (1)](rate.md#结论)和 Hölder，对固定 $p>1$ 有
$$
       \log \mathbf P(F)
              \ge -\frac{A p^2-p}{p-1}\frac{Vt^2}{2}+o(Vt^2).
$$
取 $p=1+\sqrt{1-1/A}$，$t=d/((1-\delta)V)$，最后令 $\delta\downarrow0$，得到 (1) 左侧。右侧直接在 $t=d/(AV)$ 用负轴上界。
