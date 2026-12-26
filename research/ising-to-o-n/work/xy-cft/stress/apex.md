# 对边积相差很大时的全部反演误差

**条件定理，研究推导待复核。** 采用[逐边比较](chord.md)的三维自由 XY、$\beta_\chi$ 及非零磁场全格距弱极限 W。下面算出三个对边积保持不变时，随最小积与最大积之比趋零，**最坏四点相对误差**的极限。还在原格上保留全部中间尺度，不要求两条短边都趋无穷。没有假定四点或二荷三点共形。

## 一个闭三角形上的函数

取[单端点裂](../pole/asymptotic.md)的 $h$，[双端点裂](../pole/strong.md)的 $c_2$ 及[反号降阶](../pole/lower.md)的 $\gamma$。写
$$
          H(b,c)=\frac{|b|^{D_2}|c|^{D_2}}{|b-c|^\alpha}\,h(b,c),
                 \qquad b,c\ne0,\ b\ne c.
$$
它只依赖于 $(|b|,|c|,|b-c|)$ 除以周长所得三数。三数非负、和为一且各自至多 $1/2$，组成闭三角形 $\mathcal T$。允许共线的形状。$H$ 连续并有正的上下界，三个顶点处的延拓为
$$
 \boxed{\qquad
      H(1/2,1/2,0)=c_2,\qquad
      H(0,1/2,1/2)=H(1/2,0,1/2)=\gamma .
       \qquad}                                                     \tag{1}
$$
自变量写三个数时指形状坐标。

