# 反向凸输运的固定外幂有一阶矩

**研究推导，待复核。** 对任意次高斯信号加单位高斯，本页无条件给出凸梯度输运到报告律时各个固定外幂的一阶矩上界。还给出一张近于原报告的辅助概率，控制其上的表值即可估计[四次局部原函数](form.md)。单凭一阶矩尚不能推出所需二阶附近的加权估计。

## 收缩及其逆

设 $\gamma$ 是 $\mathbb R^n$ 的标准高斯，$\mu$ 是 $Y=X+Z$ 的律，$Z\sim\gamma$ 独立，$\sup_j \mathbb E e^{cX_j^2}\le C$。平移后取 $\mathbb E X=0$。相对于 $\gamma$，
$$
             \frac{d\mu}{d\gamma}(y)
                       =\mathbb E e^{y\cdot X-|X|^2/2}
$$
是对数凸函数，由 Hölder 直接得到。按 [Fathi、Gozlan 与 Prod'homme 的 Caffarelli 收缩定理表述](https://arxiv.org/pdf/1904.06053#page=1)，从 $\mu$ 到 $\gamma$ 的 Brenier 凸梯度 $F$ 满足 $\|DF\|_{\rm op}\le1$。若先按紧支目标使用定理，取标准高斯限制到递增球并归一化，所得收缩的一阶平移常数由两端一阶矩一致控制。局部一致极限仍为收缩且为凸梯度，推前律由弱收敛，故得到所需结论。两端密度在全空间光滑严格正，由 [Cordero-Erausquin 与 Figalli 定理 1](https://people.math.ethz.ch/~afigalli/papers-pdf/Regularity-of-monotone-transport-maps-between-unbounded-domains.pdf#page=2) 得光滑微分同胚，实线情形直接用分位数。记 $G=F^{-1}$，则 $DG$ 对称且 $DG\ge I$。

有只依赖单坐标界的常数使
$$
                       |G(z)|\le C_1\sqrt n\,(\sqrt n+|z|).
                                                                    \tag{1}
$$
取 $G(z)\ne0$ 及其单位方向 $v$。对 $|w-z-2\sqrt n\, v|\le\sqrt n$，由单调性
$$
      G(w)\cdot (w-z)\ \ge\ G(z)\cdot(w-z)\ \ge\sqrt n |G(z)| ,
$$
故 $|G(w)|\ge |G(z)|/3$。这个球的标准高斯质量至少 $e^{-C_2(n+|z|^2)}$，可在其中取边长二的立方体。另一端由每坐标的次高斯界及 Jensen 有 $\mu\{|Y|>u\}\le C_3 e^{-c_3 u^2/n}$，故得 (1)。

## 小的凸扰动

令 $0<t\le c_0 n^{-3/2}$，$F_t(y)=F(y)+ty$，$G_t=F_t^{-1}$，$\nu_t=(G_t)_*\gamma$。强单调及无穷远的线性下界保证其为全局微分同胚。固定任意 $a\ge0$，
$$
 \boxed{\quad
       \int (1+|z|+|G(z)|)^a
                        \det(I+tDG(z))\,d\gamma(z)\le C_a n^a.
        \quad}                                                     \tag{2}
$$
令 $w=z+tG(z)$，由 (1) 取小的 $c_0$ 得 $|z|\le 2|w|+C$。另有
$$
      \tfrac12(|w|^2-|z|^2)
             \le C t\sqrt n(n+|z|^2)
             \le C' t\sqrt n(n+|w|^2).
$$
因 $t\sqrt n\le c_0/n$，最后指数在标准高斯下有一致二阶矩。用换元、(1) 和 Cauchy 即得 (2)。特别取 $t=c_0n^{-3/2}$，由所有特征值非负，
$$
    \boxed{\qquad
        \int(1+|z|+|G(z)|)^a
              \left\|\bigwedge\nolimits^k DG(z)\right\|_{\rm op}d\gamma(z)
                            \le C_{a,k}\,n^{a+3k/2}.
         \qquad}                                                   \tag{3}
$$
在固定外幂上只有多项式费用。并未把同样结论外推到大于一的矩。

由变换律还可显式写出
$$
        \frac{d\nu_t}{d\mu}(y)
          =e^{-t y\cdot F(y)-t^2|y|^2/2}\,
                           \det(I+tDG(F(y))).                      \tag{4}
$$
一方面对任意固定 $r<\infty$，$c_0$ 取足够小时
$$
         \left\|\frac{d\mu}{d\nu_t}\right\|_{L^r(\nu_t)}\le C_r .
$$
由行列式至少为一，换回 $\mu$ 积分，剩下的指数用 (1) 即得。另一方面
$$
                         \|\nu_t-\mu\|_{\rm TV}\le C n t .          \tag{5}
$$
事实上总变差等于右边密度 (4) 低于一时的亏损积分。由 $1-e^{-a}\le a$ 对正 $a$ 和行列式下界，亏损不超过 $t\,\mathbb E_\mu |Y||F(Y)|+t^2\mathbb E_\mu |Y|^2/2$，即有此界。

## 对实际形式的两项估计

对测试形式 $\omega$，下列两个估计分别有用。第一个用[高斯旋转同伦](../isolation/transport.md#宽高斯和旋转同伦)，记其次数 $l$ 的算子为 $H_l$，外微分关系为 $dH_l+H_{l+1}d=I$。由同一旋转公式，因独立高斯收缩在一阶也有界，$H_l$ 在 $L^1(\gamma)$ 上有只依赖 $l$ 的界。于是 $\eta=F^*H_j G^*\omega$ 满足
$$
   \|\eta\|_{L^1(\mu)}\le C_{a,j} n^{a+3j/2}
                 \sup_y\frac{|\omega(y)|}{(1+|y|)^a},
\quad
   \|\omega-d\eta\|_{L^1(\mu)}\le C_{a,j} n^{a+3(j+1)/2}
                 \sup_y\frac{|d\omega(y)|}{(1+|y|)^a}.
                                                                    \tag{6}
$$
用 (3) 及 $F$ 的收缩即可。一般情形对 $\omega$ 的光滑紧支截断使用同一算子，再用 (3) 支配收敛。该式可让范数从多项式增长改为一阶，不过若 $d\omega$ 的小量只在真实报告中给出，(6) 不能直接代入。

第二个估计用 $\eta_t=F_t^*H_j G_t^*\omega$。对任意固定 $1\le q<p<\infty$，取 $t\le c(p,q)n^{-3/2}$，有
$$
 \boxed{\begin{split}
       \|\eta_t\|_{L^q(\mu)}
               &\le C_{p,q,j}t^{-j}\|\omega\|_{L^p(\nu_t)},\\
       \|\omega-d\eta_t\|_{L^q(\mu)}
               &\le C_{p,q,j}t^{-j-1}\|d\omega\|_{L^p(\nu_t)}.
 \end{split}}                                                       \tag{7}
$$
因为 $\|DF_t\|\le1+t$，$\|DG_t\|\le1/t$，先在 $\nu_t$ 上用高斯同伦，再由 (4) 的反向矩换回 $\mu$。在 (6)、(7) 中任何原函数均可先按图范数取紧支光滑逼近，代价为任意小的加法误差。

故当 $t=n^{-B}$、$B$ 充分大固定时，若[交叠递降](form.md#逐阶降低)中**所用形式及其外微分**在 $\nu_t$ 的略高阶范数受真实报告中的界乘固定多项式控制，就可以使用 (7) 替代全空间高阶外幂矩。这里不要求 $\nu_t/\mu$ 在任意高阶可积。但 (5) 只说明总质量差小，不能将任意稀有数据上的小量无损传到 $\nu_t$。这正是此替代条件留下的困难。
