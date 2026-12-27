# 四分量同时有内二荷纪录和可和的向外增长

**研究推导，待复核。** 在[远近两次放入背景](repeat.md)的四分量模型与取态下加 W。若二荷时间的上指数 $p$ 至多为 $3/2$，证明该页的两个方向条件确能同时使用，还能在达到上指数的序列中使用。用
$$
        Y_j=\log_2(2^{3j} b_{2^j}),\quad
        X_j=\log_2\sum_{x\in Q_{2^j}}G(0,x),
        \qquad p=\limsup_j Y_j/j,\quad x=\limsup_j X_j/j.
$$
本页的 $p$ 与前页的距离幂无关。

## 从上指数纪录向后移动

按[四分量的行列式](../newton/minor.md#跨距)，$x\le2(p+1)/3\le5/3$。任取
$$
      1<v<p,\qquad
      5/3<u<(9-\sqrt5)/4,\qquad
                        3/2<\kappa<3u/2-1 .
$$
这里 $p\ge9/8$ 由[两个根同时试验](../returnpath/midpoint.md)。对每个 $Y_s-vs$ 的历史纪录 $s$，令 $t\ge s$ 为 $X_j-uj$ 在 $j\ge s$ 上的一个最大点。因 $x<u$ 它总是有限。下述比较常数与所选 $s,t$ 无关，
$$
 \boxed{\begin{aligned}
    X_j-X_t&\le u(j-t) &&(j\ge s),\\
    Y_t-Y_i&\ge \kappa(t-i)-C &&(s\le i\le t),\\
    Y_t-Y_i&\ge \kappa(t-s)+v(s-i)-C &&(0\le i\le s).
 \end{aligned}}                                                     \tag{1}
$$

确实第一行就是最大性。$s$ 有指数 $3-v$ 的二荷纪录，故[普通增长](../twoplane/regular.md#结论)给 $X_s-X_i\ge v(s-i)-C$ 于 $i\le s$。结合首行，$t$ 也是向内指数 $v$ 的普通磁纪录，故 $g_{2^t}\asymp2^{X_t-3t}$，见[普通纪录的外端](../newton/magnetic.md#只在取得二荷最大值处用内端条件)。

取 $l\in[s,t]$ 最大化 $Y_l-\kappa l$。它向内至 $s$ 有指数 $\kappa$，往前接上 $s$ 已有的指数 $v$，故在 $l$ 有指数 $3-v$ 的二荷纪录。用[一次行列式 (4)](../newton/minor.md#跨距)于 $l,t$，任取小 $\epsilon>0$，得
$$
 \begin{aligned}
    Y_t-Y_l
        &\ge(7/2-\epsilon)(t-l)
                      +\tfrac32\log_2(g_{2^t}/g_{2^l})-C_\epsilon\\
        &\ge\tfrac32(X_t-X_l)-(1+\epsilon)(t-l)-C'_\epsilon\\
        &\ge(3u/2-1-\epsilon)(t-l)-C'_\epsilon.
 \end{aligned}
$$
取 $\epsilon<3u/2-1-\kappa$，由 $l$ 的最大性得 (1) 第二行。在 $s$ 以前直接接上原有纪录，得第三行。

由 (1)，在半径 $2^t$ 同时成立[两处真点重复](repeat.md#结论)的两个条件，可取 $\rho=3-v$ 和 $\delta=2-u$。向外只需 $g_{2^j}\lesssim 2^{X_j-3j}$，二进向下取整即可用到所有整数。因此不假定 $b_{2^t}/g_{2^t}$ 有正下界，也可在这些尺度应用[带内估计](../larger/spectral.md)、[余图一访下界](../larger/wall.md)。

取 $s\to\infty$ 使 $Y_s/s\to p$ 且 $s$ 满足纪录。可从原上指数列 $n$ 取 $[0,n]$ 中 $Y_j-vj$ 的最大点，因 $p>v$，有 $s/n\to1$。由 (1) 及 $Y_t\le(p+o(1))t$ 有
$$
               t-s=o(s),\qquad Y_t/t\to p .
$$

## 若只能找到很少的这类半径

令 $\mathcal T$ 为上节从全部纪录 $s$ 产生的 $t$ 的集合，每个 $s$ 只取一个最大点。则下列两种结论至少有一种成立。

* $\mathcal T$ 在非负整数上有正的上密度。
* 有一列 $s\to\infty,\ t-s\to\infty$，在 $2^t$ 的宽纪录极限上，磁核 $G$ 满足
  $$
          G(r e_1)\lesssim r^{u-3}\quad(0<r<\infty).
  $$
  特别地 $G$ 局部平方可积，且无穷远有严格快于牛顿的上界。

事实上，$Y_j-vj$ 的历史上确界在达到 $p$ 的序列上有至少 $(p-v-o(1))n$ 的增量，每步至多 $3-v$，故这些纪录有正上密度。若位移有界得第一项，否则取位移无界的子列，对 $2^t$ 用[宽纪录的分离式](rigid.md)取极限。固定任意整数 $k$，则 $t+k\ge s$ 最终成立，故 (1) 首行给 $g_{2^{t+k}}/g_{2^t}\lesssim 2^{(u-3)k}$。径向单调性给上述结论。这里仅在磁极限核上断言局部平方可积。由于 $2^s$ 以下仍只用 $v$，并未取得原格点二荷在碰撞处的一致可积性。
