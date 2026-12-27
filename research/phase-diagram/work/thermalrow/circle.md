# 两个距离的圆周平均与可和余项

研究推导，待复核。取[实路径移动](middle.md)的混合零场态。$D$ 是固定半径 $Q_\ell$ 内的读数，$\ell\ge1$ 固定。取[全位置估计 (5)](../targetclock/crossing.md#保留每个尺度的真实值)的
$$
     B_D(r)=(\ell/r)^\sigma\|D\|_{1024}
       +\sup_{4\ell\le u\le r}(u/r)^\sigma\Pi_D(u),\qquad \sigma>0 .
$$
$\Pi_D(u)$ 为对距离至少 $u$ 的坐标或面对角整面作预测的二范数上确界。设 $S_x,T_y$ 为磁分量，$r=|x|_\infty\le R=|y|_\infty$，$r\ge1$，$|x-y|_\infty\ge\gamma r$，$\gamma>0$ 固定。则有
$$
 \boxed{\quad
 |\langle S_x T_y D\rangle|
      \lesssim B_D(r)\,f_R\big[f_r+w(R/r)\sqrt{a_r}\big],
 \qquad w(z)=\exp\big[-(\log z)^{1/14}\big]\quad(z\ge1).
 \quad}                                                             \tag{1}
$$
常数可依赖 $\ell,\sigma,\gamma$。两个 $f$ 都可按[轴向平方和](axis.md)使用，$w(2^j)$ 的任意正常数幂可对 $j\ge0$ 求和。

## 换轴时的实间隙

归一 $\|D\|_{1024}=1$。若 $r$ 有界，远腿单独投影即够。若一张整面可以在保留三个间隙的固定比例下将 $D$ 与磁点对隔开，点对的反射平方由普通四点配对至多 $C f_r^2 f_R^2$，见[全位置估计的预备](../targetclock/crossing.md#任意齐次场的预备)。远腿及其镜像与另外两点均有至少 $cR$ 距离，因 $R\gg r$ 时近点距原点仅 $r$，其余情形用 $|x-y|_\infty\ge\gamma r$ 及镜面间隙即可。对 $D$ 用预测即得首项。

在其余情形沿用[原圆盘的选取和延拓](../targetclock/crossing.md#圆周上间隙很小的部分)。以下列出更改。设 $n=\log(R/r)$，$J=f_r+w(R/r)\sqrt{a_r}$。第一轴的闭盘界由[复横移](axis.md#复位移)改进到 $C f_R f_r$，实格上的误差至多 $C f_R f_r e^{-cr}$。圆周上归一实间隙的最小值 $\lambda$ 满足 $\Pr(\lambda<b)\le C b^{1/12}$，圆内求值点 $|s|\le1/2$，同一界对该点的 Poisson 概率也成立。在好弧 $\lambda\ge r^{-\kappa}$ 上换轴，最靠近 $D$ 的腿原尺度与 $r$ 可比，下一腿原尺度与 $R$ 可比。用[实路径移动 (1)](middle.md)，取 $\eta=c'\lambda$，给 $D$ 留出距离 $\asymp\lambda r$ 后有
$$
      |F_{\rm 换轴}|\lesssim
           \lambda^{-C} B_D(r) f_R
                    \left[f_r+e^{-c\lambda n}\sqrt{a_r}\right].     \tag{2}
$$
若两腿次序交换，则 $r,R$ 可比，常数吸收。

为说明[两份延拓的比较](../targetclock/crossing.md#换轴后的估计与一致延拓)仍有效，可以全程取 $f_R\sqrt{a_r}$ 为共同粗界的尺度。原来的格点插值和三圆比较给误差至多
$$
       C f_R\sqrt{a_r}\lambda^{-C}
                         \exp(-c r^{1/4}\lambda^{C'}).
$$
固定 $\kappa$ 充分小，$B_D(r)\gtrsim r^{-\sigma}$，$f_r\ge r^{-\rho}$，$\sqrt{a_r}$ 有界，故此误差可吸收到 (2) 首项。这里 $\ell$ 固定。

## 对数积分

好弧上把 (2) 除以 $B_D(r) f_R J$，正对数至多
$$
          C+C|\log\lambda|+
                     (n^{1/14}-c\lambda n)_+ .
$$
前两项积分一致有界。若 $n\ge1$，末项积分至多
$$
             C n^{1/14}\big(n^{1/14-1}\big)^{1/12}\le C.
$$
若 $n<1$ 直接有界。坏弧用第一轴的 $C f_R f_r$，因 $J\ge f_r$，正对数积分至多 $C r^{-\kappa/12}\log(er)$。Poisson 上界即给 (1)。这一步容许实路径比较的衰减指数在弧上趋于零。
