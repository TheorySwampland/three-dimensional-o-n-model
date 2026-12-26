# 复转角留下的第三坐标再省半个幂

**研究推导，待复核。** 取[定量旋转](rotation.md)的三维格点与正转移谱。旋转前两个坐标时，第三坐标的动量也满足一个有用的上界。利用这一点，可使[二荷的相对估计](record.md)覆盖正密度的历史纪录，并把普通二点的绝对余量推进到三次幂乘对数。

## 结论

* 若有界实单点标量的自配对 $G$ 或有限个这样的和满足 $g(n)=G(ne_1)\lesssim n^{-q}$，$1<q<5$，则对 $r=|x|_2$，有
  $$
        |G(x)-g(r)|\lesssim_q
                  r^{-(5+q)/2}\log^{9(5-q)/4}(2r).
                                                                    \tag{1}
  $$
  对 $q=1$ 有 $O(r^{-3}\log^{10}(2r))$。均可再取任意固定 $m$ 阶坐标一步差分，右端多付 $r^{-m}\log^m(2r)$。
* 对任意固定有限 $N\ge2$ 的三维零场最近邻球面，$m_*=0$ 时，偶周期立方盒极限的点积二点 $G$ 及其[格面差质量测度](mass.md#取质量测度)满足
  $$
     \left|\nabla^m\left[G(x)-\int H_a(x)\,d\mu(a)\right]\right|
                      \lesssim_m r^{-3-m}\log^{11+m}(2r).
                                                                    \tag{2}
  $$
  这里 $H_a$ 可取连续或格点 Yukawa 核。连续核的轴向版本仍允许普通导数。
* 采用[二荷纪录条件 (1)](record.md#二荷纪录上的相对旋转误差与同一份质量谱)，把 $\rho$ 的允许范围扩到
  $$
                         3/2<\rho<5/2 .
  $$
  对二荷取 $u=2\rho$，普通一荷取 $u=\rho$。写 $F$ 为所取二点，$f$ 为其连续轴值，$A=f(R)$。在固定倍率环 $cR\le r\le CR$ 有
  $$
  \begin{aligned}
    \frac{R^m}{A}\big|\nabla^m(F(x)-f(r))\big|
       &\lesssim_m R^{-\delta} \log^{9\delta/2+m}(2R),\\
    \frac{R^m}{A}\left|\nabla^m\left(F(x)-\int H_a(x)\,d\mu_F(a)\right)\right|
       &\lesssim_m R^{-\delta}\log^{9\delta/2+1+m}(2R),
            \qquad \delta=(5-u)/2 .
  \end{aligned}                                                       \tag{3}
  $$
  这里 $\mu_F$ 与原来同一份，不随纪录改变。特别地，取任一 $2<\rho<5/2$，由[所有分量的二荷下界](../../../ising-to-o-n/work/non-gaussianity/twoplane/current.md#同一距离的比较)，适用 (3) 的二进指标下密度至少为 $(\rho-2)/\rho$。而由[两处首交的上指数增益](../../../ising-to-o-n/work/non-gaussianity/returnpath/power.md)，对每个固定 $N\ge3$，另有无穷多二荷纪录可使 (3) 中二荷的 $\delta>1/2$。后者没有给出同样的下密度。

## 第三坐标在光锥附近的限制

沿用[两个法向的表示 (3)](rotation.md#两个法向的解析表示)，用 $s$ 表示旋转平面内半径，$w$ 为固定的第三坐标，$p$ 为转动方向的切向动量，$p'$ 为第三方向的动量。在能量截断 $E\le\kappa e^{-v}$ 中，$|y|\le v$、$|x|\le\pi/4$，令 $z=x+\mathrm i y$。由[显式转移锥 (1)](../erosion/cone.md)，小 $E$ 时有
$$
              |p|\le E+C E^3-c\, (p')^2/E .
$$
这是先用 $\sqrt{p^2+(p')^2}\le E+C E^3$，再由两平方之差估计。$E=0$ 时最后一项取零。于是截断积分中指数的实部至多
$$
            -c_1 s\big(e^{-|y|}E+|p'|\big).                         \tag{4}
$$
确实 $|y|\ge1$ 时先吸收 $E^3\sinh|y|$，再对 $e^{-|y|}E$ 和 $e^{|y|}(p')^2/E$ 用算术几何平均。$|y|\le1$ 时直接用 $|p'|\lesssim E$。这一改进只用于每片最中央的 $\pi/2$ 宽度，重叠条带所用的[截断变化 (6)](rotation.md#两个法向的解析表示)不变。

取 $n=\lfloor c_1 s e^{-|y|}\rfloor$。在所需高度 $n\gtrsim s^{1/2}$。因
$$
     e^{-c_1 s|p'|}\lesssim
       \frac1s\sum_{j\in\mathbb Z} e^{-|j|/s} e^{\mathrm i j p'},
$$
右侧由等比级数在 $[-\pi,\pi]$ 上与 $(1+s^2 |p'|^2)^{-1}$ 可比，可在取模后将 (4) 对全部正联合谱积分，得到
$$
       |F_v(z)|\lesssim
            \frac1s\sum_{j\in\mathbb Z} e^{-|j|/s}
                                  G(n,0,j)
       \le \frac{C}{s}\sum_{j\in\mathbb Z} e^{-|j|/s}
                                  g(\max(n,|j|)).
                                                                    \tag{5}
$$
前一不等式先将正包络的积分去掉截断，再展开 Poisson 核，因而无需低能截断后的空间读数保持符号。后一不等式分别对第一、第三坐标作中面反射 Cauchy。

## 交给非零角谐波

当 $1<q<5$，(5) 至多为 $C_q s^{-1} n^{1-q}\le C'_q s^{-q}e^{(q-1)|y|}$。$q=1$ 时至多为 $C s^{-1}(1+|y|)$。将这个界代入[只余常数谐波](rotation.md#只余常数谐波)的水平边，竖边误差不变。第一种情形下非零谐波共付
$$
             C s^{-q} e^{-(5-q)Y}
                      \lesssim s^{-(5+q)/2}\log^{9(5-q)/4}(2s),
$$
第二种共付 $C s^{-1}(1+Y)e^{-4Y}\lesssim s^{-3}\log^{10}(2s)$。照旧旋转两次，再用[差分插值](difference.md#角误差的差分)，即得 (1)。对 $q=1$ 的球面情形，代入[面和估计](mass.md#与轴向读数的定量关系)，其中 $m+1$ 阶空间差的面和为 $O_m(n^{-2-m}\log^{11+m}(2n))$。中点误差为 $O_m(n^{-2-m})$，换成格点基本解的误差为 $O_m(r^{-3-m})$。这给出 (2)。

## 按当前纪录计算

只需把 (5) 用于[纪录上界 (4)](record.md#只在当前半径向内付费)，此处 $1<u<5$，
$$
         |F_v(z)|\lesssim A\left(1+\frac{R^u}{s}n^{1-u}\right)
                 \lesssim A\left(1+(R/s)^u e^{(u-1)|y|}\right).
$$
在 $s\asymp r\ge cR$ 上，[纪录估计 (5)](record.md#只在当前半径向内付费)的 $W_R(r)$ 因而可取为
$$
          W_R(r)=r^{-2}\log^9(2r)
             +R^u r^{-(5+u)/2}\log^{9(5-u)/4}(2r).
$$
其中 $u>1$ 保证在 $r\asymp R$ 上首项也可由 $C R^{-\delta}\log^{9\delta/2}(2R)$ 支付，且 $\delta<2$。两项的 $r$ 幂次仍至多为 $-2$。故[远尾与基本解](record.md#把同一张格面上的远尾算入)的求和及 $O_m(A R^{-2-m})$ 的换核误差直接适用，得 (3)。