事实上，[四点比较 (4)](chord.md#对任意反演都有相同的上下常数)中把正对缩在原点，负腿位于 $b,c$。除以正对宽度的 $\alpha$ 次幂取极限，得 $H\asymp1$。负对也合并时用两端独立点裂，正对宽度可以在每张表上取充分小追随单端极限，故得第一个顶点值。其它两端由[降阶三角 (1)](../pole/lower.md#远端常数)给出，且误差为 $O((\min(|b|,|c|)/\max(|b|,|c|))^\alpha)$。这证明了延拓。由同一逐边比较，$h$ 在两径固定时随底边不减，在底边和另一径固定时随一径不增。确实把正对放在过零且垂直于 $b,c$ 的直线两侧等距处，再取单端极限即可。

## 先看连续四点

写 $u_I=\ell_{ij}\ell_{kl}$，$m=\min u_I,\ M=\max u_I$。取任意互异四点，选最短边为 $12$，平移至 $x_1=0$，记
$$
       r=|x_2|,\quad s=|x_3-x_4|,\qquad
       l=|x_3|\le R=|x_4|,\qquad I=12|34 .
$$
在 $m/M\to0$ 时 $u_I=m$，而且 $r/l\to0$，$M/(lR)\to1$。确实 $M\asymp lR$，若 $r/l$ 离零，则 $s/R$ 趋零，迫使 $l/R\to1$，与 $r\le s$ 矛盾。于是有下列对所有形状一致的公式，
$$
   \boxed{\qquad
        \frac{M^{D_2}}{m^\alpha}F_I(\mathbf x)
                          = H(x_3,x_4)+o(1).
          \qquad}                                                   \tag{2}
$$
只需按子列处理 $l/R,s/R$ 的极限。

* $l/R$ 和 $s/R$ 都有正极限。以 $R$ 为单位用单端点裂，得到 (2)。
* $s/R\to0$。此时 $l/R\to1$，两端独立点裂和 (1) 都给 $c_2$。
* $l/R\to0$。此时 $s/R\to1$，用[任意两级尺度 (2)](../pole/lower.md#远端常数)得 $\gamma$，与 (1) 相同。

## 原格公式

在原格按欧氏长度取 $r,s,l,R$，四点仍互异。记
$$
   g_L=G([L e_1]),\qquad
   b_L=\sqrt{\langle z_0^2\bar z_{[L e_1]}^2\rangle},\qquad
   \kappa_L=b_L/g_L .
$$
写 $a(w)=A(\delta_0+\delta_w)$，这里 $A$ 是[固定词的真二荷振幅](../pole/fixed.md#结论)，所以 $a(w)\asymp 1/\kappa_{|w|}$，且在 $|w|\to\infty$ 时 $a(w)\kappa_{|w|}\to\sqrt{c_2}$。仍令 $m/M\to0$，这已强制 $l\to\infty$。则有
$$
  \boxed{\qquad
   \frac{\langle z_0z_{x_2}\bar z_{x_3}\bar z_{x_4}\rangle}
        {a(x_2)a(x_4-x_3)b_l b_R}
                  = \frac{H(x_3,x_4)}{c_2}+o(1).
      \qquad}                                                       \tag{3}
$$
分母在一个格步的宽度也使用实际振幅，避免以连续幂替换固定格点。

当 $l/R,s/R$ 都有正极限时，分子除以 $a(x_2)b_R g_R$ 后，由[任意宽度的近对](../pole/fixed.md#同时允许任意宽度的近对)及[真二荷与点裂 (1)](../pole/harmonic.md#结论)，等于 $h(x_3/R,x_4/R)/\sqrt{c_2}+o(1)$。再用 $b_l/b_R$ 及 $\kappa_s/\kappa_R$ 的正规变化得到 (3)。当 $s/R\to0$ 时，在两端分别用任意宽度的近对，左边趋一。

最后设 $l/R\to0$。固定 $L\ge4$，取 $v=[Ll e_1]$，先把第四点换成 $v$。写 $P=0+x_2$ 为两个正标签，$F(P,x+y)=\langle z_0z_{x_2}\bar z_x\bar z_y\rangle$。由[指定锚的三角 (3)](../pole/split.md#裂腿三角和短段)，
$$
 \begin{aligned}
 \left|\frac{F(P,x_3+x_4)}{G(0,x_4)}
            -\frac{F(P,x_3+v)}{G(0,v)}\right|
 &\le G(0,x_3)\frac{F(P,x_4+v)}{G(0,x_4)G(0,v)}\\
 &\lesssim g_l\,\frac{\kappa_{Ll}}{\kappa_r}
 \lesssim a(x_2)b_l L^{-\eta}
 \end{aligned}                                                       \tag{4}
$$
对任意固定 $0<\eta<\alpha$，常数不依赖 $L$。第二行用[原格单端上界 (3)](../pole/history.md#结论)和[二荷比正规变化](../pole/harmonic.md#结论)。以 $a(x_2)b_l$ 为单位，对固定 $L$ 取近对极限。替换后项为
$$
          L^q h(x_3/l, L e_1)/\sqrt{c_2}+o(1).
$$
令 $L\to\infty$，这给 $\gamma/\sqrt{c_2}$，且 (4) 的误差消失。因 $s/R\to1$，$a(x_4-x_3)b_R/g_R\to\sqrt{c_2}$，$G(0,x_4)/g_R\to1$。这就证明 (3) 的最后一种情形。

## 最坏的相对误差

固定标签 $I$，在连续场中令
$$
      \Omega(t)=\sup_{\mathbf x,\mathbf x'}
                     \left|\log\frac{F_I(\mathbf x')}{F_I(\mathbf x)}\right|
$$
取遍两张三组对边积分别相等、$m/M=t$ 的互异点表。在两表另加 $u_I=t,\ u_J=u_K=1$ 的限制时，记为 $\Omega_0(t)$。则
$$
     \boxed{\qquad
       \lim_{t\downarrow0}\Omega_0(t)=
       \lim_{t\downarrow0}\Omega(t)=
                    \max_{\mathcal T}\log H-\min_{\mathcal T}\log H .
        \qquad}                                                     \tag{5}
$$
上界来自 (2) 以及 $u_I\ne m$ 时的[其它两项 (5)](chord.md#对任意反演都有相同的上下常数)。为证下界，取一个固定的非退化三角形 $0,b,c$，单位法向为 $n$。取正对 $\pm pn/2$、负对 $b,c$。两组大积严格相同，最小积与它们的比为
$$
         \frac{p|b-c|}{\sqrt{|b|^2+p^2/4}\sqrt{|c|^2+p^2/4}} .
$$
它在零处有正右导数，故每个充分小的 $t$ 都可实现。共同缩放至大积为一。由 (2) 次幂单位下得到 $H(b,c)+o(1)$。对另一固定三角形作同样构造，取比。非退化形状稠密，(1) 的连续性补齐最值。按[对边积的参数化](../coboundary/tetrahedron.md#三个对边积的水平集)，这里的保持三积也可由反演和相似变换实现，两份表都非退化就已足够给出 (5)。

因此只有在
$$
          h(b,c)=c_2\, |b-c|^\alpha |b|^{-D_2}|c|^{-D_2}
$$
时，最坏的四点相对误差才在此边界趋零，且这一个式子也已足够。它等价于真二荷和两枚负磁腿的三点共形。在原格上可直接由 (3) 对三角形读出右侧振荡。未证明该振荡为零，且即使为零，还要处理三组对边积可比的内部。
