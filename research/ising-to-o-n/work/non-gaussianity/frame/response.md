# 一种荷源的全部根与另一种实场的亏损

**研究推导，待复核。** 同[两种荷源的斜率](slope.md#结论)的有限图。以下直接用配分函数，不对最近的根求导。它还给出了任意实场强度下的双窗界。

## 对数差

取非负窗 $f,w$，$z=X+\mathrm i Y$，定义
$$
 \begin{gathered}
   F(p,q)=\log\langle e^{z_p+\bar z_q}\rangle,\qquad
   L=\langle z_f\bar z_w\rangle>0,\qquad V=\langle z_f\bar z_f\rangle,\\
   H_{fw}(x)=x L-F(xf,w),\qquad
   A_f(t)=L-t^{-1}\langle X_f\rangle_{2t X_w},\qquad
   d=L^{-1} B(f,w;w,w).
 \end{gathered}
$$
实场下标是实际倾斜指数。对任意 $x,t>0$，
$$
 \boxed{\begin{aligned}
       H_{fw}(x)&\le x A_f(t)+\tfrac12 F((x/t)f,(x/t)f)\\
                 &\le x t^2 Ld+x^2 V/(2t^2),\\
        H_{fw}(x)&\le\sqrt{2x^3 VLd}.
 \end{aligned}}                                                     \tag{1}
$$
不论多少个分量，上式右侧的第一项在 $f$ 上是线性的。特别可用同一实场一次平均多份窗。也可交换两个窗。

事实上在两个非负源上分别有次可加性。例如将 $p'$ 沿线段加到 $p$，积分[同号二阶符号](../spur/field.md#一侧荷源)即有
$$
                F(p+p',q)\le F(p,q)+F(p',q),
$$
这里 $F(0,q)=0$。写 $u=x/t$，$a=t w,\ b=u f$。真实场的 Jensen 及两次次可加性给出
$$
 \begin{aligned}
  2u\langle X_f\rangle_{2t X_w}
        &\le F(a+b,a+b)-F(a,a)\\
        &\le F(a,b)+F(b,a)+F(b,b)
          =2F(xf,w)+F(b,b).
 \end{aligned}
$$
最后用旋转配平。整理给 (1) 首行。由[单腿的差 (5)](slope.md#从单边源走到实际实场)有 $0\le A_f(t)\le t^2 Ld$，并且 $F(b,b)\le u^2 V$，给第二行。对 $t$ 取下确界得到末行。

## 根表

记 $\gamma_j$ 为 $\langle\exp(x z_f+\bar z_w)\rangle$ 的全部根的模倒数，按重数。设 $r=\max_j\gamma_j$，空表按零计。由[同一对窗的根表](../duplicate/interpolate.md#同一对窗的无碰撞概率)或直接取有限乘积的极限，
$$
         H_{fw}(x)=\sum_j [x\gamma_j-\log(1+x\gamma_j)],
                    \qquad \sum_j\gamma_j^2=B(f,f;w,w)=M .
$$
确实逼近表的倒根和趋于 $L$，因而模小于 $\epsilon$ 的倒根对这两个式子的贡献均为 $O_x(\epsilon)$。在离开零的倒根上用紧集收敛即可，故无需保留极限中的一次指数。

由于 $y-\log(1+y)$ 除以 $y^2$ 后递减，除以 $y$ 后递增，取 $c=1-\log 2$，则
$$
    \boxed{\quad
        \sum_{\gamma_j\ge h}\gamma_j
               +h^{-1}\sum_{\gamma_j<h}\gamma_j^2
     \le c^{-1}\big[A_f(t)+h F(f/(th),f/(th))/2\big]
     \quad(h,t>0).
       \quad}                                                       \tag{2}
$$
这是取 $x=1/h$ 的结果。特别令 $h=r$，用 (1) 的末行有 $M^2\le (2/c^2) V Ld\,r$，也给[三分之二次幂](slope.md#结论)，常数可以用 $22$。

若 $0<h\le r$，设
$$
                 Z_h=\sum_j \gamma_j\min(1,\gamma_j/h) .
$$
则任意 $t$ 满足 $t^2\ge V/(c h Z_h)$ 时都有 $A_f(t)\ge c Z_h/2$。所以按[实场根测度](../../../../phase-diagram/work/fieldpower/pole.md#窗的比较)
$$
          \frac{\langle X_f\rangle_{2t X_w}}t
                            =\int\frac{\nu_f(da)}{1+t^2 a},
                     \qquad \nu_f([0,\infty))=L ,
$$
有
$$
    \boxed{\qquad
          \nu_f\{a\ge c^2 h Z_h^2/(4 V L)\}\ge c Z_h/4 .
       \qquad}                                                      \tag{3}
$$
取 $t^2=V/(c h Z_h)$。在所写集合外，$t^2 a/(1+t^2a)$ 的积分至多 $c Z_h/4$，即得。这里 $a$ 来自 $w$ 单独的实场配分，$\gamma_j$ 则可来自弱相关的两窗。两种表的总质量没有作等同。
