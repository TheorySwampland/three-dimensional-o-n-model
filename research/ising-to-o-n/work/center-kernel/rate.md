# 半步采样的一个定量版本

## 一　条带中的估计

设 $r\ge 4$，$f$ 在闭条带 $|\Re z|\le r$ 上连续，在内部全纯，且
$$
        |f(x+\mathrm i y)|\le e^{B|x|},\qquad
        |f(a)|\le1\quad
             (a\in\mathbb Z+1/2,\ |a|<r),\qquad B\ge0 .
$$
记
$$
                     R=c_0 r e^{-B/2}
$$
其中 $c_0>0$ 为充分小的绝对常数。以下给出[半步正弦采样](../ising-ii/prism/sampling.md)的有限 $r$ 估计。若 $R\ge2$，则
$$
 \boxed{\quad
       |f(1/2)-f(-1/2)|
          \le C R^{-1/4}+C r^{C}\exp(-c R^{1/2}).
 \quad}                                                             \tag{1}
$$
特别当 $B\le(2-\eta)\log r$，固定 $0<\eta<2$，充分大 $r$ 时右侧至多为 $C r^{-\eta/8}$。对物理插入若原来两种界的常数为 $C_0$，先除以该常数即可。

## 二　有限区间内的正弦变换

只须对 $R$ 大于充分大绝对常数证明。取 $\epsilon=R^{-1/4}\le1/10$，固定光滑、非负、偶的函数 $h$，积分为一，支在 $[-1,1]$。置
$$
 h_\epsilon(t)=\epsilon^{-1}h(t/\epsilon),\qquad
 H(z)=\int e^{zt}h_\epsilon(t)\,dt,\qquad
 w(t)=\frac1{2\pi}\int_{\mathbb R} f(\mathrm i y)H(\mathrm i y)
                                          e^{-\mathrm iyt}\,dy .
$$
有
$$
   |w(t)|\le C/\epsilon,\qquad
   |w(t)|\le C\epsilon^{-1}(1+r)^2
                            e^{r(B+\epsilon-|t|)} .                   \tag{2}
$$
第一式来自 $\int|H(\mathrm i y)|dy\le C/\epsilon$。第二式移线到实部 $\pm r$，在 $H$ 的积分中分部积分两次即可；也可先移到 $\pm(r-\delta)$ 再取极限。由反演和解析延拓，
$$
                  \int e^{zt}w(t)dt=f(z)H(z),\qquad |\Re z|<r .
$$
因 $B\le2\log r$ 且 $\epsilon^{-1}\le r$，在 $|t|=B+\epsilon+1$ 分开积分，得
$$
 \int |w(t)|dt\le C\epsilon^{-1}\log(2r),\qquad
 \int e^{b|t|}|w(t)|dt\le C r^C e^{b(B+\epsilon)}
                      \quad (0\le b\le r/2).                         \tag{3}
$$
第二式可直接在 $|t|=B+\epsilon$ 分开，用 (2) 的两个界。

对每个符号定义
$$
 S^\pm(x)=\int\sin(xe^{\pm t/2})w(t)\,dt,\qquad
 P^\pm(z)=\sum_{\substack{n<m\\n\ \mathrm{奇}}}
            \frac{(-1)^{(n-1)/2}z^n}{n!} f(\pm n/2)H(n/2),
$$
取奇数 $r/2\le m\le r$。由实轴正弦的 Taylor 余项，(3) 给出
$$
      |S^\pm(x)-P^\pm(x)|\le C r^C
                 \left(\frac{e|x|e^{(B+\epsilon)/2}}m\right)^m
                          \le C e^{-cr}\qquad(|x|\le R),             \tag{4}
$$
最后一步用 $c_0$ 充分小。故省略符号后，记 $M=C\epsilon^{-1}\log(2r)$ 和 $A=e^{\epsilon/2}$，则
$$
       |S(x)|\le M\quad(x\in\mathbb R),\qquad
       |P(x)|\le M\quad(|x|\le R),\qquad
       |P(z)|\le e^{A|z|}\quad(z\in\mathbb C).
$$
末步只用半整数样本。

## 三　有限区间上的复平面控制

在第一象限半径 $R$ 的扇形内，次调和函数
$\log|P(z)|-\log M-A\Im z$ 在两条直边非正，圆弧上至多 $C R$。映射 $u=z^2/R^2$ 给上半单位圆盘。圆弧的谐测度为
$$
            \frac2\pi\arg\frac{1+u}{1-u},
