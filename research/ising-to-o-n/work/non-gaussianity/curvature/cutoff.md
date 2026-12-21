# 从发散的低端精度开始量输运伸长

取[报告律输运](flow.md)的全部前提和记号，固定宏观过去薄盒 $D$，另假设沿本列磁场极限均为高斯。以下允许从 $a=T_R\to\infty$ 开始使用该流。当 $R$ 增大，只要求 $a$ 上升得充分慢。对任意固定 $p>1$，
$$
     \boxed{\qquad
       \big\|\|D\Phi_{a,H}\|\big\|_{L^p(p_a)}
                            \ge c_p\,\frac{n_*}{\sqrt{1+a}}.
          \qquad}                                                   \tag{1}
$$
特别地，可只测量题设 $1\ll s\le H$ 的区间，无需控制低精度中极少见轨道上的伸长。写
$$
  K_s=s\|C_s(x_s)\|_{\rm op},\qquad n_*=(H/\Gamma_R)^{2/3}.
$$
由流的微分公式，
$$
    \boxed{\qquad
      \mathbb E_{p_a}
        \exp\left(\frac p2\int_a^H (K_s-1)_+\,\frac{ds}{s}\right)
                   \ge c_p'\left(\frac{H}{\Gamma_R^4}\right)^{p/6}.
          \qquad}                                                   \tag{2}
$$
这是对真实边缘律之间确定性输运的估计，未将其替换为同一噪声逐时积累的布朗历史。$p$ 可任意接近一。$H/\Gamma_R^4\to\infty$ 时，(2) 给发散的指数矩下界。它与[停止检验](../posterior/hazard.md)的尾下界目的不同。

## 不用密度的高阶负次矩

令 $\gamma_a$ 为匹配报告协方差 $B=I+aA$ 的高斯，$r=p_a/\gamma_a$。在标准化报告坐标中，
$$
     \nabla\log r=\sqrt a\,(m_a-M_a),\quad
     \int |\nabla\log r|^2 p_a=2a\, d_R'(a),
$$
这里 $m_a,M_a$ 是条件均值和线性预测，$d_R$ 为[整盒相对熵](../posterior/entropy.md)。第一式直接对高斯混合求导，第二式由该文 (4) 得到。因 $d_R(a),d_R'(a)\to0$ 对每个固定 $a$ 成立，且 $\|B\|\lesssim1+a$，可对角取 $a\to\infty$ 使
$$
       \|p_a-\gamma_a\|_{\rm TV}\to0,\qquad
            \|B\|\int |\nabla\log r|^2p_a\to0 .
$$
可同时要求 $a\le\log H$。

令 $g=h\circ\Phi_{a,H}$ 为[拉回的有界读数](flow.md#拉回读数)。取光滑函数 $\chi$，在 $r\le1/4$ 为零，在 $r\ge1/2$ 为一，值在 $[0,1]$。则 $g\chi(r)$ 仍旋转等变，$\gamma_a$ 均值为零，且
$\int |g\chi(r)|\,d\gamma_a\ge c>0$。这是因为 $g$ 在 $p_a$ 下有一致上界和正的二阶矩下界，低密度截去的 $\gamma_a$ 质量由总变差控制。

用[高斯一阶 Poincaré 证明](flow.md#拉回读数)，在积分导数时只涉及 $r\ge1/4$ 的区域，故
$$
   1\lesssim\sqrt{\|B\|}
       \left(\mathbb E_{p_a}\|Dg\|_{\rm HS}
                  +\|g\|_\infty
                        \sqrt{\int|\nabla\log r|^2p_a}\right).
$$
第二项连同根号系数可吸收。对第一项用链式法则和 Hölder，对 $Dh$ 用[任意固定阶梯度估计](gradient.md)，得到 (1)。再用
$$
         \|D\Phi_{a,H}\|
           \le \sqrt{H/a}\exp\left(\tfrac12
                         \int_a^H (K_s-1)_+\frac{ds}{s}\right)
$$
即得 (2)。因此这里要求低端总变差与相对 Fisher 信息同时小，而不要求匹配密度比在低端具有任意高阶的负次矩。
