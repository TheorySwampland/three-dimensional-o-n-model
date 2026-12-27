# 终点半径的正分式与校正系数下界

研究推导，待复核。沿用[活动圆周终点](pivot.md)的 $r,t,P,D,m,w,\lambda$ 和[四腿余量](yarn.md)中的 $Z$。对 $N=3,4$ 有统一下界
$$
       \boxed{\qquad
        \lambda(r)\ \ge\ G/4\quad (N=3),\qquad
        \lambda(r)\ \ge\ G/2\quad (N=4) .
               \qquad}                                               \tag{1}
$$
证明同时给出任意整数 $N\ge3$ 时 $P(r)/r$ 的 Stieltjes 逼近和 $P$ 的凹性。该部分不需要余下 $N-2$ 维图的两键比较。

## 有效角核的圆周极化

给定 $s_a,s_b$ 后的未归一两端核 $K(t)$ 可在 $[-1,1]$ 上一致逼近为正数乘
$\prod_{j=1}^m(1+a_j t)$，其中 $0<a_j<1$。见[两端条件场的负根逼近](../inequality/ratio.md#条件均值的正极点分解)，以 $s_a=e_X$ 钉住，所有接触 $a$ 的边变成非负实场，去掉的端点直接场再以线性因子逼近。以下先用一份这样的多项式核。

对任意正整数 $k$，多仿射对称式
$$
          F(x_1,\ldots,x_k)
             =\int\prod_{i=1}^k(1+\mathrm i x_i\cos\theta)
                                             \,\frac{d\theta}{2\pi}
$$
在全部变量虚部正时不为零。先看对角，
$$
            F(z,\ldots,z)
              =(1+z^2)^{k/2}\mathsf P_k(1/\sqrt{1+z^2}),
$$
$\mathsf P_k$ 为 Legendre 多项式。由几何级数求和后作角积分，两边的生成函数都是
$(1-2u+(1+z^2)u^2)^{-1/2}$。故全部零点为实数，因 $\mathsf P_k$ 的根在 $(-1,1)$，关于零对称，可按正负根对合并因子。

说明极化。若当前还剩 $p$ 个同值变量 $z$，所得 $f(z)$ 在上半平面无零，度数至多 $p$，固定其中一个变量到 $w$ 给出
$f(z)+(w-z)f'(z)/p$。其唯一可能的新零点条件是
$w=z-p f(z)/f'(z)$。设 $f$ 的根为 $a$，有
$$
    -\Im\sum_a(z-a)^{-1}
            \ge \Im z \sum_a|z-a|^{-2}
            \ge \frac{\Im z}{p}\left|\sum_a(z-a)^{-1}\right|^2 .
$$
故这个 $w$ 不在上半平面。逐个固定即证极化式。

现在 $Z(r)=\int K(\sqrt r\cos\theta)\,d\theta/(2\pi)$，
$Y(r)=P(r)Z(r)$。令 $x_j=a_j z$，由上式得 $Z(-z^2)$ 全实根，故 $Z(r)$ 全负根，特别 $\log Z(r)$ 凹。另加一枚自变量 $v$，即乘 $1+\mathrm i v\cos\theta$，得到
$$
                 Z(-z^2)+v Y(-z^2)/z .
$$
因此实奇有理函数 $Y(-z^2)/(z Z(-z^2))$ 将上半平面送入闭下半平面。各极点均实、简单且留数正，多项式部分为非正倍的 $z$，由极点附近和无穷远沿半圆取极限可知。零处无极点。配对正负极点，代回 $r=-z^2$，得到
$$
               P(r)=c r+\sum_{\rho>0} b_\rho\frac r{r+\rho},
                    \qquad c,b_\rho\ge0 .                            \tag{2}
$$
所以 $P$ 凹且不减。$P(r)/\sqrt r$ 也不减，因为在 $\cos\theta$ 上增权 $K(s\cos\theta)$ 的对数导数
$\sum a_j\cos\theta/(1+a_j s\cos\theta)$
随 $\cos\theta$ 不减。三种次序均可送回真实核，给出 $P'(r)\ge G/2$，见[前一页](yarn.md#权的下界)。

## 权的估计

仍有 $2D(r)=\int_0^r Z(s)\,ds/Z(r)$。由 $\log Z$ 凹可知 $D$ 不减，把被积函数写成 $Z(r-v)/Z(r)$ 即可。又显然 $D'\le1/2$。令 $L=l-2$，由[终点旋转式 (3)](pivot.md#留住-x-方向的转动)得
$$
 \begin{aligned}
   (2D^2m\lambda)'&=Dm\,[2P'+L(G-P)/(1-r)],\\
     (D^2m)'&=Dm\,[D'+1/2-L D/(2(1-r))].
 \end{aligned}                                                       \tag{3}
$$
零处两份原函数都为零。$l=2$ 时第一式至少为 $G Dm$，第二式至多为 $Dm$，给出四分量情形。

设 $l=1$，令 $\bar r=\int s\,m(s)\,ds$。写 $Z(r)=\sum a_j r^j$。$1-\bar r$ 是按 $a_j\operatorname{Beta}(j+1,1/2)$ 为权的 $1/(2j+3)$ 的平均，这里 $\operatorname{Beta}$ 为 Beta 函数。改按 $a_j$ 取权只会使平均下降，故
$$
               1-\bar r\ge\frac{2}3 D(1)\ge\frac23 D(r),
$$
其中用 $1/(2j+3)\ge1/[3(j+1)]$。又
$P(1)-G\ge(G/2)(1-\bar r)$。
由 $P$ 的凹性，
$$
   2P'-\frac{G-P}{1-r}
      \ge P'+\frac{P(1)-G}{1-r}
      \ge \frac G2+\frac{G D(r)}{3(1-r)}.
$$
故 (3) 第一式至少是第二式的 $G/2$ 倍，积分得到三分量情形。