$$
在 $|u|\le1/4$ 时至多 $C|u|$。四个象限分别使用这一估计，得到
$$
             |P(x+\mathrm i y)|
                  \le M\exp\{A|y|+C_1(x^2+y^2)/R\}
                        \qquad(x^2+y^2\le R^2/4).                  \tag{5}
$$

取 $T^2=c_1 R$，$c_1>0$ 充分小，使 $C_1/R\le 1/(4T^2)$，并取 $y=\epsilon T^2$。对任意 $\xi\ge1+3\epsilon$ 有
$$
       \left|\int_{\mathbb R}
            e^{-x^2/(2T^2)}S(x)e^{-\mathrm i\xi x}\,dx\right|
                     \le C r^C e^{-c\epsilon^2 R}.                    \tag{6}
$$
确实，$|x|>R/4$ 部分用 $S$ 的实轴界，对余下部分按 (4) 改成 $P$。将后者的线段移至虚部 $-y$。由 (5)，移线后的被积函数绝对值至多
$$
            M\exp\left(-\frac{x^2}{4T^2}
                       -(\xi-A)y+\frac{3y^2}{4T^2}\right).
$$
由于 $A\le1+\epsilon$，对水平段给出 (6)，两条竖边以 $0\le v\le y$ 代替 $y$ 还保留 $x^2=R^2/16$ 的衰减。全部误差满足 (6)。

## 四　只恢复所需的一阶矩

记标准差为 $1/T$ 的中心高斯密度为 $\phi_T$。由 (6) 的高斯 Fourier 积分，
$$
 \left|\int w(t)\{\phi_T(\xi-e^{\pm t/2})
                    -\phi_T(\xi+e^{\pm t/2})\}\,dt\right|
                      \le C r^C e^{-c\epsilon^2R}
                                 \quad(\xi\ge 1+3\epsilon).          \tag{7}
$$
不用对 $w$ 本身求逐点的高精度近似。置
$$
       b=1+3\epsilon,\qquad
       G(u)=(u-u^{-1})\mathbf1_{\{u>1\}},\quad u>0,\qquad
       G_T(u)=\int_b^{r^3} (\xi-\xi^{-1})
                      [\phi_T(\xi-u)-\phi_T(\xi+u)]d\xi .
$$
将 (7) 积分到 $r^3$，得
$$
                    \left|\int w(t)G_T(e^{\pm t/2})dt\right|
                               \le C r^C e^{-c\epsilon^2R}.
$$
对 $u>0$ 有以下误差界。
* 当 $0<u<1$ 时，$|G_T(u)-G(u)|\le C r^C e^{-c\epsilon^2 R}$。
* 当 $1\le u\le 1+6\epsilon$ 时，误差至多 $C(\epsilon+T^{-1})$。这用 $\xi-\xi^{-1}\le2(\xi-1)$ 对 $\xi\ge1$ 成立。
* 当 $1+6\epsilon<u\le r^3/2$ 时，误差至多 $C T^{-2}u^{-3}+C r^C e^{-c\epsilon^2R}$。在 $|\xi-u|\le u/2$ 用 $\xi-\xi^{-1}$ 的二阶 Taylor 展开，二阶导数绝对值至多 $C u^{-3}$。截断所丢的常数及一次项由端点距离至少 $3\epsilon$ 及高斯尾控制。$|\xi-u|>u/2$ 和密度 $\phi_T(\xi+u)$ 的贡献同样满足指数界。
* 当 $u>r^3/2$ 时，用 $C(1+u)$ 即可。

在第二个区间中 $u=e^{\pm t/2}$ 对应的 $t$ 长度为 $O(\epsilon)$。第三个区间中 $u^{-3}$ 对 $t$ 的积分一致有界。因此用 (2)–(3)，全部误差对 $|w|$ 积分后至多为
$$
       C(\epsilon+T^{-1}+\epsilon^{-1}T^{-2})+ C r^C e^{-c\epsilon^2R}.
$$
最后一区间对应 $|t|\ge 6\log r-O(1)$，由 (2) 第二式直接处理。取两种符号相减，利用
$$
 G(e^{t/2})-G(e^{-t/2})=e^{t/2}-e^{-t/2}
$$
以及 $H(-1/2)=H(1/2)\ge1$，就得 (1)。
