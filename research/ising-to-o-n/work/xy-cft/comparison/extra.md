# 有限多个额外斜率时的整段等式

**条件推导，待复核。** 设 W、H。沿用[同号磁团与硬接线的差](lag.md)中的 $d_j=p_j-p_{j-1}$ 和 $e_j=p_j-\lambda_j$。这是两种角指数在同一自由态上的比较，$d_j$ 指磁团增量。以
$$
    D(x)=\sup_{j\ge0}(jx-\lambda_j)
             -\sup_{j\ge0}(jx-p_j)
$$
记[斜率重数定理](../aperture/slope.md#增量与重数)中的凸函数。取其导数跳量对应的多重集 $\mathcal E$，即每个跳点按右导数减左导数的次数列入。该集合局部有限，各元素大于 $1/2$。事实上由[两端的真实配对](../stress/ring.md#保留真实配对)有 $W_j\le j! W_1^j$，所以 $\lambda_j\ge j\lambda_1$，而[小接线](../smoothing/pin.md)给 $\lambda_1>1/2$。记总重数 $r=\#\mathcal E$，允许无穷。

## 结论

* $r=0$ 恰好是 U。$r=1$ 不可能。
* 若 $r<\infty$，写 $S=\sum_{v\in\mathcal E}v$。对所有充分大的 $j$ 有
  $$
                \boxed{\qquad \lambda_{j+r}=p_j+S.\qquad}           \tag{1}
  $$
  于是 $e_j/d_j\to r$。特别地，若 $r=2$，则 $S\le2$。
* 若 $r=\infty$，则 $\limsup_j e_j/d_j=\infty$。

以上只用两荷增量。式 (1) 指原来每个整数荷的最优指数，即使预先没有 $\lambda$ 的凸性。文末用多荷增量进一步排除 $2\le r<\infty$。

## 从最后的最小点读出各项

在任一有限区间内有
$$
            D(x)=\sum_{v\in\mathcal E}(x-v)_+ .
$$
两端在负半轴都为零，导数跳量相同。若 U 失效，由[多两荷的比较](lag.md#两种磁窗与原格接线)及 $\lambda_2\le p_2<3/2$，对 $j\ge0$ 都有 $\lambda_{j+2}\le p_j+2$。取上确界即
$$
                            D(x)\ge2x-2 .                          \tag{2}
$$
故 $r\ge2$，且 $r=2$ 时 $S\le2$。若 U 成立，两个指数逐项相等，给出逆向结论。

对 $p$ 的某个增量值 $x$，设在 $d_{m-l+1},\ldots,d_m$ 上以重数 $l$ 连续出现。记 $n(x)=\#\{v\in\mathcal E:v\le x\}$，$S(x)$ 为这些元素的和。上确界函数的右导数等于最后一个最大点。故 $\lambda$ 的最后一个最大点是 $k=m+n(x)$，且
$$
       kx-\lambda_k=mx-p_m+n(x)x-S(x).
$$
从而 $\lambda_k=p_m+S(x)$。由[多枚腿的翻转 (3)](../aperture/slope.md#增量与重数)，$k-i$ 对 $0\le i\le l$ 也都取等。于是 $\lambda_{k-i}=p_{m-i}+S(x)$。当 $r<\infty$，越过全部额外斜率即得 (1)，重数大于一时这一步不可只用凸包。由 $0\le d_j-d_{j-1}\le1$ 及 $d_j\to\infty$，固定 $r$ 时 $p_j-p_{j-r}=r d_j+O_r(1)$，得到所称极限。

若 $r=\infty$，固定任意整数 $a>0$，取前 $a$ 个额外斜率之和 $S_a$。对充分大的增量值 $x$，有 $n(x)\ge a$，且
$$
    e_k=p_k-p_m-S(x)=
       \sum_{i=m+1}^k(d_i-x)+D(x),\qquad
            D(x)\ge ax-S_a .
$$
因每个 $d_i\ge x$，第一项至少为最后 $a$ 项之和。由同一增量上界，得到
$$
                  e_k\ge a d_k-a(a-1)/2-S_a .
$$
沿这些 $k$ 令 $x\to\infty$，再令 $a\to\infty$ 即可。

## 多荷增量迫使每一高荷都有二次差额

用[三半覆盖及升阶](../aperture/cover.md#结论)时，结论变成
$$
       \boxed{\qquad
         \mathrm U\quad\Longleftrightarrow\quad
             r<\infty\quad\Longleftrightarrow\quad
        \liminf_{j\to\infty}\frac{p_j-\lambda_j}{d_j^2}
                    <\frac1{4(2-\Delta)} .
             \qquad}                                                \tag{3}
$$
事实上设 U 失效。任取整数 $b$ 满足 $2\le b\le j$。以 $a=b-1$，由[相邻增量至多增加一](lag.md#平移两格窗宽)，
$$
 \begin{aligned}
       p_j-\lambda_j
          &\ge p_j-p_{j-b}-\Delta-(3/2-\Delta)(b-1)^2\\
          &\ge d_j-\Delta + (d_j-1/2)a-(2-\Delta)a^2 .
 \end{aligned}
$$
取 $a$ 为距 $(d_j-1/2)/(2(2-\Delta))$ 最近的整数。由 $d_j\to\infty$ 和 $d_j\le j-1+\Delta$，充分大的 $j$ 均允许此选择。故
$$
         p_j-\lambda_j
               \ge d_j-\Delta+\frac{(d_j-1/2)^2}{4(2-\Delta)}
                        -\frac{2-\Delta}4 .                        \tag{4}
$$
这就给出失效时对全部大荷的下界，且排除 (1) 中有限个额外斜率的情形。反之 U 使每个 $e_j=0$，故 (3) 成立。这里的二次下界以磁增量 $d_j$ 为自变量，不能把它当成荷数 $j$ 的二次下界。
